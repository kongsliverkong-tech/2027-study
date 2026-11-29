# 端到端执行日志

本日志记录 2026-11-29 在本机完成的压缩验证。它严格区分已真实运行的 AEB、SUMO、MetaDrive 和 ROS 2 基础验证，与尚未完成的交叉口批量、TraCI 控制、rosbag、CARLA 和最终作品集；不能把一次压缩验证写成二十周已经完成。

## 环境

- 工作副本：/home/hry/CLRerNet/2027-study
- Python：/home/hry/CLRerNet/2027-study/.venv/bin/python（3.14）
- 项目依赖：PyYAML、pytest；安装位置仅在上述虚拟环境。
- SUMO 1.12.0：已迁入 `/home/hry/CLRerNet/.runtime_envs/sumo-1.12.0`；运行依赖在 `/home/hry/CLRerNet/.runtime_envs/sumo-1.12.0-deps`。不是系统安装，但不再依赖 `/tmp`。
- MetaDrive：已在 `/home/hry/CLRerNet/.runtime_envs/metadrive-py311-shared` 完成官方 `0.4.3` 源码 editable 安装。源码与官方 assets 迁入 `/home/hry/CLRerNet/.runtime_envs/metadrive-src-0.4.3`；真实无渲染环境已经完成 reset 和 step。
- ROS 2 / rclpy：已在 Docker 隔离镜像中验证。CARLA 仍未形成可运行镜像，不能宣称已执行。

## 实际命令与结果

| 阶段 | 实际命令（核心） | 结果 | 证据 |
|---|---|---|---|
| P0 基础单测 | .venv/bin/python -m pytest -q | 首轮 6 passed；最终 8 passed | tests/ |
| P0 失败基线 | python -m ad_sim_test_lab.runner --scenario scenarios/aeb_basic.yaml --output artifacts/aeb_basic | FAIL，碰撞、间距、TTC 均触发 | artifacts/aeb_basic/ |
| P0 安全对照 | python -m ad_sim_test_lab.runner --scenario scenarios/aeb_safe.yaml --output artifacts/aeb_safe | PASS | artifacts/aeb_safe/ |
| P2 SUMO | `source scripts/runtime_env.sh` 后执行 `sumo -c aeb_straight.sumocfg --tripinfo-output ...` | 退出码 0，生成 tripinfo 与 summary | sumo/、artifacts/sumo_aeb/ |
| P3 批量执行 | python -m ad_sim_test_lab.suite --suite scenarios/aeb_toy_matrix.yaml | 81 例，78 PASS、3 FAIL、96.30% | reports/generated/aeb_toy_matrix_v1.* |
| P5 OpenSCENARIO | python -m ad_sim_test_lab.xosc_check openscenario/AEB_FollowLead.xosc | 结构检查通过；Ego、Lead 均存在 | openscenario/ |
| P6 MetaDrive | `metadrive_headless_smoke.py --steps 50` 创建环境、reset + 50 step | PASS；无碰撞、最大 cost=0、总 reward=7.1385 | scripts/metadrive_headless_smoke.py、artifacts/metadrive_headless_smoke.json |
| P7 ROS 2 | Docker ROS Humble 中运行 `ros2_smoke.py` | 完成；同节点发布并接收 `ros2_smoke_ok` | `/home/hry/CLRerNet/ros2-lab/` |
| 回归检查 | .venv/bin/python -m pytest -q | 8 passed | 终端输出及 tests/ |

## 结果解释

1. aeb_basic.yaml 是故意保留的失败基线，不是缺陷被掩盖。它证明判定器会报告碰撞、最小间距和 TTC 违规。
2. aeb_safe.yaml 是安全参数对照。它通过并保留完整轨迹；它不证明真实车辆 AEB 安全。
3. 批量矩阵中的 3 个失败是学习成果的一部分。应从 CSV 找到 case_id，再打开相应 artifacts/suites/.../run/trajectory.csv 分析临界条件；不要只报告通过率。
4. SUMO 执行只证明路网、路由和背景交通可被 SUMO 运行；没有把 SUMO 背景流与本玩具 AEB 控制器耦合，所以没有虚构“端到端 AEB in SUMO”。
5. OpenSCENARIO 只完成 XML/关键结构检查，尚未由 CARLA ScenarioRunner 执行。

## 可复现 SUMO 命令

在仓库根目录执行：

    source scripts/runtime_env.sh
    mkdir -p artifacts/sumo_aeb
    cd sumo
    sumo -c aeb_straight.sumocfg --tripinfo-output ../artifacts/sumo_aeb/tripinfo.xml --summary-output ../artifacts/sumo_aeb/summary.xml

`runtime_env.sh` 固定了持久 SUMO 二进制、动态库和 TraCI Python 路径；不要再使用 `/tmp` 中的旧路径。

## MetaDrive 可复现命令

    /home/hry/CLRerNet/.runtime_envs/metadrive-py311-shared/bin/python scripts/metadrive_headless_smoke.py \
      --steps 50 --seed 0 --output artifacts/metadrive_headless_smoke.json

## 后续外部环境门槛

- MetaDrive：基础 headless 栈已满足；第 12 周应以真实交叉口/环岛场景脚本、批量指标和失败案例为下一成果，不能只重复 smoke。
- ROS 2：基础容器运行时已满足；下一步是把仿真状态接到话题，并产出 rosbag。
- CARLA + ScenarioRunner：需要匹配版本的 CARLA Server、Python API、地图资源和 ScenarioRunner。当前对 `docker.1ms.run/carlasim/carla:0.9.16` 的版本固定拉取已多次无进度，且官方 S3 Linux 包端点未提供可下载对象；因此转为不阻塞主线的增强项。拿到可用网络或远程 GPU Server 后，才可以把 openscenario/AEB_FollowLead.xosc 写为“已执行”。
