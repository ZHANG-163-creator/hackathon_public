# 三市罗盘 MVP

AI 投资助手「三市罗盘」的 17 天冲刺仓库。产品定位是 **风险概率分析 + 可承受投入测算 + 模拟验证**，不是荐股，不输出买卖指令，不承诺收益。

当前状态：**第一周 Mock 骨架**。所有行情都是模拟数据，只用于开发联调。

## 现在能跑什么

- `GET /api/v1/health`：服务健康状态
- `GET /api/v1/version`：版本、契约、快照、模型版本
- `GET /api/v1/market/overview`：三市指数 + 9 只 Mock 样本股
- `GET /api/v1/securities?q=`：样本股搜索
- `GET /api/v1/stocks/{security_id}`：个股详情骨架

## 快速开始（Windows PowerShell）

```powershell
cd D:\deepseek\sanshi-luopan\backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
```

也可以直接跑启动脚本（如果 PowerShell 拦截脚本，用第二行）：

```powershell
cd D:\deepseek\sanshi-luopan\backend
.\start.ps1
# powershell -ExecutionPolicy Bypass -File .\start.ps1
```

浏览器打开：

- 接口文档：http://127.0.0.1:8000/docs
- 健康检查：http://127.0.0.1:8000/api/v1/health
- 三市首页数据：http://127.0.0.1:8000/api/v1/market/overview

跑测试：

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

导出 OpenAPI 契约：

```powershell
.\.venv\Scripts\python.exe scripts\export_openapi.py
```

## 仓库结构

```text
sanshi-luopan/
  backend/      B：后端平台与数据接入（当前已搭骨架）
  frontend/     A：UI 设计与前端
  kb/           C：知识库与检索
  ai/           D：AI 分析与调教
  eval/         E：验收与迭代
  contracts/    共享接口契约（以 openapi.json 为准）
  docs/         计划、契约、运行手册
```

## 团队角色

| 角色 | 负责人 | 职责 |
|---|---|---|
| A | 待填 | UI 设计与前端 |
| B | Lin（LinMingXi007） | 后端平台与数据接入 |
| C | 待填 | 知识库与检索 |
| D | 待填 | AI 分析与调教 |
| E | 待填 | 验收与迭代 |

## 三条硬约定

1. **数据必须带来源**：每个响应带 `request_id`、`as_of`、`source`、`warnings`。
2. **接口以契约为准**：字段变更必须改 `contracts/openapi.json`，并在 PR 里打 `contract-change` 标签。
3. **不提交秘密和大数据**：`.env`、完整行情快照、数据库、PDF 原件不进 Git。

## 文档

- [17 天冲刺计划](docs/17-day-plan.md)
- [API 契约 v0](docs/api-contract-v0.md)
- [契约目录说明](contracts/README.md)

## 免责声明

本项目是研究与模拟工具。页面和接口中的全部内容不构成投资建议；AI 输出不得包含推荐买入、保证收益、必涨等表述。模拟盘不接真实交易。
