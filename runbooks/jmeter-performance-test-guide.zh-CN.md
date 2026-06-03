# JMeter API 压测执行说明书

## 1. 文档目的

本文档用于指导 API 压力测试的准备、执行、监控、产物归档和报告回填。

适用测试类型：

- Baseline Test：基准测试
- Load Test：目标负载测试
- Capacity Test：容量测试
- Stress Test：压力 / 超载测试
- Spike Test：突增流量测试
- Soak Test：长稳测试
- Breakpoint Test：极限点测试
- Recovery Test：恢复能力测试
- Scalability Test：扩展性测试

## 2. 压测前必须确认的信息

每次压测前，请先确认以下信息。缺失的信息可以先保留为 `TODO`，但正式报告中应尽量补齐。

| 项目 | 是否必须 | 说明 |
|---|---|---|
| 被测环境 | 是 | dev / staging / prod-like 等 |
| API Base URL | 是 | 例如 `https://api.example.com` |
| 被测应用版本 | 是 | Git commit、镜像 tag、release version |
| JMeter `.jmx` 文件 | 是 | 放在 `test-plans/jmeter/` |
| JMeter properties 文件 | 是 | 放在 `test-plans/config/` |
| 测试数据 | 是 | CSV、payload、用户数据、token 等 |
| 压测目标 | 是 | 本次要证明什么 |
| 成功标准 | 是 | P95、P99、错误率、恢复时间等 |
| 停止条件 | 是 | 特别是 stress / breakpoint |
| 监控面板 | 是 | Grafana、APM、日志、云监控等 |
| 依赖服务状态 | 建议 | DB、cache、queue、第三方服务 |
| 通知相关方 | 视情况 | 共享环境或高风险测试建议通知 |

## 3. 推荐执行流程

推荐按以下顺序执行，避免一开始就进入高风险测试：

1. Baseline：先建立低负载基准。
2. Load：验证目标生产负载。
3. Capacity：逐步加压，找到最大安全容量。
4. Stress：超过预期峰值，观察系统如何退化。
5. Spike：模拟突发流量，验证恢复能力。
6. Soak：长时间运行，观察资源泄漏和稳定性。
7. Breakpoint：寻找硬失败点或不可接受点。
8. Recovery：验证故障或超载后的恢复。
9. Scalability：比较不同扩容规格下的收益。

如果当前目标是评估 `api-adapter` 需要多少个 pod 才能稳定达到 100 TPS，请优先按照专用手册执行：

```text
runbooks/api-adapter-100tps-pod-sizing.zh-CN.md
```

该手册的核心顺序是：

1. 固定 `api-adapter` 为 1 个 pod。
2. 跑 baseline，确认脚本和环境正常。
3. 跑 capacity，得到单 pod 最大安全 TPS。
4. 用安全余量推算推荐 pod 数。
5. 扩容到推荐 pod 数后跑 100 TPS load。
6. 跑 30 分钟 soak，验证稳定性。

当前 `api-adapter` 不需要鉴权，JMeter 脚本不会发送 `Authorization` header。

## 4. JMeter 脚本要求

每个 `.jmx` 建议包含：

- Thread Group 或 Concurrency Thread Group
- HTTP Request Defaults
- HTTP Header Manager
- 认证逻辑，例如 token、cookie、签名；如果 API 不需要鉴权，不要添加空鉴权 header
- CSV Data Set Config
- 请求参数化
- 响应断言，包括状态码和关键业务字段
- Timer，用于模拟真实 think time
- Simple Data Writer，用于输出 `.jtl`
- 必要时添加 Backend Listener

注意：

- 正式压测不要使用 GUI 模式执行。
- 高并发测试时不要启用 View Results Tree 等 GUI listener。
- 环境地址、线程数、ramp-up、hold 时间、目标 RPS 应尽量放在 `.properties` 文件里。

## 5. Properties 文件示例

建议每个环境一个配置文件：

