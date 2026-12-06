---
name: notify
description: 使用 notify 把扫描结果按模板推送到已配置的通道（webhook/邮件等），用于流程通知；配置中的凭据只留在本地。
license: AGPL-3.0-only
---

# 结果通知通道

适用版本：以 `github:projectdiscovery/notify` 构建为准。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。先在 `~/.config/notify/provider-config.yaml` 配置通道与凭据（不要提交到仓库）。确认通知内容不含敏感数据；大批量结果应先汇总再发，避免刷屏。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-bulk` | 把全部输入合并成一条通知 |
| `-data file / stdin` | 输入文件或标准输入 |
| `-provider` | 指定通道名（与配置文件一致） |
| `-id / -proxy` | 指定配置中的 id / 走代理 |
| `-rate-limit` | 发送速率上限 |

```bash
notify -bulk -data /work/run-001/new-hosts.txt -provider webhook -rate-limit 5
```

## 解释结果

成功时无输出或打印 provider 响应；失败会给出 HTTP 状态。汇报只说“已通知/通知失败”，不粘贴 webhook 地址与令牌。

## 故障与停止

- `no provider found`：核对配置文件路径与 provider 名
- 401/403：凭据失效，更新本地配置，不写入仓库
- 发送过于频繁：用 `-bulk` 或降低 `-rate-limit`
