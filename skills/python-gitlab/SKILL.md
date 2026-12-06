---
name: python-gitlab
description: 使用 python-gitlab 通过 API 枚举 GitLab 项目、用户、流水线与变量，评估暴露面；令牌权限决定可见范围。
license: AGPL-3.0-only
---

# GitLab API 枚举

适用版本：以 `pip:python-gitlab` 安装的 4.x 为准。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。准备 GitLab 地址与访问令牌（`private_token`），先 `gl.auth()` 确认身份。枚举项目与 CI 变量属敏感操作，需限定在授权命名空间内。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `gitlab.Gitlab(url, private_token=...)` | 建立连接 |
| `gl.auth()` | 验证令牌 |
| `gl.projects.list(all=True, search=...)` | 项目枚举 |
| `project.variables.list()` | CI 变量（敏感） |
| `project.pipelines.list()` | 流水线记录 |
| `gl.users.list()` | 用户枚举（需管理员） |

```bash
python3 -c "import gitlab; gl=gitlab.Gitlab('https://gitlab.example.com', private_token='TOKEN'); gl.auth(); print([p.path_with_namespace for p in gl.projects.list(all=True)][:20])"
```

## 解释结果

`gl.auth()` 成功返回当前用户与权限级别；项目对象含 `visibility`（public/internal/private）、`permissions`。CI 变量只记录键名与是否 masked/protected，不导出值。

## 故障与停止

- `401 Unauthorized`：令牌无效或过期，核对 scope
- 只能看到少量项目：令牌权限有限，说明可见范围即结论
- 分页遗漏：用 `all=True` 或显式 `per_page`/`page` 遍历