```text
test-plans/config/dev.properties
test-plans/config/staging.properties
test-plans/config/prod-like.properties
```

示例：

```properties
api_protocol=http
api_host=api.example.com
api_port=80
api_method=POST
api_path=/api/path
load_threads=100
load_ramp_up_seconds=300
load_hold_seconds=1800
load_target_rps=100
connect_timeout_ms=5000
response_timeout_ms=30000
```

当前 `api-adapter` 的 JMeter 脚本已经生成在：

```text
test-plans/jmeter/api-adapter-baseline-test.jmx
test-plans/jmeter/api-adapter-load-test.jmx
test-plans/jmeter/api-adapter-capacity-test.jmx
test-plans/jmeter/api-adapter-stress-test.jmx
test-plans/jmeter/api-adapter-spike-test.jmx
test-plans/jmeter/api-adapter-soak-test.jmx
test-plans/jmeter/api-adapter-breakpoint-test.jmx
test-plans/jmeter/api-adapter-recovery-test.jmx
test-plans/jmeter/api-adapter-scalability-test.jmx
```

## 6. 单机非 GUI 执行命令

推荐使用 wrapper 脚本执行。示例：执行 `api-adapter` load test。

```bash
test-plans/bin/run-jmeter-api-test.sh api-adapter load staging 2026-06-03 01
```

wrapper 会自动输出：

```text
evidence/jmeter-html/api-adapter/load/api-adapter-load-2026-06-03-run-01/result.jtl
evidence/jmeter-html/api-adapter/load/api-adapter-load-2026-06-03-run-01/jmeter.log
evidence/jmeter-html/api-adapter/load/api-adapter-load-2026-06-03-run-01/html-report/
```

也可以直接执行 JMeter。示例：执行 spike test。

```bash
export JVM_ARGS="-Xms2g -Xmx4g -XX:+UseG1GC"

jmeter \
  -n \
  -t test-plans/jmeter/api-adapter-spike-test.jmx \
  -q test-plans/config/staging.properties \
  -l evidence/jmeter-html/api-adapter/spike/api-adapter-spike-2026-06-03-run-01/result.jtl \
  -e \
  -o evidence/jmeter-html/api-adapter/spike/api-adapter-spike-2026-06-03-run-01/html-report
```

参数说明：

| 参数 | 说明 |
|---|---|
| `-n` | 非 GUI 模式 |
| `-t` | 指定 JMeter `.jmx` 文件 |
| `-q` | 加载 properties 文件 |
| `-l` | 输出原始 `.jtl` 结果 |
| `-e` | 生成 HTML report |
| `-o` | HTML report 输出目录，目录必须不存在或为空 |

## 7. 分布式执行命令

当单台压测机无法产生足够流量时，使用 JMeter 分布式模式。

Worker 节点启动：

```bash
jmeter-server
```

Controller 节点执行：

```bash
jmeter \
  -n \
  -t test-plans/jmeter/api-adapter-capacity-test.jmx \
  -q test-plans/config/staging.properties \
  -R <worker-1-ip>,<worker-2-ip>,<worker-3-ip> \
  -l evidence/jmeter-html/api-adapter/capacity/api-adapter-capacity-2026-06-03-run-01/result.jtl \
  -e \
  -o evidence/jmeter-html/api-adapter/capacity/api-adapter-capacity-2026-06-03-run-01/html-report
```

分布式执行注意事项：

- 所有机器 JMeter 版本一致。
- 所有机器 Java 版本一致。
- 当前生成的 `api-adapter` JMeter 脚本不需要额外 plugins；只有未来自定义脚本使用插件时，才需要在所有机器安装相同 plugins。
- CSV、payload、properties 文件要同步到所有 worker。
- Controller 和 worker 之间网络端口要可达。
- 同时监控每台压测机 CPU、内存、网络和文件句柄。
- 如果压测机 CPU 长时间超过 85%，测试结果可能不可信。

## 8. 各测试类型怎么执行和记录

## 8.1 Baseline Test

目的：建立低负载基准。

