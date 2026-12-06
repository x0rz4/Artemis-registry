---
name: john
description: 使用 John the Ripper 做离线口令恢复与格式转换（含 ssh2john/zip2john 等提取脚本），按格式选模式并读取 pot 结果。
license: AGPL-3.0-only
---

# 离线口令恢复与格式转换

适用版本：以 `apt:john` 包为准（jumbo 1.9.x）；`john --list=formats` 核对支持的格式。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。先把目标文件转成 john 可读格式（`*2john` 脚本），再确认格式名。john 默认自动探测格式，显式 `--format=` 更可靠；pot 文件默认 `~/.john/john.pot`。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `--format=raw-md5 / nt / ssh` | 显式指定格式 |
| `--wordlist=FILE --rules` | 字典 + 规则 |
| `--incremental / --mask` | 增量 / 掩码攻击 |
| `--show` | 显示已破解结果 |
| `--pot=FILE` | 自定义 pot 路径，便于隔离多任务 |
| `*2john（ssh2john/zip2john/keepass2john）` | 从文件提取哈希 |

```bash
ssh2john /work/keys/id_rsa > /work/run-001/id_rsa.hash && john --format=ssh --wordlist=/work/wordlists/top1000.txt --pot=/work/run-001/john.pot /work/run-001/id_rsa.hash && john --show --format=ssh --pot=/work/run-001/john.pot /work/run-001/id_rsa.hash
```

## 解释结果

`--show` 输出 `file:password`，`N password hashes cracked, M left`。空结果要区分“字典耗尽”与“格式识别错误”（后者通常报 `No password hashes loaded`）。

## 故障与停止

- `No password hashes loaded`：格式或提取步骤错误，检查 `*2john` 输出前几行
- 速度极低：确认是否走了 `--format` 的慢速实现，或改用 hashcat 对应模式
- pot 复用导致误判：用独立 `--pot` 文件重跑验证
