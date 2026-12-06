---
name: arjun
description: 使用 arjun 枚举 URL 的隐藏查询参数与 JSON body 参数，输出候选参数清单供后续逐项验证；不直接判定漏洞。
license: AGPL-3.0-only
---

# 隐藏参数枚举

适用版本：以 `pip:arjun` 安装的 2.x 为准。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认目标端点与方法（GET/POST/JSON）。默认字典较大，先小字典跑一轮看响应差异；参数发现依赖响应长度/状态变化，稳定页面效果更好。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-u URL` | 单个目标 |
| `-i urls.txt` | 批量输入 |
| `-m GET/POST/JSON` | 请求方法 |
| `-w wordlist` | 自定义参数字典 |
| `-t / --stable` | 并发 / 只保留稳定判定结果 |
| `-oJ out.json` | JSON 输出 |

```bash
arjun -u https://app.example.com/api/search -m GET -t 5 --stable -oJ /work/run-001/arjun.json
```

## 解释结果

JSON 含 `url`、`method`、`params`（发现的参数名）与 `injection_point`。发现的参数要逐个手工对比响应，确认是否真正影响业务逻辑。

## 故障与停止

- 参数全部命中：页面响应不稳定或存在通配，用 `--stable` 或换判定基线
- 请求被拦：降低并发、加 UA/Referer，记录拦截
- 输出为空：换字典或确认端点是否需要认证
