# 接口契约

`openapi.json` 由 B 的后端自动生成，是前后端、知识库、AI 的统一接口来源。

生成方式：

```powershell
cd D:\deepseek\sanshi-luopan\backend
.\.venv\Scripts\python.exe scripts\export_openapi.py
```

变更流程：

1. 改后端代码，重新生成 `openapi.json`。
2. PR 里附上接口 diff，打 `contract-change` 标签。
3. 通知 A/C/D 评审；E 确认验收影响。
4. 破坏性变更必须升版本号，并提前 1 天通知。

约定：

- `/api/v1` 下只做加法。
- 所有响应带 `request_id`、`as_of`、`source`、`warnings`。
- 不允许在未通知的情况下删字段/改字段名/改语义。
