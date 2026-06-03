# API 压测工作区

本仓库用于管理 API 压力测试相关的策略文档、JMeter 脚本、原始证据、分析文档和测试报告。

当前测试模型：

- 压测同一个服务。
- 该服务下有多个 API。
- 每个 API 单独压测。
- 所有 API 默认共用同一套环境、基础设施、监控指标和 SLO 定义。
- JMeter 是主要压测工具。
- 测试结果同时按“测试类型”和“API”两个视角记录。

英文主文档：[README.md](README.md)

## 目标

这个工作区的目标是让压测结果具备：

- 可复现：其他工程师可以用同样输入重新执行。
- 可追溯：每个结论都能关联到 JMeter、监控、日志、trace 或数据库证据。
- 可对比：不同 API、测试类型、版本、环境变更之间可以横向比较。
- 可行动：每个问题都能落到明确建议、风险或后续动作。

## 目录说明

```text
strategy/        共享策略、架构、API 清单、环境、工作负载模型、SLO 和假设
test-plans/      JMeter .jmx、环境 properties、测试数据和 payload
reports/         按测试类型记录的执行报告和整体汇总
reports/by-api/  按 API 汇总所有测试类型结果
analysis/        瓶颈、错误、数据库、依赖、成本和调优分析
evidence/        JMeter HTML、.jtl、截图、日志、trace、数据库快照等原始证据
runbooks/        执行、指标采集、结果解读说明书
AGENTS.md        给后续 agent 使用的项目说明和报告回填规则
```

## 关键文档

| 文档 | 用途 |
|---|---|
| `strategy/00-overview.md` | 项目目标、范围和输出 |
| `strategy/01-test-strategy.md` | 全局压测方法和通过 / 失败模型 |
| `strategy/02-architecture.md` | 端到端架构和流量路径 |
| `strategy/03-api-catalog.md` | 被单独压测的 API 清单 |
| `strategy/04-test-scope.md` | 测试范围和排除范围 |
| `strategy/05-environment-and-infra.md` | 共享环境和基础设施 |
| `strategy/06-workload-model.md` | 每个 API 的负载目标、payload 和数据模型 |
| `strategy/07-metrics-and-slo.md` | 指标、阈值和成功标准 |
| `strategy/09-single-api-test-model.md` | 多 API 单独压测的组织方式 |
| `runbooks/jmeter-performance-test-guide.zh-CN.md` | 中文 JMeter 执行说明书 |
| `runbooks/jmeter-execution-manual.md` | 英文 JMeter 执行说明书 |
| `reports/by-api/_template.md` | 单 API 汇总报告模板 |

## 推荐工作流

1. 在 `strategy/` 下补齐共享服务上下文。
2. 在 `strategy/03-api-catalog.md` 中填写 API 清单。
3. 在 `strategy/06-workload-model.md` 中定义每个 API 的负载目标。
4. 在 `test-plans/jmeter/` 中准备 JMeter 脚本。
5. 在 `test-plans/config/` 中准备环境配置。
6. 每次只执行一个 API 的一个测试类型。
7. 将 JMeter 结果、监控截图、日志、trace、DB 证据保存到 `evidence/`。
8. 将 `reports/<test-type>/report.md` 复制为 `reports/<test-type>/<api-id>/<run-id>.md`，然后回填复制后的运行报告。
9. 更新或创建对应的 `reports/by-api/<api-id>.md`。
10. 当本次结果改变整体结论时，更新 `reports/01-overall-results.md` 和 `analysis/`。
11. 所有 API 的必要测试完成后，整理 `reports/00-executive-summary.md`。

## 测试类型

| 测试类型 | 目的 | 运行报告模板 |
|---|---|---|
| Baseline | 建立低负载基准 | `reports/baseline/report.md` |
| Load | 验证目标负载 | `reports/load/report.md` |
| Capacity | 找到满足 SLO 的最大安全容量 | `reports/capacity/report.md` |
| Stress | 观察超过预期后的退化方式 | `reports/stress/report.md` |
| Spike | 验证突发流量和恢复能力 | `reports/spike/report.md` |
| Soak | 发现长时间稳定性问题 | `reports/soak/report.md` |
| Breakpoint | 找到硬失败点或不可接受点 | `reports/breakpoint/report.md` |
| Recovery | 验证超载或故障后的恢复能力 | `reports/recovery/report.md` |
| Scalability | 评估扩容收益 | `reports/scalability/report.md` |

## 报告模型

按测试类型记录单次执行：

```text
reports/<test-type>/report.md
```

`report.md` 是该测试类型的运行报告模板。多个 API 单独压测时，不要把真实结果直接回填到这个共享模板里。

每次真实执行时，复制为：

```text
reports/<test-type>/<api-id>/<run-id>.md
```

例如：

```text
reports/spike/create-order/create-order-spike-2026-06-03-run-01.md
```

复制后的运行报告必须能直接看到本次测试的持续时间、并发、ramp-up、hold、target RPS、actual RPS、证据和结论。

按 API 汇总跨测试类型结果：

```text
reports/by-api/<api-id>.md
```

创建新 API 报告时，从 `reports/by-api/_template.md` 复制。

## 证据命名

推荐 Run ID：

```text
<api-id>-<test-type>-<yyyy-mm-dd>-run-<nn>
```

示例：

```text
create-order-capacity-2026-06-03-run-01
```

推荐证据目录：

```text
evidence/
  jmeter-html/<api-id>/<test-type>/<run-id>/
    result.jtl
    jmeter.log
    html-report/
  grafana-screenshots/<api-id>/<test-type>/<run-id>/
  logs/<api-id>/<test-type>/<run-id>/
  traces/<api-id>/<test-type>/<run-id>/
  db-snapshots/<api-id>/<test-type>/<run-id>/
```

## 报告回填所需材料

压测后尽量提供：

- API ID、method、path
- 测试类型和执行日期
- JMeter `.jmx`
- JMeter `.properties`
- JMeter `.jtl`
- JMeter HTML report
- JMeter 执行命令和日志
- Grafana / APM 截图或指标导出
- 测试窗口内的应用日志和 trace
- DB 指标或慢查询证据
- 环境名称和应用版本
- 执行过程中的人工观察

## 报告完成规则

每份报告必须在不打开 JMeter 脚本的情况下也能读懂。

至少包含：

- 被测 API
- 实际执行策略：持续时间、并发、ramp-up、hold、ramp-down、target RPS、actual RPS
- 测试数据和 payload 模型
- 共享环境引用
- JMeter 脚本、properties、数据文件和执行命令
- 成功标准和实际结果
- 原始证据链接
- 发现、结论和后续动作

## 状态约定

| 状态 | 含义 |
|---|---|
| PASS | 满足所有成功标准，没有明显风险 |
| WARN | 主要目标通过，但仍有风险、异常或后续动作 |
| FAIL | 一个或多个成功标准未通过 |
