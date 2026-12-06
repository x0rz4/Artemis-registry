---
name: dalfox
description: 使用 dalfox 对已确认的反射点做 XSS 验证与 payload 生成，支持 DOM 与盲打；命中需在浏览器中复核执行。
license: AGPL-3.0-only
---

# XSS 验证与 payload 生成

适用版本：以 `github:hahwul/dalfox` 构建为准（2.x）；参数随版本变化，先看 `dalfox --help`。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。先确认反射点（参数回显到 HTML/JS/属性）。盲打需要 `--blind` 加自己的回连域名（可用 interactsh）。带 Cookie 测试时要限定为授权账号。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `url URL` | 单目标；参数用 `FUZZ` 或 `-p` 指定 |
| `-p param` | 只测指定参数，减少噪声 |
| `--blind OAST_DOMAIN` | 盲打回连 |
| `--deep-domxss` | DOM 型深度检测（需浏览器/无头环境） |
| `--cookie / -H` | 带上会话头 |
| `--worker / --delay` | 并发与延时 |
| `-o out.json --format json` | 结构化输出 |

```bash
dalfox url 'https://app.example.com/search?q=FUZZ' -p q --worker 5 --delay 200 -o /work/run-001/xss.json --format json
```

## 解释结果

JSON 里关注 `type`（反射/DOM/盲打）、`payload`、`evidence`、`inject_type`。反射存在不等于可执行：需在浏览器里确认脚本实际运行（可用 playwright-cli 复核）。

## 故障与停止

- 大量误报：页面做了 HTML 实体编码时降低判定，改用手工验证
- WAF 拦截 payload：换编码变体，保留被拦证据，不无限变体
- DOM 检测不可用：说明缺少浏览器环境，改用 playwright-cli 手工验证