应记录：

- 持续时间
- 并发数或目标 RPS
- P50 / P95 / P99
- 错误率
- 服务端资源基线

报告模板：

```text
reports/baseline/report.md
```

## 8.2 Load Test

目的：验证目标生产负载下是否满足 SLO。

应记录：

- 目标并发或目标 RPS
- ramp-up 时间
- hold 时间
- 请求比例
- P95 / P99
- 错误率
- CPU、内存、DB、cache、queue 指标

报告模板：

```text
reports/load/report.md
```

## 8.3 Capacity Test

目的：找到满足 SLO 的最大安全容量。

推荐方式：阶梯式加压。

示例：

| Step | Duration | Concurrent Users | Target RPS |
|---|---:|---:|---:|
| Step 1 | 10 min | 100 | 500 |
| Step 2 | 10 min | 200 | 1000 |
| Step 3 | 10 min | 300 | 1500 |

应记录：

- 最高通过档位
- 第一个失败档位
- 推荐安全容量
- 建议安全水位
- 首个瓶颈组件

如果目标是评估达到 100 TPS 需要多少个 pod，先固定 `api-adapter` 为 1 个 pod 跑 capacity。单 pod 最大安全 TPS = 最高通过档位的实际 TPS。推荐 pod 数不要按极限值计算，建议使用 75% 安全水位：

```text
单 pod 推荐运行 TPS = 单 pod 最大安全 TPS * 0.75
推荐 pod 数 = ceil(100 / 单 pod 推荐运行 TPS)
```

报告模板：

```text
reports/capacity/report.md
```

## 8.4 Stress Test

目的：超过预期峰值，观察系统如何退化。

应记录：

- 超载阶段持续多久
- 并发或 RPS 如何增加
- 从哪个点开始延迟明显上升
- 从哪个点开始出现错误
- 是否出现重启、超时、连接池耗尽、队列堆积
- 停止测试的原因

报告模板：

```text
reports/stress/report.md
```

## 8.5 Spike Test

目的：验证突发流量下的稳定性和恢复能力。

典型策略：

| Phase | Duration | Concurrent Users | Ramp-up | 说明 |
|---|---:|---:|---:|---|
| Warm-up | 5-10 min | 低并发 | 1-5 min | 建立正常状态 |
| Spike-up | 30 sec - 2 min | 低并发 -> 高并发 | 极短 | 模拟流量突增 |
| Spike hold | 5-15 min | 高并发 | N/A | 观察突增期间表现 |
| Recovery | 10-15 min | 回到低并发 | 30 sec - 2 min | 观察恢复时间 |

应记录：

- 突增前并发 / RPS
- 突增目标并发 / RPS
- 突增过程持续多久
- 高峰保持多久
- 恢复观察多久
- 系统多久恢复到基线
- 突增期间最大 P95 / P99
- 突增期间最大错误率

报告模板：

```text
reports/spike/report.md
```

## 8.6 Soak Test

目的：长时间运行，发现资源泄漏和稳定性问题。

推荐持续时间：

- 当前 `api-adapter` 100 TPS 评估：30 分钟
- 常规最低：4 小时
- 常见：8-12 小时
- 更严格：24 小时或更长

当前 `api-adapter` JMeter properties 使用：

```properties
soak_hold_seconds=1800
```

应记录：

- 内存是否持续增长
- GC 是否恶化
- DB connection 是否泄漏
- 线程数是否持续增长
- 队列是否持续堆积
- 延迟是否随时间上升
- 错误率是否随时间上升

报告模板：

```text
reports/soak/report.md
```

## 8.7 Breakpoint Test

目的：找到系统硬失败点或不可接受点。

执行前必须定义停止条件。

常见停止条件：

- 错误率超过指定阈值并持续若干分钟
- P95 超过指定阈值并持续若干分钟
- 服务反复重启
- DB 或关键依赖被打满
- 队列持续堆积且无法恢复
- 共享环境受到影响

报告模板：

