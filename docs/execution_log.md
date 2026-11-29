# 端到端执行日志

本日志是 2026-11-29 在本机完成的压缩验证记录。它不是把数小时说成二十周学习，也不把未运行的 ROS 2、CARLA 或 MetaDrive 写成已完成。

## 环境

- 工作副本：/home/hry/CLRerNet/2027-study
- Python：/home/hry/CLRerNet/2027-study/.venv/bin/python（3.14）
- 项目依赖：PyYAML、pytest；安装位置仅在上述虚拟环境。
- SUMO 1.12.0：从 Ubuntu 包临时解包到 /tmp/sumo-local-20261129；依赖临时解包到 /tmp/sumo-deps-20261129。这不是系统安装，重启或清理 tmp 后需按本日志重建。
- MetaDrive：未安装。首次 pip install metadrive 命中同名非官方包且未完成；按官方推荐克隆仓库时网络只得到空仓库，未形成可安装源码。
- ROS 2 / rclpy / CARLA：本机当前未安装或未配置，未宣称已执行。

## 实际命令与结果

| 阶段 | 实际命令（核心） | 结果 | 证据 |
|---|---|---|---|
| P0 基础单测 | .venv/bin/python -m pytest -q | 首轮 6 passed；最终 8 passed | tests/ |
| P0 失败基线 | python -m ad_sim_test_lab.runner --scenario scenarios/aeb_basic.yaml --output artifacts/aeb_basic | FAIL，碰撞、间距、TTC 均触发 | artifacts/aeb_basic/ |
| P0 安全对照 | python -m ad_sim_test_lab.runner --scenario scenarios/aeb_safe.yaml --output artifacts/aeb_safe | PASS | artifacts/aeb_safe/ |
| P2 SUMO | sumo -c aeb_straight.sumocfg --tripinfo-output ...（以临时库路径运行） | 退出码 0，生成 tripinfo 与 summary | sumo/、artifacts/sumo_aeb/ |
| P3 批量执行 | python -m ad_sim_test_lab.suite --suite scenarios/aeb_toy_matrix.yaml | 81 例，78 PASS、3 FAIL、96.30% | reports/generated/aeb_toy_matrix_v1.* |
| P5 OpenSCENARIO | python -m ad_sim_test_lab.xosc_check openscenario/AEB_FollowLead.xosc | 结构检查通过；Ego、Lead 均存在 | openscenario/ |
| 回归检查 | .venv/bin/python -m pytest -q | 8 passed | 终端输出及 tests/ |

## 结果解释

1. aeb_basic.yaml 是故意保留的失败基线，不是缺陷被掩盖。它证明判定器会报告碰撞、最小间距和 TTC 违规。
2. aeb_safe.yaml 是安全参数对照。它通过并保留完整轨迹；它不证明真实车辆 AEB 安全。
3. 批量矩阵中的 3 个失败是学习成果的一部分。应从 CSV 找到 case_id，再打开相应 artifacts/suites/.../run/trajectory.csv 分析临界条件；不要只报告通过率。
4. SUMO 执行只证明路网、路由和背景交通可被 SUMO 运行；没有把 SUMO 背景流与本玩具 AEB 控制器耦合，所以没有虚构“端到端 AEB in SUMO”。
5. OpenSCENARIO 只完成 XML/关键结构检查，尚未由 CARLA ScenarioRunner 执行。

## 可复现 SUMO 命令

在仓库根目录执行：

    mkdir -p artifacts/sumo_aeb
    cd sumo
    LD_LIBRARY_PATH=/tmp/sumo-deps-20261129/usr/lib/x86_64-linux-gnu /tmp/sumo-local-20261129/usr/bin/sumo -c aeb_straight.sumocfg --tripinfo-output ../artifacts/sumo_aeb/tripinfo.xml --summary-output ../artifacts/sumo_aeb/summary.xml

若使用系统安装 SUMO，去掉 LD_LIBRARY_PATH 和绝对二进制路径即可。

## 后续外部环境门槛

- MetaDrive：在 Python 3.10 或 3.11 的新虚拟环境中，按官方仓库源码安装，并运行 python -m metadrive.examples.profile_metadrive。
- ROS 2：安装与 Ubuntu 版本匹配的 ROS 2 后，先验证 ros2 --help 与 python -c 'import rclpy'，再开始话题/服务练习。
- CARLA + ScenarioRunner：需要匹配版本的 CARLA Server、Python API、地图资源和 ScenarioRunner；完成后才可以把 openscenario/AEB_FollowLead.xosc 写为“已执行”。
