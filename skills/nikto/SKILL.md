---
name: nikto
description: 使用 nikto 做 Web 服务器配置与常见文件/危险脚本检查，输出可复现的发现清单；结果是线索而非漏洞证明。
license: AGPL-3.0-only
---

# Web 服务器配置与常见文件检查

适用版本：以 `apt:nikto` 包或 `script` 安装的 2.5.x 为准；插件与数据库随版本更新。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认目标 URL 与端口、是否 HTTPS、是否允许主动探测。nikto 请求量较大，需限制并发（`-Tuning`、`-maxtime`）并避开登录/写操作路径。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-h URL -p port -ssl` | 目标、端口、强制 TLS |
| `-Tuning 123b` | 按类别筛选检查项，减少噪声 |
| `-maxtime 10m` | 整体时间上限 |
| `-o out.json -Format json` | 结构化输出 |
| `-evasion 1-8` | 编码绕过（仅在明确需要时） |
| `-Display V` | 显示详细请求，便于复核 |

```bash
nikto -h https://app.example.com -ssl -Tuning 123b -maxtime 10m -o /work/run-001/nikto.json -Format json
```

## 解释结果

JSON 里 `vulnerabilities` 数组每项含 `id`、`msg`、`url`、`method`。`OSVDB`/`id` 只是签名编号；对每条用 `curl` 复核状态码与响应差异，再判定是否成立。

## 故障与停止

- 请求被 WAF 拦截：降低速率或改用 `-Tuning` 收敛，记录拦截证据
- 大量 404 噪声：按 `-Tuning` 排除文件枚举类，聚焦配置类
- 超时中断：保留已写文件，报告覆盖到的时间点
