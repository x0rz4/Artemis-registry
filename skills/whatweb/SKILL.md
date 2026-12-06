---
name: whatweb
description: 使用 whatweb 识别 Web 指纹（框架、CMS、中间件、JS 库），为后续测试选择方向；指纹命中不等于存在漏洞。
license: AGPL-3.0-only
---

# Web 指纹识别

适用版本：以 `apt:whatweb` 包为准（0.5.x）。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认目标列表与是否聚合（`--aggression`）。等级 3/4 会主动尝试更多路径与请求，先确认允许；批量时限制并发。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `--aggression 1-4` | 被动 / 主动 / 更激进探测 |
| `-a 3 --no-errors` | 常用主动级别并隐藏错误 |
| `--log-json out.json` | JSON 输出 |
| `--user-agent --cookie` | 自定义请求头，适配需要登录的页面 |
| `--max-threads` | 并发上限 |

```bash
whatweb --aggression 3 --log-json /work/run-001/whatweb.json --max-threads 5 https://app.example.com
```

## 解释结果

JSON 是数组，每项含 `target`、`plugins`（键为插件名，值为版本/证据）。只把有版本号的插件当技术栈线索；同一页面可能命中多个误报插件，需交叉验证。

## 故障与停止

- 全部 `[ERROR]`：核对 URL/scheme 与网络可达性
- 命中过少：提高 aggression 或补 UA，注意这会更主动
- 被限流：降低 `--max-threads`，重复错误即停
