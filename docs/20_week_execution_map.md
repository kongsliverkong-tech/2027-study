# 20 周执行映射（摘要）

详细、唯一有效的执行计划见 [20_week_reproducible_execution_plan.md](20_week_reproducible_execution_plan.md)。该计划以本机已验证的 SUMO + MetaDrive + ROS 2 为主线，每周给出固定命令、产物、通过条件和失败处理；CARLA 是不阻塞主线的增强项。

| 阶段 | 周次 | 当前状态 | 验收产物 |
|---|---|---|---|
| AEB 基础闭环 | 1–7 | 已验证，可重复 | 单测、失败/安全对照、SUMO XML、81 例矩阵 |
| 失败与场景表达 | 8–10 | 第 8 周待做；第 9 周已静态验证；第 10 周可选 | 三个失败分析、xosc 边界说明 |
| MetaDrive 主线 | 11–12 | 第 11 周已验证；第 12 周待做 | headless JSON、交叉口三种子结果 |
| SUMO 运行时控制 | 13–14 | 已验证 TraCI 环境，练习待做 | TraCI CSV、三档密度报告 |
| ROS 2 证据链 | 15–16 | 第 15 周已验证；第 16 周待做 | pub/sub、rosbag |
| 工程化交付 | 17–20 | 待做 | 回归脚本、缺陷单、报告、验收表 |

## 固定起点

```bash
cd /home/hry/CLRerNet/2027-study
bash scripts/verify_runtime.sh
```

只有出现 `RUNTIME_PREFLIGHT_PASSED` 才进入本周任务。预检脚本和运行时路径见 `scripts/runtime_env.sh`、`docs/environment_and_install_locations.md`。
