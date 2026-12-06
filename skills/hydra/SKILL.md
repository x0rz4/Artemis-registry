---
name: hydra
description: 使用 hydra 对已授权的在线服务做受控口令验证（ssh/rdp/ftp/http 表单等），控制并发与锁定风险；不用于对第三方账号批量撞库。
license: AGPL-3.0-only
---

# 在线口令验证与锁定风险控制

适用版本：以 `apt:hydra` 包为准（9.5）；模块名与参数随版本变化，先 `hydra -h` 与 `hydra -U http-post-form` 复核。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认服务类型、账号集合、口令字典与锁定策略。先单账号单口令验证模块配置正确，再小批量跑；`-t`（每目标并发）与 `-W`（等待）直接决定锁定风险。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-l user / -L users.txt` | 单账号 / 账号文件 |
| `-p pass / -P pass.txt` | 单口令 / 口令字典 |
| `-t 4 -W 3` | 每目标并发 / 每次尝试间隔（秒） |
| `-f / -F` | 找到第一个即停 / 找到即停且退出 |
| `-s port` | 非默认端口 |
| `-o out.txt -b text` | 输出文件与格式（text/json/jsonv1） |
| `http-post-form '"/login:u=^USER^&p=^PASS^:F=invalid"'` | 表单模块：失败特征串必须实测 |

```bash
hydra -l ops -P /work/wordlists/top100.txt -t 2 -W 5 -f -o /work/run-001/hydra.txt ssh://192.0.2.10:22
```

## 解释结果

成功行格式为 `[22][ssh] host: ... login: ... password: ...`；失败与错误分开统计。`0 valid passwords found` 需结合模块配置判断，而不是直接判定“无弱口令”。

## 故障与停止

- 全部报 `error`：多为模块参数错误（表单失败特征、端口、协议），先用单账号验证
- 账号被锁定/服务拒绝：立即停止，降低 `-t` 并记录触发条件
- `target` 无响应：核对端口与协议，区分网络问题与模块问题
