# 自动驾驶仿真测试工程师：20 周可完成、可复现主线计划

> 适用范围：当前这台电脑和本仓库。该计划以已经验证的 **SUMO + MetaDrive + ROS 2** 为主线；不把 CARLA、ScenarioRunner、远程服务器或新的网络下载作为任何必修周的前置条件。
>
> 最后更新：2026-11-29。执行前和每周开始前，先运行 `bash scripts/verify_runtime.sh`。只有输出 `RUNTIME_PREFLIGHT_PASSED`，才进入本周任务。

## 1. 成功定义与边界

20 周结束时，不以“安装过软件”作为成果，而必须同时具备下列可复查内容：

1. AEB 跟车的需求、场景、指标、通过/失败判定和 81 例参数矩阵；
2. SUMO 路网运行记录、TraCI 运行时控制记录和三档交通密度对比；
3. MetaDrive 无渲染交叉口场景的批量结果，至少有一个可复现失败案例；
4. ROS 2 话题发布、订阅和 rosbag 记录；
5. 回归门槛、三张缺陷单、最终测试报告和面试演示稿；
6. 任意第三方只需要使用本仓库、下列固定运行时和本文件命令，即可重跑证据。

**不计入主线完成条件：** CARLA 真机渲染、ScenarioRunner 执行、GPU 模型训练、ROS 系统级安装。它们是增强项，不应因网络或镜像失效阻止学习主线。

## 2. 已固定的运行时与禁止替换项

| 能力 | 固定位置或镜像 | 已验证方式 | 用途 |
|---|---|---|---|
| 项目 Python | `/home/hry/CLRerNet/2027-study/.venv/bin/python` | `pytest` 8 passed | 玩具 AEB、报告和单测 |
| MetaDrive Python | `/home/hry/CLRerNet/.runtime_envs/metadrive-py311-shared/bin/python` | headless reset + step 成功 | 第 11、12、17、20 周 |
| MetaDrive 源码/资源 | `/home/hry/CLRerNet/.runtime_envs/metadrive-src-0.4.3` | assets 解压完整性已校验 | 离线运行，不重复下载 |
| SUMO | `/home/hry/CLRerNet/.runtime_envs/sumo-1.12.0/usr/bin/sumo` | `sumo --version` | 第 6、13、14、20 周 |
| SUMO 动态库和 TraCI | `.runtime_envs/sumo-1.12.0-deps`、`.runtime_envs/sumo-1.12.0/usr/lib/python3.10/site-packages` | `import traci` 成功 | 第 13、14 周 |
| ROS 2 | `docker.1ms.run/library/ros:humble-ros-base-jammy` | rclpy、pub/sub、`ros2 bag` 成功 | 第 15、16、20 周 |

不要改用系统 `python`、随机 `pip install`、`latest` Docker 标签或未记录的镜像源。若某路径失效，先在 Git 记录问题和替代方案；不得静默换版本后比较实验结果。

## 3. 每次开工的统一操作

在终端执行：

```bash
cd /home/hry/CLRerNet/2027-study
bash scripts/verify_runtime.sh
source scripts/runtime_env.sh
```

预检依次验证：项目单测、SUMO/TraCI、MetaDrive 20 步 headless smoke、ROS 2 镜像及发布订阅。成功信号是最后一行：

```text
RUNTIME_PREFLIGHT_PASSED
```

预检失败时停止本周工作，按下面顺序处理：

1. `STUDY_PY` 失败：在仓库根目录执行 `python -m venv .venv` 后，按 `pyproject.toml` 重装项目依赖；不要碰 MetaDrive 环境。
2. SUMO/TraCI 失败：检查 `.runtime_envs/sumo-1.12.0` 和 `.runtime_envs/sumo-1.12.0-deps` 是否仍存在；重新 `source scripts/runtime_env.sh`。
3. MetaDrive 失败：确认 `metadrive-src-0.4.3/metadrive/assets/version.txt` 为 `0.4.3`，再执行 smoke。不要把失败误写为场景结论。
4. ROS 2 失败：先运行 `docker image inspect "$ROS_IMAGE"`。镜像不可用只影响第 15、16、20 周；其余周继续。

## 4. 统一的产物和判定规则

- 机器生成数据写入 `artifacts/`（已忽略，不提交），便于反复重跑。
- 可审阅结论写入 `docs/`，代码写入 `scripts/`、`src/`、`tests/`，这些必须提交 Git。
- 每一个失败必须保留：输入配置、执行命令、结果文件、判定指标和复现命令。
- 每周结束执行：`git status --short`、`git diff --check`、相应测试命令；通过才提交。
- “通过”只表示已定义的测试门槛通过，不表示真实车辆安全。

