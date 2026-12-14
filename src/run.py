import datetime
import os
import pprint
import time
import threading
import torch as th
from types import SimpleNamespace as SN
from utils.logging import Logger
from utils.timehelper import time_left, time_str
from os.path import dirname, abspath

from learners import REGISTRY as le_REGISTRY
from runners import REGISTRY as r_REGISTRY
from controllers import REGISTRY as mac_REGISTRY
from components.episode_buffer import ReplayBuffer
from components.transforms import OneHot


def run(_run, _config, _log):

    # check args sanity(检查参数的合法性)
    _config = args_sanity_check(_config, _log)

    # 将字典_config变成可以用args.xxx访问的对象
    args = SN(**_config)
    args.device = "cuda" if args.use_cuda else "cpu"

    # setup loggers(初始化日志)
    logger = Logger(_log)

    # 打印所有实验参数
    _log.info("Experiment Parameters:")
    experiment_params = pprint.pformat(_config,
                                       indent=4,
                                       width=1)
    _log.info("\n\n" + experiment_params + "\n")

    # configure tensorboard logger(用"实验名+时间戳"拼出一个唯一的 unique_token)
    unique_token = "{}__{}".format(args.name, datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S"))
    args.unique_token = unique_token
    if args.use_tensorboard:
        tb_logs_direc = os.path.join(dirname(dirname(abspath(__file__))), "results", "tb_logs")
        tb_exp_direc = os.path.join(tb_logs_direc, "{}").format(unique_token)
        logger.setup_tb(tb_exp_direc)

    # sacred is on by default(sacred 是实验管理工具：自动记录参数, 代码快照, 输出文件, 方便做实验代码版本管理)
    logger.setup_sacred(_run)

    # Run and train
    run_sequential(args=args, logger=logger)

    # Clean up after finishing
    print("Exiting Main")

    print("Stopping all threads")
    for t in threading.enumerate():
        if t.name != "MainThread":
            print("Thread {} is alive! Is daemon: {}".format(t.name, t.daemon))
            t.join(timeout=1)
            print("Thread joined")

    print("Exiting script")

    # Let Sacred finalize stdout capture, run.json and metrics.json.
    return

# 评估函数(在训练间隙或者训练结束后用来测试智能体性能的)
def evaluate_sequential(args, runner):

    for _ in range(args.test_nepisode):
        runner.run(test_mode=True)

    if args.save_replay:
        runner.save_replay()

    runner.close_env()

def run_sequential(args, logger):

    # Init runner so we can get env info
    # 先通过注册表r_REGISTRY实例化runner
    runner = r_REGISTRY[args.runner](args=args, logger=logger)

    # Set up schemes and groups here(在这里设置方案和分组)
    env_info = runner.get_env_info()
    args.n_agents = env_info["n_agents"] # 智能体数
    args.n_actions = env_info["n_actions"] # 每人可选动作数
    args.state_shape = env_info["state_shape"] # 全局状态维度

    # Default/Base scheme
    # 没有"group"; "agents"的是全局字段
    # 有"group"; "agents"的是每个智能体一份的数据
    scheme = {
        "state": {"vshape": env_info["state_shape"]},
        "obs": {"vshape": env_info["obs_shape"], "group": "agents"},
        "actions": {"vshape": (1,), "group": "agents", "dtype": th.long},
        "avail_actions": {"vshape": (env_info["n_actions"],), "group": "agents", "dtype": th.int},
        "reward": {"vshape": (1,)},
        "terminated": {"vshape": (1,), "dtype": th.uint8},
    }
    groups = {
        "agents": args.n_agents
    }
    # 把整数动作额外转成 actions_onehot 方便后续处理
    preprocess = {
        "actions": ("actions_onehot", [OneHot(out_dim=args.n_actions)])
    }

    # 把四大件组装起来--buffer(存经验)
    buffer = ReplayBuffer(scheme, groups, args.buffer_size, env_info["episode_limit"] + 1,
                          preprocess=preprocess,
                          device="cpu" if args.buffer_cpu_only else args.device)

    # mac(管智能体选动作)
    # Setup multiagent controller here
    mac = mac_REGISTRY[args.mac](buffer.scheme, groups, args)

    # runner(和环境交互才数据)
    # Give runner the scheme
    runner.setup(scheme=scheme, groups=groups, preprocess=preprocess, mac=mac)

    # Learner
    # learner(算loss和更新网络)
    learner = le_REGISTRY[args.learner](mac, buffer.scheme, logger, args)

    if args.use_cuda:
        learner.cuda()

    # 是否指定args.checkpoint_path,
    # 如果指定了args.checkpoint_path
    if args.checkpoint_path != "":

        timesteps = []
        timestep_to_load = 0

        # 如果没有找到指定args.checkpoint_path
        if not os.path.isdir(args.checkpoint_path):
            logger.console_logger.info("Checkpoint directory {} doesn't exist".format(args.checkpoint_path))
            return

        # Go through all files in args.checkpoint_path
        for name in os.listdir(args.checkpoint_path):
            full_name = os.path.join(args.checkpoint_path, name)
            # Check if they are dirs the names of which are numbers
            if os.path.isdir(full_name) and name.isdigit():
                timesteps.append(int(name))

        # args.load_step是PyMARl配置文件的一个参数(通常默认值为0,在default.yaml中定义
        # ), 用来控制检查点目录(checkpoint_path)加载模型权重时,挑选哪一个保存步数的模型
        # 当args.load_step ==0时, 直接挑timesteps列表里的最大值,也就是最新保存的那一步
        # 模型
        if args.load_step == 0:
            # choose the max timestep
            timestep_to_load = max(timesteps)
        else:
            # choose the timestep closest to load_step
            timestep_to_load = min(timesteps, key=lambda x: abs(x - args.load_step))

        model_path = os.path.join(args.checkpoint_path, str(timestep_to_load))

        logger.console_logger.info("Loading model from {}".format(model_path))
        learner.load_models(model_path)
        runner.t_env = timestep_to_load

        # 如果开了纯评估(evaluate)或存回放(save_replay),
        # 跑完evaluate_sequential就直接return, 不再进入下面的训练循环
        if args.evaluate or args.save_replay:
            evaluate_sequential(args, runner)
            return

    # start training
    episode = 0
    last_test_T = -args.test_interval - 1 # 记录上一次测试
    last_log_T = 0 # 记录上一次打日志
    model_save_time = 0 # 记录上一次存模型时对应的环境步数t_env

    start_time = time.time()
    last_time = start_time

    logger.console_logger.info("Beginning training for {} timesteps".format(args.t_max))

    # 只要环境交互步数 runner.t_env还没超过args.t_max,就一直循环。
    while runner.t_env <= args.t_max:

        # Run for a whole episode at a time
        # 每轮先调用runner.run(test_mode=False)跑完一整局(一个episode)(这一步里runner.t_env会在内部随环境步增加)
        episode_batch = runner.run(test_mode=False)
        # 把跑完的episode_batch塞入buffer
        buffer.insert_episode_batch(episode_batch)

        # 这是每次循环里的训练更新块(前提是回放池里已经攒够至少args.batch_size条轨迹)
        if buffer.can_sample(args.batch_size):
            # 抽出一批轨迹
            episode_sample = buffer.sample(args.batch_size)

            # Truncate batch to only filled timesteps
            # 找出这批轨迹里实际有数据的最长步数
            max_ep_t = episode_sample.max_t_filled()
            # 然后用[:, :max_ep_t]把后面全零的padding裁掉
            episode_sample = episode_sample[:, :max_ep_t]

            # 把样本移到 args.device
            if episode_sample.device != args.device:
                episode_sample.to(args.device)

            # 再将样本交给learner.train(...)做前向计算, 算TD loss和前向传播更新参数
            learner.train(episode_sample, runner.t_env, episode)

        # 每隔args.test_interval个环境步触发一次评估.
        # Execute test runs once in a while
        n_test_runs = max(1, args.test_nepisode // runner.batch_size)
        if (runner.t_env - last_test_T) / args.test_interval >= 1.0:

            # 先打印进度和剩余时间估算
            logger.console_logger.info("t_env: {} / {}".format(runner.t_env, args.t_max))
            logger.console_logger.info("Estimated time left: {}. Time passed: {}".format(
                time_left(last_time, last_test_T, runner.t_env, args.t_max), time_str(time.time() - start_time)))
            last_time = time.time()

            # 更新测试步数
            last_test_T = runner.t_env
            # 用test_mode=True跑测试局(通常测试时会关闭探索或固定弹性策略,用来统计真实胜率test_battle_won_mean)
            for _ in range(n_test_runs):
                runner.run(test_mode=True)

        # 如果开启了save_model,在初始(model_save_time==0)或每间隔save_model_interval时，
        # 按unique_token/步数建目录,调用learner.save_models(save_path)保存模型权重
        if args.save_model and (runner.t_env - model_save_time >= args.save_model_interval or model_save_time == 0):
            model_save_time = runner.t_env
            save_path = os.path.join(args.local_results_path, "models", args.unique_token, str(runner.t_env))
            #"results/models/{}".format(unique_token)
            os.makedirs(save_path, exist_ok=True)
            logger.console_logger.info("Saving models to {}".format(save_path))

            # learner should handle saving/loading -- delegate actor save/load to mac,
            # use appropriate filenames to do critics, optimizer states
            learner.save_models(save_path)

        episode += args.batch_size_run

        # 累加episode计数; 达到log_interval时记录episode统计项并把最近积累的指标(如loss, return_mean, test_battle_won_mean等)打印出来
        if (runner.t_env - last_log_T) >= args.log_interval:
            logger.log_stat("episode", episode, runner.t_env)
            logger.print_recent_stats()
            last_log_T = runner.t_env

    # The periodic save interval can fall between the last in-loop checkpoint
    # and t_max. Always keep the final online model when saving is enabled.
    if args.save_model and model_save_time != runner.t_env:
        model_save_time = runner.t_env
        save_path = os.path.join(args.local_results_path, "models", args.unique_token, str(runner.t_env))
        os.makedirs(save_path, exist_ok=True)
        logger.console_logger.info("Saving final models to {}".format(save_path))
        learner.save_models(save_path)

    runner.close_env()
    logger.console_logger.info("Finished Training")


def args_sanity_check(config, _log):

    # set CUDA flags
    # config["use_cuda"] = True # Use cuda whenever possible!
    if config["use_cuda"] and not th.cuda.is_available():
        config["use_cuda"] = False
        _log.warning("CUDA flag use_cuda was switched OFF automatically because no CUDA devices are available!")

    # 把测试局数 test_episode 对齐成 batch_size_run 的整数倍, 避免并行/批量跑测试时出现余数对不齐的问题
    if config["test_nepisode"] < config["batch_size_run"]:
        config["test_nepisode"] = config["batch_size_run"]
    else:
        config["test_nepisode"] = (config["test_nepisode"]//config["batch_size_run"]) * config["batch_size_run"]

    return config
