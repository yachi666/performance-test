# api-adapter 100 TPS Pod 数量评估执行手册

## 1. 目标

本手册用于回答两个问题：

1. `api-adapter` 单个 pod 在当前环境中能安全承载多少 TPS。
2. 要稳定达到 100 TPS，推荐部署多少个 pod。

当前已知约定：

- API 不需要鉴权。
- 目标吞吐：100 TPS。
- Soak 测试持续 30 分钟。
- 下游为 SHP 上的 mock HTTP service，空接口，收到请求后立即返回。
- 每次只测试 `api-adapter` 一个 API。

## 2. 执行顺序

按以下顺序执行，不要一开始就直接长时间压 100 TPS：

1. 准备配置和监控。
2. 固定 `api-adapter` 为 1 个 pod。
3. 跑 baseline，确认脚本、环境、监控正常。
4. 跑 capacity，找出单 pod 最大安全 TPS。
5. 根据单 pod 安全容量计算推荐 pod 数。
6. 扩容到推荐 pod 数。
7. 跑 100 TPS load，验证目标负载。
8. 跑 30 分钟 soak，验证稳定性。
9. 如需证明扩容收益，跑 scalability。
10. 归档证据并回填报告。

## 3. 压测前准备

## 3.1 确认 JMeter 资产

确认以下文件存在：

```bash
ls test-plans/jmeter/api-adapter-*-test.jmx
ls test-plans/config/staging.properties
ls test-plans/data/api-adapter/api-adapter-data.csv
ls test-plans/data/api-adapter/payload.json
ls test-plans/bin/run-jmeter-api-test.sh
```

## 3.2 填写环境配置

编辑：

```text
test-plans/config/staging.properties
```

至少填写：

```properties
api_protocol=http
api_host=TODO
api_port=80
api_method=POST
api_path=/TODO
```

如果请求体不是空 JSON，替换：

```text
test-plans/data/api-adapter/payload.json
```

## 3.3 确认服务规格

记录当前 `api-adapter` 规格：

| 项目 | 值 |
|---|---|
| Environment | TODO |
| Application version / image tag | TODO |
| Pod count | TODO |
| CPU per pod | TODO |
| Memory per pod | TODO |
| Autoscaling | TODO |
| Mock downstream pod count / CPU / memory | TODO |
| JMeter host | HKL33 |
| JMeter version | 5.6.3 |

正式比较不同 pod 数时，除 `api-adapter` pod count 外，其他条件应保持一致。

## 3.4 准备监控面板

压测窗口内至少打开并截图这些指标：

| 组件 | 必看指标 |
|---|---|
| JMeter load generator | CPU、memory、network、generated TPS、active threads |
| `api-adapter` | RPS、P50/P95/P99、error rate、CPU、memory、GC、thread pool、restart count |
| Mock downstream | RPS、P95/P99、error rate、CPU、memory、restart count |
| SHP / Kubernetes | pod 状态、HPA 事件、网络错误、重启事件 |

如果 JMeter 机器 CPU 持续超过 85%，本次结果不可信，应降低单机压力或使用分布式 JMeter。

## 4. Step 1：固定单 pod

先把 `api-adapter` 固定为 1 个 pod，并关闭或固定 autoscaling，避免测试期间自动扩缩容影响单 pod 结论。

记录变更时间：

```text
api-adapter scaled to 1 pod at: TODO
```

确认 pod Ready 后再继续。

## 5. Step 2：Baseline 测试

目的：确认脚本、网络、接口、监控、证据目录都正常。

执行：

```bash
test-plans/bin/run-jmeter-api-test.sh api-adapter baseline staging 2026-06-03 01
```

检查：

- JMeter error rate 是否为 0 或接近 0。
- HTTP status 是否符合预期。
- JMeter generated TPS 是否接近 `baseline_target_rps`。
- `api-adapter` 和 mock downstream 是否都有对应流量。
- JMeter 机器 CPU 是否低于 85%。

如果 baseline 失败，不要继续跑 capacity。先修复配置、路径、payload、网络或服务问题。

## 6. Step 3：单 pod Capacity 测试

目的：找出单 pod 在满足 SLO 时的最大安全 TPS。

