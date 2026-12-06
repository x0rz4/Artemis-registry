---
name: semgrep
description: 使用 Semgrep 以规则做源码静态分析（SAST），按语言与规则集定位危险模式并输出可定位的行号证据。
license: AGPL-3.0-only
---

# 源码静态规则扫描

适用版本：以 `pip:semgrep` 安装的 1.x 为准；`semgrep --version` 复核，规则集版本影响结果。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认代码目录与语言。`--config auto` 需要联网上传少量元数据；离线场景用本地规则（`--config ./rules`）。先跑单一规则集看噪声，再叠加。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `--config auto / p/owasp-top-ten` | 规则集（auto 需联网） |
| `--config ./rules` | 本地自定义规则 |
| `--lang / --include` | 限定语言与路径 |
| `--severity ERROR` | 按严重级别过滤 |
| `--json -o out.json` | 结构化输出 |
| `--sarif -o out.sarif` | SARIF（对接 CI） |

```bash
semgrep --config p/owasp-top-ten --severity ERROR --json -o /work/run-001/semgrep.json /work/src
```

## 解释结果

JSON 的 `results[]` 含 `check_id`、`path`、`start.line`、`extra.message`、`extra.severity`。每条都要回到源码确认数据流是否可达，规则命中不等于可利用漏洞。

## 故障与停止

- `config auto` 被网络限制：改本地规则或指定具体 `p/...` 规则集
- 解析错误：确认语言识别与文件编码，用 `--include` 收窄
- 误报过多：换更精确规则或用 `--severity` 过滤，记录取舍
