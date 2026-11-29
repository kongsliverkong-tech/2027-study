# OpenSCENARIO 学习资产

AEB_FollowLead.xosc 是一份可解析的 OpenSCENARIO 1.1 格式学习资产，表达主车跟车、前车在 2 秒后制动、仿真在 10 秒结束。

本次只完成 XML 结构和关键语义元素的自动检查；没有安装 CARLA ScenarioRunner，因而没有把它标记为已在 CARLA 中执行。后续在具备 CARLA Server 的机器上，应以该文件为输入运行 ScenarioRunner，并记录碰撞、TTC、最小间距和场景执行状态。
