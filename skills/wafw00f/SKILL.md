---
name: wafw00f
description: 使用 wafw00f 识别目标前置 WAF 厂商与类型，为请求策略提供依据；识别结果只是概率判断。
license: AGPL-3.0-only
---

# WAF 识别

适用版本：以 `pip:wafw00f` 安装的 2.x 为准。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认目标 URL 与是否允许发送探测 payload（会带少量攻击特征字符串）。批量时控制并发，避免触发封禁影响后续测试。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-a` | 测试所有 WAF 指纹（更慢更全） |
| `-i targets.txt` | 批量输入 |
| `-f json -o out.json` | JSON 输出 |
| `--proxy` | 走代理，便于对比不同出口 |
| `-v` | 显示判定过程 |

```bash
wafw00f https://app.example.com -a -f json -o /work/run-001/waf.json
```

## 解释结果

JSON 含 `detected`、`firewall`、`manufacturer`。`detected=false` 不能证明无 WAF（可能为云 WAF 静默模式）；对比正常请求与攻击特征请求的状态码差异更有说服力。

## 故障与停止

- 判定为 None：用一次带明显 payload 的请求对比响应头/状态码，记录证据
- 请求被直接拦截：说明存在拦截，停止加大 payload 强度
- 代理配置错误：先验证代理连通，再重跑
