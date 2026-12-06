---
name: gitleaks
description: 使用 gitleaks 扫描仓库历史与工作区中的硬编码密钥/令牌，输出可轮换的凭据清单；发现后先确认是否仍有效。
license: AGPL-3.0-only
---

# 硬编码密钥扫描

适用版本：以 `github:gitleaks/gitleaks` 构建为准（8.x）。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认扫描对象（git 历史 / 目录）与是否需要 `--no-git`。历史扫描会遍历全部提交，大仓库耗时较长；自定义规则放 `.gitleaks.toml`。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `detect --source . --report-format json --report-path out.json` | 扫描并输出 JSON |
| `git <repo>` | 扫完整历史 |
| `--no-git` | 只扫工作区文件 |
| `--redact` | 报告中隐去密钥明文 |
| `--baseline-path` | 用基线忽略已知项 |
| `--verbose` | 输出更多上下文 |

```bash
gitleaks detect --source /work/repo --report-format json --report-path /work/run-001/leaks.json --redact
```

## 解释结果

JSON 数组每项含 `RuleID`、`File`、`StartLine`、`Commit`、`Author`、`Secret`（`--redact` 时被遮蔽）。按 `RuleID` 分组统计，优先处理云厂商与 CI 令牌。

## 故障与停止

- `no leaks found` 但疑似存在：确认是否扫了历史（`git` 模式）与自定义规则覆盖
- 扫描超时：限定 `--log-opts` 时间范围或分仓库扫
- 误报：用 `--baseline-path` 或 allowlist 排除，保留判断依据
