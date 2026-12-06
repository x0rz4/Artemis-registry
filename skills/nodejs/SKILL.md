---
name: nodejs
description: 使用 Node.js 运行时执行 JS 工具与 npx 拉取的 MCP/CLI 包，支撑浏览器自动化与前端分析脚本。
license: AGPL-3.0-only
---

# Node 运行时与 npx 包执行

适用版本：以 `apt:nodejs` 包为准（18/20 LTS）；`node -v`、`npm -v` 复核。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认版本满足目标包要求（很多 MCP 服务器要求 ≥18/20）。全局安装会污染环境，优先 `npx` 或本地 `npm i` 到任务目录；离线环境需预置缓存。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `node script.js` | 运行脚本 |
| `npx <pkg>@<version>` | 临时执行指定版本（钉版本） |
| `npm i --no-save <pkg>` | 安装到当前目录不写 package.json |
| `--max-old-space-size=4096` | 提高堆上限（大项目解析） |
| `NODE_OPTIONS=--inspect` | 开启调试端口 |

```bash
node -v; npx --yes playwright@1.47.2 --version
```

## 解释结果

包版本以 `npm ls <pkg>` 或 `npx <pkg> --version` 确认；脚本异常看 stderr 与退出码。汇报记录 node 版本与被调包版本，便于复现。

## 故障与停止

- `EBADENGINE`：Node 版本不满足要求，升级或换低版本包
- npx 下载失败：确认网络/镜像源，或预置本地缓存
- 内存溢出：加 `--max-old-space-size` 或减少并行
