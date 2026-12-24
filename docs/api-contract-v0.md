# 三市罗盘 API 契约 v0

- 状态：草案（2026-12-24，B 维护）
- 目标：W1 评审后冻结为 v1；之后只做加法，破坏性变更走 `contract-change`
- Base URL：`http://127.0.0.1:8000/api/v1`
- 说明：当前为 Mock 数据，所有行情仅用于开发联调

## 1. 统一响应

成功：

```json
{
  "ok": true,
  "request_id": "req_abc123",
  "as_of": "2026-12-24T08:00:00Z",
  "source": "mock",
  "data": {},
  "warnings": []
}
```

失败：

```json
{
  "ok": false,
  "request_id": "req_abc123",
  "error": {
    "code": "STOCK_NOT_FOUND",
    "message": "未找到样本股：CN:000000",
    "retryable": false
  }
}
```

约定：

- `request_id`：每个请求都有，响应头和响应体都带；E 报 bug 必须附它。
- `as_of`：数据内容对应的时间（UTC），不是服务器当前时间。
- `source`：数据来源标识；Mock 阶段为 `mock`。
- `warnings`：告警代码数组；Mock 阶段为 `["MOCK_DATA"]`。
- 时间统一用 ISO 8601 UTC，例如 `2026-12-24T08:00:00Z`。

## 2. 错误码（先占位，评审时补）

| 错误码 | 含义 | 可重试 |
|---|---|---|
| `STOCK_NOT_FOUND` | 样本股不存在 | 否 |
| `DATA_STALE` | 数据过期 | 是 |
| `SOURCE_UNAVAILABLE` | 数据源不可用 | 是 |
| `EVIDENCE_INSUFFICIENT` | 证据不足 | 否 |
| `JOB_NOT_FOUND` | 任务不存在 | 否 |
| `INVALID_ORDER` | 下单参数非法 | 否 |
| `MARKET_CLOSED` | 非交易日/休市 | 否 |

## 3. 端点

| 方法 | 路径 | 用途 | 状态 |
|---|---|---|---|
| GET | `/health` | 服务与依赖状态 | W1 已实现 |
| GET | `/version` | 版本、契约、快照、模型版本 | W1 已实现 |
| GET | `/market/overview` | 三市指数 + 样本股 | W1 已实现 |
| GET | `/securities?q=` | 证券搜索 | W1 已实现 |
| GET | `/stocks/{security_id}` | 个股详情 | W1 已实现（Mock） |
| GET | `/stocks/{security_id}/financials` | 季度财报 | W2 |
| GET | `/stocks/{security_id}/news` | 新闻/公告 | W2 |
| GET | `/stocks/{security_id}/holders` | 股东/机构/游资 | W2 |
| POST | `/analysis` | 发起风险分析 | W2–W3 |
| GET | `/analysis/{run_id}` | 查询分析结果 | W3 |
| POST | `/kb/documents` | 上传资料（异步任务） | W2 |
| GET | `/kb/jobs/{job_id}` | 查询解析/索引任务 | W2 |
| DELETE | `/kb/documents/{doc_id}` | 删除文档并同步索引 | W2 |
| GET | `/paper/account` | 模拟账户 | W3 |
| POST | `/paper/orders` | 模拟下单 | W3 |
| GET | `/paper/orders` | 订单列表 | W3 |
| GET | `/paper/nav` | 净值曲线 | W3 |
| GET | `/events` | SSE 事件流 | W2（W2 前可轮询） |

## 4. SSE 事件（W2，先占位）

```text
id: 123
event: quote.updated
data: {"type":"quote.updated","security_id":"US:AAPL","as_of":"...","source":"..."}
```

事件名：

- `market.updated`
- `quote.updated`
- `kb.job.updated`
- `kb.doc.added`
- `paper.order.updated`
- `heartbeat`
- `resync`

约定：支持 `Last-Event-ID`；心跳间隔 15 秒；事件过期时发 `resync`，客户端重新拉全量，不做无限重放。

## 5. 数据模型约定

- `security_id`：`市场:代码`，例如 `CN:600519`、`HK:00700`、`US:AAPL`。
- 每条数据带 `source`、`as_of`；抓取时间另存 `retrieved_at`。
- 财报区分：`period_end`（报告期）、`published_at`（公告时间）、`available_at`（回测可用时间）。
- 新闻/公告带 `published_at`、`url`、`source`、`content_hash`。
- K 线带 `ts`、OHLCV、`adj_factor`、`available_at`。
- 模拟盘账务金额使用精确 decimal（API 返回字符串），避免 float 误差。
- 分析结果带：`model_version`、`snapshot_id`、`evidence[]`、`confidence`、`disclaimer`。

## 6. 待评审问题

1. 30 股最终名单谁定？12/25 前给初稿。
2. 数据源账号/预算/许可边界是什么？
3. “外部新资料 ≤60 秒”具体指哪些源？是否包含解析？
4. 全市场搜索覆盖三市全部代码，还是只搜名称/代码？谁维护证券主表？
5. 模拟盘是否只做市价单？各市场 T+1/T+0 按哪套规则？费用/汇率参数谁签字？
6. SSE 事件名、错误码是否接受？12/28 前冻结。
7. 分析请求/响应以 D 的 JSON 为准，还是 B 先出壳？B 建议：B 出壳，D 填字段。