## 5. 20 周逐周执行表

### 第 1 周：建立可复现基线（已验证，可重复）

**目标：** 确认仓库与所有主线运行时一致。

1. 执行 `bash scripts/verify_runtime.sh`。
2. 执行 `git log -3 --oneline`，记录当前提交。
3. 在 `docs/execution_log.md` 追加本次日期、预检结果和任何异常。

**完成条件：** 预检通过；日志含日期和 `RUNTIME_PREFLIGHT_PASSED`。
**失败处理：** 只处理预检失败项，不进入后续场景开发。

### 第 2 周：读懂一维跟车模型（已验证，可重复）

**目标：** 能解释主车速度、前车距离、制动动作如何影响状态。

1. 阅读 `src/ad_sim_test_lab/model.py`。
2. 执行：`$STUDY_PY -m pytest -q tests/test_model.py`。
3. 在 `docs/model_notes.md` 写出状态、动作、一步更新公式和一个数值例子。

**完成条件：** 模型单测通过；笔记包含变量单位和一个手算例子。

### 第 3 周：固定安全指标和判定器（已验证，可重复）

**目标：** 明确不能只看“撞没撞”，还要看最小间距和 TTC。

1. 阅读 `metrics.py`、`oracle.py` 和 `tests/test_oracle.py`。
2. 执行：`$STUDY_PY -m pytest -q tests/test_oracle.py`。
3. 在 `docs/metric_definition.md` 写清碰撞、最小间距、最小 TTC 的公式、阈值和单位。

**完成条件：** 单测通过；三个指标都有定义、阈值和解释。

### 第 4 周：场景配置与正反对照（已验证，可重复）

**目标：** 同一测试目标必须同时有预期失败和预期通过的对照。

```bash
$STUDY_PY -m ad_sim_test_lab.runner --scenario scenarios/aeb_basic.yaml --output artifacts/aeb_basic
$STUDY_PY -m ad_sim_test_lab.runner --scenario scenarios/aeb_safe.yaml --output artifacts/aeb_safe
```

1. 比较两个目录中的轨迹和判定 JSON。
2. 在 `docs/aeb_case_comparison.md` 写出仅改变了哪些参数、为什么一个失败而另一个通过。

**完成条件：** basic 为 FAIL、safe 为 PASS；不得修改判定器来掩盖 basic 的失败。

### 第 5 周：AEB 测试规格（已验证，可重复）

**目标：** 将“测什么”写成可评审规格，而不是口头描述。

1. 阅读并修订 `docs/aeb_test_spec.md`。
2. 必须包含：目标、范围、初始条件、触发条件、指标、阈值、通过准则、复现命令和非覆盖范围。
3. 用第 4 周两个场景逐项核对规格是否足以解释结果。

**完成条件：** 规格能让另一人不读代码也知道如何判断 PASS/FAIL。

### 第 6 周：SUMO 路网和背景交通（已验证，可重复）

**目标：** 得到真实 SUMO 运行产物，不把 XML 静态文件当作运行结果。

```bash
source scripts/runtime_env.sh
mkdir -p artifacts/sumo_aeb
cd sumo
sumo -c aeb_straight.sumocfg \
  --tripinfo-output ../artifacts/sumo_aeb/tripinfo.xml \
  --summary-output ../artifacts/sumo_aeb/summary.xml
cd ..
```

1. 检查两个 XML 存在且非空。
2. 在 `docs/sumo_run_notes.md` 写明网络、路由、背景车和仿真时间。

**完成条件：** SUMO 退出码为 0；tripinfo 与 summary 均产生。

### 第 7 周：81 例参数批量测试（已验证，可重复）

**目标：** 用场景矩阵代替单次“看起来能跑”。

```bash
$STUDY_PY -m ad_sim_test_lab.suite --suite scenarios/aeb_toy_matrix.yaml
```

1. 记录生成的 CSV、JSON、Markdown 路径。
2. 核对总例数 81；保存通过、失败和通过率。

**完成条件：** 总数为 81，且保留失败案例，不删除失败行。

### 第 8 周：失败案例归因

**目标：** 对第 7 周至少 3 个失败 case 做可复现归因。

1. 从批量 CSV 选取三个不同临界条件的 FAIL。
2. 对每个 case 在 `docs/failure_analysis.md` 写：`case_id`、输入参数、指标、根因假设、复现命令、修复建议和“修复后仍需验证什么”。
3. 用相同 YAML/参数重新运行一次，确认 case_id 和结论一致。

**完成条件：** 三个 case 都可由命令复现；原因必须指向指标和轨迹，不能写“感觉太近”。

