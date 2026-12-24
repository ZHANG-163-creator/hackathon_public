# 项目状态

> 最后更新：2026-12-24 ｜ 维护人：B（Lin）
>
> 每天收工前更新；接口/范围/降级变化必须写在这里。

## 当前阶段

- 阶段：W1 启动
- 下一个检查点：**12/25（周五）数据源验证 v0**
- 当前风险：PR 待评审；30 股名单待定；数据源待验证

## 仓库

- 公共仓库：https://github.com/ZHANG-163-creator/hackathon_public
- 远端 main 目前只有一行占位 README
- B 已推送分支 `feat/b-backend-skeleton` 并创建 PR #1：
  https://github.com/ZHANG-163-creator/hackathon_public/pull/1
- 已验证 Lin 有仓库写权限（push 成功）

## 角色状态

| 角色 | 负责人 | 当前任务 | 状态 | 阻塞 |
|---|---|---|---|---|
| A 前端 | 待填 | 信息架构/线框/设计系统 | 未开始 | 等待确认 30 股字段 |
| B 后端/数据 | Lin | Mock 骨架已完成；下一步验证数据源 | 进行中 | 仓库地址、数据源账号 |
| C 知识库 | 待填 | 单文档解析/检索 | 未开始 | 需要样例文档 |
| D AI 分析 | 待填 | 风险 JSON 草案 | 未开始 | 等 B 的数据字段 |
| E 验收 | 待填 | 验收标准/测试用例 | 未开始 | 等全员确认 |

## B 已完成

- 项目骨架 `sanshi-luopan/`
- 后端 `/health`、`/version`、`/market/overview`、`/securities`、`/stocks/{id}`
- 9 只三市 Mock 样本股 + 三市指数
- 统一响应信封、错误结构、`request_id`
- 5 个 pytest 测试通过
- `contracts/openapi.json` 已生成
- 17 天冲刺计划、API 契约 v0、AI 协作上下文

## 下一步（按优先级）

1. 拿到团队 GitHub 仓库地址，完成第一次提交和 push。
2. 确认 30 股名单（A/H/US 各 10 只）和三市指数。
3. 每个市场验证至少 1 个数据源；输出主源/备源/许可矩阵。
4. 12/25 前把 `docs/api-contract-v0.md` 的待评审问题问掉。
5. 12/28 前契约 v0 冻结，A 可以正式接 Mock API。

## 阻塞 / 需要决策

- [x] Lin 的仓库写权限（push 成功）
- [x] GitHub 仓库地址：https://github.com/ZHANG-163-creator/hackathon_public
- [x] PR #1 已创建，待评审/合并
- [ ] 30 股最终名单
- [ ] 数据源账号/预算/许可
- [ ] “外部新资料 ≤60 秒”的定义
- [ ] 模拟盘是否只做市价单；各市场交易规则按哪套
- [ ] 周末投入时间（目前：约 3 小时/周末，按人确认）
