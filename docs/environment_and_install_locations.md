# 工具与安装位置

| 工具 | 状态 | 位置 | 说明 |
|---|---|---|---|
| 项目虚拟环境 | 已安装 | /home/hry/CLRerNet/2027-study/.venv | 包含项目、PyYAML、pytest。删除该目录即可移除。 |
| SUMO 1.12.0 | 临时可运行 | /tmp/sumo-local-20261129/usr/bin/sumo | 仅为本次无 root 验证从 deb 解包；不是系统安装。 |
| SUMO 依赖库 | 临时可运行 | /tmp/sumo-deps-20261129/usr/lib/x86_64-linux-gnu | 运行临时 SUMO 时需设置 LD_LIBRARY_PATH。 |
| Docker | 已发现 | 系统 PATH | Docker Hub 拉取 eclipse/sumo 时超时；本次未依赖容器。 |
| MetaDrive | 未安装 | 无 | 同名 PyPI 包不正确，官方源码克隆未完成。 |
| ROS 2 / rclpy | 未安装 | 无 | 后续需要按系统版本安装。 |

所有临时 SUMO 文件位于 /tmp；它们可能被系统清理。长期学习建议通过系统包管理器或独立容器安装 SUMO，并将安装命令、版本和校验输出写入此文件。