执行：

```bash
test-plans/bin/run-jmeter-api-test.sh api-adapter capacity staging 2026-06-03 01
```

默认 staging 阶梯：

| Step | Target TPS | Threads | Ramp-up | Hold |
|---|---:|---:|---:|---:|
| 1 | 20 | 20 | 180 sec | 600 sec |
| 2 | 40 | 40 | 60 sec | 600 sec |
| 3 | 60 | 60 | 60 sec | 600 sec |
| 4 | 80 | 80 | 60 sec | 600 sec |
| 5 | 100 | 100 | 60 sec | 600 sec |

如果 baseline 已经显示单 pod 非常轻松，可以在第二轮 capacity 中把阶梯调高，例如：

```properties
capacity_step1_target_rps=50
capacity_step1_threads=50
capacity_step2_target_rps=100
capacity_step2_threads=100
capacity_step3_target_rps=150
capacity_step3_threads=150
capacity_step4_target_rps=200
capacity_step4_threads=200
capacity_step5_target_rps=250
capacity_step5_threads=250
```

每个阶梯结束后记录：

| Step | Target TPS | Actual TPS | P95 | P99 | Error rate | API CPU | API memory | Restart | 结论 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | PASS / WARN / FAIL |
| 2 | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | PASS / WARN / FAIL |
| 3 | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | PASS / WARN / FAIL |
| 4 | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | PASS / WARN / FAIL |
| 5 | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | PASS / WARN / FAIL |

单个 step 同时满足以下条件，才算 PASS：

- Actual TPS 接近 Target TPS。
- Error rate < 1%。
- P95 / P99 满足 `strategy/07-metrics-and-slo.md` 中定义的 SLO。
- `api-adapter` CPU 没有持续超过 75%。
- 没有 pod 重启。
- JMeter load generator 没有饱和。
- mock downstream 没有成为瓶颈。

单 pod 最大安全 TPS = 最高 PASS step 的 actual TPS。

如果第一轮 capacity 出现“某一档通过、下一档失败”，建议围绕这个区间缩小阶梯再跑一轮。例如 60 TPS PASS、80 TPS FAIL，则把下一轮设置为 65 / 70 / 75 / 80 / 85 TPS，避免单 pod 容量结论过粗。

## 7. Step 4：计算推荐 pod 数

不要直接用单 pod 极限容量计算生产 pod 数。建议保留安全余量。

推荐公式：

```text
单 pod 推荐运行 TPS = 单 pod 最大安全 TPS * 0.75
推荐 pod 数 = ceil(100 / 单 pod 推荐运行 TPS)
```

示例：

```text
单 pod 最大安全 TPS = 75
单 pod 推荐运行 TPS = 75 * 0.75 = 56.25
推荐 pod 数 = ceil(100 / 56.25) = 2
```

如果单 pod 在 100 TPS 已经稳定通过，也仍建议至少评估 2 pod 的冗余能力，避免单 pod 失效或滚动发布期间容量不足。

## 8. Step 5：扩容并验证 100 TPS Load

将 `api-adapter` 扩容到推荐 pod 数。

记录：

```text
api-adapter scaled to TODO pods at: TODO
```

确认所有 pod Ready 后，设置 load 目标为 100 TPS：

```properties
load_threads=100
load_ramp_up_seconds=300
load_hold_seconds=1800
load_target_rps=100
```

执行：

```bash
test-plans/bin/run-jmeter-api-test.sh api-adapter load staging 2026-06-03 01
```

通过条件：

- Actual TPS 接近 100。
- Error rate < 1%。
- P95 / P99 满足 SLO。
- 每个 pod 流量分布合理。
- 每个 pod CPU、memory 没有持续异常。
- 没有 pod 重启。
- mock downstream 和 JMeter 没有饱和。

如果不通过：

- 如果所有 pod CPU 都高，增加 pod 或优化应用。
- 如果只有部分 pod 流量高，检查负载均衡。
- 如果 JMeter CPU 高，改用分布式 JMeter。
- 如果 mock downstream 高，先扩容或优化 mock，再重测。
- 如果延迟高但服务端延迟正常，检查网络、网关、TLS、代理或 JMeter。