### 第 9 周：OpenSCENARIO 的静态场景表达（已验证，可重复）

**目标：** 读懂实体、触发条件和动作，但不把静态检查误称为仿真执行。

```bash
$STUDY_PY -m ad_sim_test_lab.xosc_check openscenario/AEB_FollowLead.xosc
```

1. 在 `openscenario/README.md` 写 Ego、Lead、距离条件、制动动作和通过/失败边界。
2. 在文档明确标注：当前仅完成结构检查。

**完成条件：** 检查器通过；文档没有“CARLA 已执行”的表述。

### 第 10 周：CARLA 可选增强分支（非阻塞）

**目标：** 了解 OpenSCENARIO 到 ScenarioRunner 的接口边界。

1. 主线学习者只需完成 `docs/carla_optional_boundary.md`：列出 CARLA Server、Python API、地图、ScenarioRunner 版本必须匹配的原因。
2. 若未来拿到可用远程 GPU Server，才执行 `AEB_FollowLead.xosc`，保存 Server 版本、启动命令、ScenarioRunner 日志和判定。
3. 无可用 Server 时跳过执行，不补装未知镜像，不影响第 11 周。

**完成条件：** 边界说明完成；有实际日志时才标记“增强分支已执行”。

### 第 11 周：MetaDrive 基础回归（已验证，可重复）

**目标：** 验证轻量仿真器在无渲染模式下可稳定工作。

```bash
$METADRIVE_PY scripts/metadrive_headless_smoke.py \
  --steps 50 --seed 0 --output artifacts/metadrive_headless_smoke.json
```

检查 JSON 中 `passed: true`、`executed_steps: 50`、`crash: false`、`max_cost: 0.0`。

**完成条件：** 以上四项满足；将命令和结果写入 `docs/execution_log.md`。

### 第 12 周：MetaDrive 交叉口测试集

**目标：** 从 smoke 进阶为可比较的交叉口测试，而不是追求画面。

1. 新建 `scripts/metadrive_intersection_suite.py`，固定 `use_render=False`、`map="X"`、种子 `[0, 1, 2]`。
2. 每个种子至少运行 200 步，记录：种子、步数、总 reward、最大 cost、crash、terminated、truncated。
3. 输出 `artifacts/metadrive_intersection/result.json`，在 `docs/metadrive_intersection_report.md` 汇总三行结果。
4. 人为加入一个高风险参数组（如更高交通密度或更激进动作），以得到或解释一个失败/高 cost 结果；不能通过删除该组来提高通过率。

**最小启动验证：**

```bash
$METADRIVE_PY -c 'from metadrive import MetaDriveEnv; e=MetaDriveEnv({"use_render":False,"map":"X","num_scenarios":1,"start_seed":0,"log_level":50}); e.reset(seed=0); print("X_MAP_READY"); e.close()'
```

**完成条件：** 三个固定种子都有 JSON 结果；至少一组风险场景有明确解释。

### 第 13 周：SUMO TraCI 运行时控制

**目标：** 从“启动 SUMO”进阶到“Python 在仿真过程中读取和控制状态”。

1. 新建 `scripts/traci_probe.py`，使用 `traci.start(["sumo", "-c", "sumo/aeb_straight.sumocfg"])`。
2. 循环至少 100 次 `traci.simulationStep()`；每 10 步记录仿真时间、车辆 ID 数和第一辆车速度。
3. 正常调用 `traci.close()`，将记录写到 `artifacts/traci_probe.csv`。

```bash
source scripts/runtime_env.sh
$METADRIVE_PY scripts/traci_probe.py --output artifacts/traci_probe.csv
```

**完成条件：** CSV 至少 10 行，时间单调递增，脚本退出码为 0。这里使用 `$METADRIVE_PY` 是为了固定 Python 3.11；TraCI 路径由 `runtime_env.sh` 提供。

### 第 14 周：背景交通密度对比

**目标：** 说明背景交通变化怎样影响被测系统的测试压力。

1. 复制并维护低/中/高三个路由配置：`sumo/aeb_density_low.rou.xml`、`...medium...`、`...high...`。
2. 对每个配置运行第 6 周命令和第 13 周 TraCI 脚本。
3. 输出 `reports/generated/sumo_density_comparison.md`，表中至少有：配置名、车辆数、平均速度、运行步数、异常/拥堵观察。

**完成条件：** 三档配置可独立运行；报告不只给截图，必须给原始 CSV/XML 路径。

### 第 15 周：ROS 2 基础运行时（已验证，可重复）

**目标：** 不做系统级安装，在固定容器中练习 ROS 节点。