```text
reports/breakpoint/report.md
```

## 8.8 Recovery Test

目的：验证系统在超载、故障、重启或依赖异常之后能否恢复。

应记录：

- 故障或超载开始时间
- 故障或超载结束时间
- 恢复到基线耗时
- 是否需要人工介入
- 是否有数据不一致

报告模板：

```text
reports/recovery/report.md
```

## 8.9 Scalability Test

目的：验证扩容是否带来符合预期的吞吐提升或延迟下降。

应记录：

- 每个场景的资源规格
- 每个场景的吞吐
- 每个场景的 P95 / P99
- 每个场景的成本
- 扩容效率
- 推荐规格

报告模板：

```text
reports/scalability/report.md
```

## 9. 监控指标

压测期间至少监控：

| 类型 | 指标 |
|---|---|
| JMeter | active threads、throughput、latency、error rate、load generator CPU / memory / network |
| API | RPS、P50/P95/P99、错误率、CPU、内存、GC、线程池、重启次数 |
| DB | CPU、连接数、慢查询、锁等待、查询延迟 |
| Cache | 命中率、延迟、eviction、连接数 |
| Queue | 队列深度、consumer lag、处理速率 |
| 外部依赖 | 延迟、错误率、限流 |
| 基础设施 | 网络、磁盘、pod 状态、autoscaling 事件 |

## 10. 产物归档规则

推荐目录：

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

示例：

```text
evidence/jmeter-html/api-adapter/spike/api-adapter-spike-2026-06-03-run-01/result.jtl
evidence/jmeter-html/api-adapter/spike/api-adapter-spike-2026-06-03-run-01/html-report/
evidence/grafana-screenshots/api-adapter/spike/api-adapter-spike-2026-06-03-run-01/api-latency.png
```

## 11. 报告回填规则

每次压测后，不要直接填写 `reports/<test-type>/report.md`。该文件是复用模板，应先复制到本次运行报告路径，再填写复制后的文件。

例如 spike test：

```bash
mkdir -p reports/spike/api-adapter
cp reports/spike/report.md reports/spike/api-adapter/api-adapter-spike-2026-06-03-run-01.md
```

然后填写：

```text
reports/spike/api-adapter/api-adapter-spike-2026-06-03-run-01.md
reports/by-api/api-adapter.md
```

必须填写：

- Test Metadata
- Executed Strategy
- Transaction / Sampler Results
- Results
- Evidence
- Findings and Conclusion

其中 `Executed Strategy` 必须能直接看到：

- 每个阶段持续多久
- 每个阶段多少并发
- ramp-up 多久
- 目标 RPS
- 实际 RPS
- 是否有 recovery 阶段

## 12. 你后续给我什么，我可以帮你回填

压测结束后，你可以把以下产物给我：

- JMeter `.jmx`
- JMeter `.properties`
- JMeter `.jtl`
- JMeter HTML report 文件夹或截图
- JMeter 执行命令
- Grafana / APM 截图
- 错误日志
- trace 链接或导出
- DB 慢查询或监控截图
- 被测环境和应用版本
- 本次执行时的人工观察

我可以帮你回填：

- 复制后的运行报告 `reports/<test-type>/<api-id>/<run-id>.md`
- 对应 API 汇总 `reports/by-api/<api-id>.md`
- `reports/01-overall-results.md`
- `reports/00-executive-summary.md`
- `analysis/bottlenecks.md`
- `analysis/error-analysis.md`
- `analysis/tuning-recommendations.md`

## 13. 结果判定建议

每个测试报告建议使用以下状态：

| 状态 | 含义 |
|---|---|
| PASS | 满足所有成功标准，没有明显风险 |
| WARN | 主要目标通过，但存在需要关注的问题 |
| FAIL | 一个或多个成功标准未通过 |

不要只看平均响应时间。正式判断应至少看：

- P95
- P99
- error rate
- timeout
- throughput
- 服务端资源
- 依赖服务状态
- 是否可恢复
