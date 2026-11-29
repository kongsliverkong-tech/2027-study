# SUMO 交通流最小验证

本目录验证交通背景可由 SUMO 执行，不验证 AEB 功能闭环；功能闭环由 scenarios 中可审计的玩具模型完成，二者不可混为一谈。

## 资产

- aeb_straight.net.xml：500 m 单车道路网。
- aeb_straight.rou.xml：前车、主车、背景流。
- aeb_straight.sumocfg：0 到 40 s 的仿真配置。

## 复现

系统安装 SUMO 后运行：

    sumo -c sumo/aeb_straight.sumocfg --tripinfo-output artifacts/sumo_aeb/tripinfo.xml

本次使用临时解包的 SUMO 1.12.0；真实执行命令和结果见 docs/execution_log.md。
