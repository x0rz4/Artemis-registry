---
name: seclists
description: 使用 SecLists 字典集为目录、参数、用户名与口令测试准备语料，按场景选择子集并控制规模；字典不是扫描器，规模必须与预算匹配。
license: AGPL-3.0-only
---

# 字典语料选择与规模控制

适用版本：以 `script` 方式部署的 SecLists 快照为准，默认路径 `/opt/SecLists`；升级会改变文件清单。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。先列出可用子目录（`Discovery/Web-Content`、`Usernames`、`Passwords`、`Fuzzing`），再按目标技术栈选小字典试跑。大字典（如 `raft-large-*`）需评估时间成本。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `Discovery/Web-Content/common.txt` | 通用路径，体积小，适合首轮 |
| `Discovery/Web-Content/raft-medium-directories.txt` | 中等规模目录字典 |
| `Discovery/Web-Content/api/api-endpoints.txt` | API 端点候选 |
| `Discovery/DNS/subdomains-top1million-5000.txt` | 子域首轮字典 |
| `Fuzzing/fuzz-Bo0oM.txt` | 参数/值 fuzz 语料 |

```bash
ls /opt/SecLists/Discovery/Web-Content | head; ffuf -u https://app.example.com/FUZZ -w /opt/SecLists/Discovery/Web-Content/common.txt -mc 200,301,302,403 -rate 20 -t 5 -of json -o /work/run-001/ffuf.json
```

## 解释结果

字典只提供候选词。命中率取决于目标技术栈与命名习惯；首轮小字典无结果时应换语料而不是无限加大字典。记录使用的字典路径与行数，便于复现。

## 故障与停止

- 路径不存在：确认部署路径（`/opt/SecLists` 或自定），报告实际位置
- 字典过大导致超时：改用 medium/small 版本，或按前缀切分
- 命中全是通配：问题在目标响应而非字典，先处理软 404
