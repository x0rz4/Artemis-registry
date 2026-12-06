---
name: searchsploit
description: 使用 searchsploit 在本地 ExploitDB 副本中检索组件/CVE 对应 PoC，并定位可用利用代码；命中只代表存在公开 PoC，需核对版本与前置条件。
license: AGPL-3.0-only
---

# ExploitDB 本地检索

适用版本：以 `script` 方式部署的 ExploitDB 快照为准；`searchsploit -u` 可更新但需网络，默认离线。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。先确定组件名与版本（来自 httpx/whatweb/nmap）。检索词过宽会返回大量无关结果；`--cve` 与 `-t`（标题匹配）能显著收敛。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `searchsploit apache 2.4.49` | 关键字检索 |
| `--cve CVE-2021-41773` | 按 CVE 检索 |
| `-t / --exclude` | 只匹配标题 / 排除关键字 |
| `-w` | 输出 ExploitDB 链接 |
| `-m EDB-ID` | 复制 PoC 到当前目录（只复制，不执行） |
| `-x EDB-ID` | 查看 PoC 内容 |
| `-j` | JSON 输出，便于脚本处理 |

```bash
searchsploit --cve CVE-2021-41773 -w; searchsploit -m 50383
```

## 解释结果

结果表含 `Title`、`Path`、`EDB-ID`。复制出的 PoC 要逐行阅读依赖与副作用（写文件、反弹地址），修改前先备份原文件。

## 故障与停止

- 无结果：换关键字（产品名 vs CVE），确认本地库版本
- PoC 是 .txt 描述而非代码：说明只有分析文章，改用其他来源或自写验证
- PoC 依赖缺失：记录依赖，不在目标上安装未知包