## 9. Step 6：30 分钟 Soak

Soak 用于证明 100 TPS 不是短时间偶然通过。

确认 properties：

```properties
soak_threads=100
soak_ramp_up_seconds=600
soak_hold_seconds=1800
soak_target_rps=100
```

执行：

```bash
test-plans/bin/run-jmeter-api-test.sh api-adapter soak staging 2026-06-03 01
```

重点看趋势：

- P95 / P99 是否随时间升高。
- Error rate 是否随时间升高。
- Memory 是否持续增长。
- GC 是否越来越频繁或 pause 越来越长。
- Thread pool / connection pool 是否持续升高。
- 是否出现 pod restart。

30 分钟 soak 通过后，才能说当前 pod 数在本次环境和负载模型下可以稳定承载 100 TPS。

## 10. Step 7：Scalability 可选验证

如果需要向团队证明扩容收益，分别在 1 pod、2 pods、3 pods 下执行相同 scalability profile。

每次只改变 `api-adapter` pod count，其他条件保持一致。

执行示例：

```bash
test-plans/bin/run-jmeter-api-test.sh api-adapter scalability staging 2026-06-03 01
test-plans/bin/run-jmeter-api-test.sh api-adapter scalability staging 2026-06-03 02
test-plans/bin/run-jmeter-api-test.sh api-adapter scalability staging 2026-06-03 03
```

记录：

| Pod count | Target TPS | Actual TPS | P95 | P99 | Error rate | Total CPU | 结论 |
|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | TODO | TODO | TODO | TODO | TODO | TODO | TODO |
| 2 | TODO | TODO | TODO | TODO | TODO | TODO | TODO |
| 3 | TODO | TODO | TODO | TODO | TODO | TODO | TODO |

扩容效率：

```text
扩容效率 = 新 pod 数下最大安全 TPS / (1 pod 最大安全 TPS * pod 数)
```

如果扩容效率明显低于预期，瓶颈可能在：

- 网关或 ingress。
- SHP 网络。
- mock downstream。
- 应用内部锁或连接池。
- JMeter load generator。
- CPU / memory request / limit 配置。

## 11. 证据归档

wrapper 脚本会自动生成：

```text
evidence/jmeter-html/api-adapter/<test-type>/<run-id>/
  result.jtl
  jmeter.log
  html-report/
```

还需要手动归档：

```text
evidence/grafana-screenshots/api-adapter/<test-type>/<run-id>/
evidence/logs/api-adapter/<test-type>/<run-id>/
evidence/traces/api-adapter/<test-type>/<run-id>/
```

每次截图文件名建议包含时间窗口和指标名，例如：

```text
api-latency-p95-p99-2026-06-03-1400-1430.png
api-cpu-memory-2026-06-03-1400-1430.png
jmeter-host-cpu-memory-2026-06-03-1400-1430.png
```

## 12. 报告回填

每次真实执行后，按测试类型复制模板：

```bash
mkdir -p reports/capacity/api-adapter
cp reports/capacity/report.md reports/capacity/api-adapter/api-adapter-capacity-2026-06-03-run-01.md
```

然后填写：

```text
reports/capacity/api-adapter/api-adapter-capacity-2026-06-03-run-01.md
reports/load/api-adapter/api-adapter-load-2026-06-03-run-01.md
reports/soak/api-adapter/api-adapter-soak-2026-06-03-run-01.md
reports/by-api/api-adapter.md
```

如果 capacity 识别出瓶颈，同时更新：

```text
analysis/bottlenecks.md
analysis/tuning-recommendations.md
```

如果有明显错误或超时，同时更新：

```text
analysis/error-analysis.md
```

## 13. 最终结论模板

可以用以下格式记录最终推荐：

```text
在 <environment> 环境、<application version> 版本、mock downstream 正常、JMeter 未饱和的前提下：

- 1 pod 最大安全容量：TODO TPS
- 单 pod 推荐运行容量：TODO TPS
- 100 TPS 推荐 pod 数：TODO
- 100 TPS load 测试结论：PASS / WARN / FAIL
- 30 分钟 soak 测试结论：PASS / WARN / FAIL
- 首个瓶颈：TODO
- 推荐操作：TODO
```
