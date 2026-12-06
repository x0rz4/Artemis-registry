---
name: linpeas
description: 使用 LinPEAS 在已获得 shell 的 Linux 主机上做提权枚举（SUID、sudo、cron、能力、可写路径、敏感文件），输出按风险等级整理。
license: AGPL-3.0-only
---

# Linux 提权枚举

适用版本：以 `github:peass-ng/PEASS-ng` 的 linpeas.sh 快照为准；更新会改变检查项与颜色标记。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认落地方式（上传或 `curl | sh`，后者需目标出网）与输出位置（`/tmp` 可写）。加 `-a` 会做更深的检查但更慢；先跑默认再按需加深。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-a` | 全量深度检查 |
| `-P <password>` | sudo 密码（用于 `sudo -l` 相关检查） |
| `-o system,software` | 只跑指定类别 |
| `-q` | 安静模式（不打印 banner） |
| `| tee out.txt` | 保存输出，便于离线分析 |

```bash
sh /tmp/linpeas.sh -a -q 2>/dev/null | tee /tmp/peas.txt
```

## 解释结果

按颜色/标记定位：`SUID` 列表、`sudo -l` 结果、`Capabilities`、`cron` 可写脚本、`/etc/passwd` 可写、`*_history`/配置文件中的凭据。每条要人工确认可利用性（版本、路径权限）。

## 故障与停止

- 脚本无法执行：检查 `/tmp` 挂载是否 `noexec`，换可执行目录
- 输出被截断：用 `tee` 落盘后分段读取，不重复跑
- 大量误报：按类别筛，只保留有明确权限证据的条目