```bash
source scripts/runtime_env.sh
docker run --rm -v /home/hry/CLRerNet/ros2-lab:/workspace:ro "$ROS_IMAGE" \
  bash -lc 'source /opt/ros/humble/setup.bash && python3 /workspace/ros2_smoke.py'
```

**完成条件：** 输出 `received: ['ros2_smoke_ok']` 与 `passed: True`。

### 第 16 周：把测试状态发布为 ROS 2 话题并记录 rosbag

**目标：** 将“仿真结果文件”转化为可订阅的测试状态话题。

1. 在 `ros2-lab/` 新建 `ad_sim_status_publisher.py`：读取第 12 或第 13 周 JSON/CSV，发布 `/ad_sim_test_lab/status`，消息包含 `case_id`、`passed`、`max_cost`、`crash`。
2. 在同一容器中启动 `ros2 bag record -o /workspace/artifacts/rosbag_status /ad_sim_test_lab/status`，再启动发布者。
3. 停止 recorder 后运行 `ros2 bag info /workspace/artifacts/rosbag_status`，将输出抄到 `docs/rosbag_evidence.md`。

**完成条件：** bag 目录存在，`ros2 bag info` 显示至少一条消息；消息字段能追溯到原始测试结果。

### 第 17 周：回归门槛

**目标：** 把“本次跑通”变成以后可自动防回归的门槛。

1. 在 `tests/` 为第 4 周 AEB、指标判定和第 12 周结果格式新增单测。
2. 在 `docs/regression_gate.md` 固定：项目单测必须全绿；81 例矩阵总数必须为 81；MetaDrive baseline 不得 crash；SUMO 三档运行均退出 0。
3. 新建 `scripts/run_regression.sh`，依次执行这些命令并以非零退出码表示门槛失败。

**完成条件：** `bash scripts/run_regression.sh` 有一次完整 PASS 记录；故意改坏一个阈值时脚本必须失败。

### 第 18 周：缺陷单与失败归因

**目标：** 练习仿真测试工程师最重要的交付形式：可交给开发定位的缺陷单。

1. 在 `docs/defects/` 写三份 Markdown：AEB 边界失败、SUMO 密集流异常、MetaDrive 高风险 case。
2. 每份严格包含：标题、版本、环境、前置条件、复现步骤、实际结果、期望结果、证据路径、严重级别、根因假设和回归建议。
3. 任何未知根因必须标“假设”，不得写成事实。

**完成条件：** 他人能只凭缺陷单和仓库重跑；三份均链接真实工件。

### 第 19 周：作品集报告与演示材料

**目标：** 让面试官 10 分钟内看到完整测试闭环。

1. 更新 `README.md`：问题、架构、运行环境、最快复现命令、核心结果、局限与后续计划。
2. 新建 `docs/final_test_report.md`：目标 → 场景 → 指标 → 执行 → 结果 → 失败 → 风险 → 结论。
3. 新建 `docs/interview_demo.md`：准备 3 分钟项目介绍、3 个失败案例、3 个技术问答。

**完成条件：** 从空终端按 README 可完成预检和至少一个 AEB、SUMO、MetaDrive、ROS 演示。

### 第 20 周：主线验收与模拟面试

**目标：** 证明能独立完成“场景设计 → 执行 → 判定 → 归因 → 报告”的闭环。

1. 执行 `bash scripts/verify_runtime.sh`。
2. 执行第 4、6、7、11、12、13、14、16、17 周的固定命令。
3. 检查所有报告链接的输入、输出和命令都存在。
4. 按 `docs/interview_demo.md` 录制或现场演示 10 分钟。
5. 在 `docs/final_acceptance.md` 填写每个门槛的 PASS/FAIL、证据路径和未解决风险。

**完成条件：** 主线所有门槛 PASS，或每个 FAIL 都有保留工件和明确下一步。没有 CARLA 不构成 FAIL。

## 6. 每周结束模板

复制到周报或提交说明中：

```text
周次：
本周目标：
执行命令：
实际结果（PASS/FAIL，带数字）：
证据文件：
失败或风险：
下周唯一目标：
Git 提交：
```

这套模板的关键是“结果必须可以重跑”。若没有命令、数据和判定，不能写成已完成。

## 7. CARLA 恢复条件（仅增强）

只有同时满足以下条件才恢复第 10 周执行分支：固定版本 CARLA Server 镜像或远程服务器可启动、匹配的 Python API 可导入、地图资源可加载、ScenarioRunner 有版本记录。完成前，`openscenario/AEB_FollowLead.xosc` 只允许标注为“静态结构检查通过”。
