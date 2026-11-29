# 工具与安装位置

| 工具 | 状态 | 位置 | 说明 |
|---|---|---|---|
| 项目虚拟环境 | 已安装 | /home/hry/CLRerNet/2027-study/.venv | 包含项目、PyYAML、pytest。删除该目录即可移除。 |
| SUMO 1.12.0 | 已验证 | `/home/hry/CLRerNet/.runtime_envs/sumo-1.12.0/usr/bin/sumo` | 已从临时目录迁入持久隔离运行时；`sumo --version` 成功。 |
| SUMO 依赖库与 TraCI | 已验证 | `/home/hry/CLRerNet/.runtime_envs/sumo-1.12.0-deps` 与 `sumo-1.12.0/usr/lib/python3.10/site-packages` | `runtime_env.sh` 设置动态库和 Python 路径；Python 3.11 的 `import traci` 已验证。 |
| Docker | 已发现 | 系统 PATH | Docker Hub 拉取 eclipse/sumo 时超时；本次未依赖容器。 |
| MetaDrive 0.4.3 | 已验证（headless） | `/home/hry/CLRerNet/.runtime_envs/metadrive-py311-shared` | Python 3.11 隔离 venv，复用 `clrnet311` 的科学计算包；官方源码及已校验资源在下行路径。 |
| MetaDrive 官方源码与 assets | 已安装 | `/home/hry/CLRerNet/.runtime_envs/metadrive-src-0.4.3` | 固定于官方源码提交 `fe54b03`；`assets.zip` 的大小为 134,074,203 字节且通过 `unzip -t`。 |
| MetaDrive Panda3D wheel | 已安装 | `/home/hry/CLRerNet/.runtime_envs/wheels/panda3d-1.10.16-cp311-cp311-manylinux2014_x86_64.clean.whl` | SHA-256 已核验为 `8aa53ad6d83e...409cdb6a83`。`.corrupt.whl` 是并发下载造成的保留证据，不能安装。 |
| ROS 2 Humble / rclpy | 已验证（Docker 隔离） | `docker.1ms.run/library/ros:humble-ros-base-jammy` | 容器中 `ros2 --help`、`import rclpy` 和本地发布订阅 smoke 均已执行。 |

SUMO 与 MetaDrive 运行时均已迁入 `/home/hry/CLRerNet/.runtime_envs`，不会受 `/tmp` 清理影响。进入学习任务前执行仓库内 `bash scripts/verify_runtime.sh`；它会验证项目、SUMO/TraCI、MetaDrive 和 ROS 2。
