# 工具与安装位置

| 工具 | 状态 | 位置 | 说明 |
|---|---|---|---|
| 项目虚拟环境 | 已安装 | /home/hry/CLRerNet/2027-study/.venv | 包含项目、PyYAML、pytest。删除该目录即可移除。 |
| SUMO 1.12.0 | 临时可运行 | /tmp/sumo-local-20261129/usr/bin/sumo | 仅为本次无 root 验证从 deb 解包；不是系统安装。 |
| SUMO 依赖库 | 临时可运行 | /tmp/sumo-deps-20261129/usr/lib/x86_64-linux-gnu | 运行临时 SUMO 时需设置 LD_LIBRARY_PATH。 |
| Docker | 已发现 | 系统 PATH | Docker Hub 拉取 eclipse/sumo 时超时；本次未依赖容器。 |
| MetaDrive 0.4.3 | 已验证（headless） | `/home/hry/CLRerNet/.runtime_envs/metadrive-py311-shared` | Python 3.11 隔离 venv，复用 `clrnet311` 的科学计算包；官方源码及已校验资源在下行路径。 |
| MetaDrive 官方源码与 assets | 已安装 | `/home/hry/CLRerNet/.runtime_envs/metadrive-src-0.4.3` | 固定于官方源码提交 `fe54b03`；`assets.zip` 的大小为 134,074,203 字节且通过 `unzip -t`。 |
| MetaDrive Panda3D wheel | 已安装 | `/home/hry/CLRerNet/.runtime_envs/wheels/panda3d-1.10.16-cp311-cp311-manylinux2014_x86_64.clean.whl` | SHA-256 已核验为 `8aa53ad6d83e...409cdb6a83`。`.corrupt.whl` 是并发下载造成的保留证据，不能安装。 |
| ROS 2 Humble / rclpy | 已验证（Docker 隔离） | `docker.1ms.run/library/ros:humble-ros-base-jammy` | 容器中 `ros2 --help`、`import rclpy` 和本地发布订阅 smoke 均已执行。 |

所有临时 SUMO 文件位于 /tmp；它们可能被系统清理。MetaDrive 运行时则已迁入 `/home/hry/CLRerNet/.runtime_envs`，不会受 `/tmp` 清理影响。长期学习建议通过系统包管理器或独立容器安装 SUMO，并将安装命令、版本和校验输出写入此文件。
