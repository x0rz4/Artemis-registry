# Artemis Registry — 唯一功能发布仓

Artemis 官方**唯一**的工具 / Skill / MCP 更新源。负责**自己编写**的内容打包发布，**同时**跟踪并并入
**社区索引**（第三方 / 社区贡献来源）。客户端读取公开稳定索引 `channels/stable.json`，自动检查、
手动选择更新，不需要 GitHub Token。

> 共识知识库（渗透方法论 / 工具用法 / 处置经验）由**独立仓** [Artemis-knowledge](https://github.com/x0rz4/Artemis-knowledge)
> 发布，不并入本仓清单。本仓只发布**工程制品**：工具二进制包、Skill 包、MCP 服务器配置。

## 职责边界（三仓分工）

| 仓库 | 角色 | 谁维护内容 | 客户端入口 |
| --- | --- | --- | --- |
| **Artemis-registry**（本仓） | **唯一发布仓**：工具 + Skill + MCP（自编 + 社区索引） | 自己写 + 定期并入社区索引与 `Artemis-tools-skill` 收件箱 | `channels/stable.json` 的 `tools` / `skills` / `mcp` |
| **Artemis-tools-skill** | **收件箱 / 投稿汇总**：接收 Artemis 等 Agent 总结产出的工具用法与 Skill 素材 | Agent / 社区提交（PR） | 不直接被客户端读取；由本仓拉取并入后分发 |
| **Artemis-knowledge** | **社区共识知识库**（方法论 / 技巧 / 处置经验） | 人工审核的纯知识内容 | 自身 `channels/stable.json` 的 `consensus` |

要点：**本仓自己打包发布，不依赖 Artemis-tools-skill 打包后分发**。tools-skill 只是上游素材汇聚，
本仓跟踪处理并把定稿并入发布。

## 清单真源（packaging/）

| 文件 | 发布成 | 内容 |
| --- | --- | --- |
| `catalog-lock.json` | — | **唯一工具清单**：工具 + 版本/上游/许可证 + 安装配方（apt/pip/github/script） |
| `skills-lock.json` | `skills.json` | Skill 包（`skills/<name>/SKILL.md` + references + LICENSE） |
| `skills.json` | — | Skill 云更新索引（`skills-lock.json` 的发布副本，纯清单，不含 zip） |
| `mcp-lock.json` | `mcp.json` | MCP 服务器**配置**（stdio/http/sse；不含可执行体） |
| `sources.json` | `sources.json` | **社区索引**：本仓跟踪并入的第三方 / 社区来源清单（见下） |

### Skill 覆盖约束

**`catalog-lock.json` 里每个工具都必须在 `skills-lock.json` 有同名 Skill**，反之 `skills/` 目录与锁文件必须
一一对应。`scripts/test_registry.py` 会校验这条不变量（覆盖、目录/锁一致、frontmatter 的 `name`/`description`、
`LICENSE` 的 SHA-256 与锁一致、`references/` 链接可解析），所以新增工具时同时补 Skill，否则 CI 直接失败。

工具型 Skill 沿用统一骨架，写新的一篇时照此对齐：

1. frontmatter：`name`（与目录名一致）、一句话 `description`（说清用途与边界）、`license`；
2. 正文固定四段：**调用准备**（前置依赖与参数边界，链到 `references/artemis.md`）→ **参数与示例**（表格给取舍理由 + 一段可替换的 CLI 示例）→ **解释结果**（字段级解读、证据与结论的差别）→ **故障与停止**（常见错误、补试一次的上限、何时停）；
3. `references/sources.md` 记固定版本依据（上游仓库 + 官方文档 + 核查日期）；
4. `LICENSE` 从仓库根复制，登记 `license_sha256`。

方法论型 Skill（如 `vuln-hunting`、`redteam-ops`）不套这个骨架，按自身主题组织，但同样要求 frontmatter 与许可一致。

### stable.json 的 Skill 索引

`channels/stable.json` 必须带 `skills` 引用，指向 `packaging/skills.json`——客户端缺这项会报
「官方清单地址无效」。`skills.json` 是 `skills-lock.json` 的纯清单副本（`version`/`skills` 结构），
由 `scripts/gen_skill_index.py` 同步生成；新增/升级 Skill 后必须重跑，否则云更新拿不到新条目
（`test_skill_index_matches_lock` 会拦下）。不打 zip、不构建 dist，Skill 源码随仓在 `skills/<name>/`。

### MCP 不重复系统内置预设

`mcp-lock.json` **只发布 Artemis 客户端未内置的 MCP**。客户端自带 13 条常用预设
（`web/src/components/mcp-presets.tsx`：playwright / chrome-devtools / burp / fetch / sequential-thinking /
memory / filesystem / context7 / fofa / hexstrike / quake / censys / zoomeye），索引若再发同名条目，
`mcp_servers` 会多出一行同名服务器，用户看到两个「Playwright」。因此：

- 索引条目 `name` 不得与上面 13 个预设重名（`test_mcp_does_not_duplicate_builtin_presets` 强制）；
- 新增预设走客户端 `mcp-presets.tsx`，新增**补充**服务器走本仓 `mcp-lock.json`，两边不交叉；
- 客户端同步按 `name` 幂等并集，已有条目只更新定义、保留用户已填 `env` 与启用状态。

**清单即发布物**：`packaging/*.json` 直接提交在仓库里，客户端从
`raw.githubusercontent.com/x0rz4/Artemis-registry/main/packaging/` 读取。**不构建 dist、不打 Release、
不做预打包分发**（与破军一致：程序内嵌安装配方，远端只给清单）。

## 社区索引（packaging/sources.json）

本仓不仅发布自己写的内容，也**跟踪社区来源**：`sources.json` 登记可并入的第三方源（github/http 清单），
每个源给出定位（repo/path 或 url）、许可、启用状态与最近并入记录。流程：

1. 在 `sources.json` 增加/更新一条来源（指向其工具/Skill 清单或 GitHub 仓）；
2. `build_registry.py` 拉取、校验摘要、把条目并入本仓 `catalog-lock.json`/`skills-lock.json`（同名以本仓锁定为准）；
3. 随下个 Release 一起发布——客户端只认本仓一个稳定索引，无需直连各社区源。

这样既有「自编内容」，又能「汇聚社区索引」，符合破军式「一个目录统管 + 多来源并入」的组织方式。

## 从 Artemis-tools-skill 收件箱并入

`Artemis-tools-skill` 收 Agent 产出的工具用法 / Skill 素材。并入步骤：

1. 从 tools-skill 取定稿的 `skills/<name>/`（含 `SKILL.md` frontmatter 与 `LICENSE`）；
2. 复制进本仓 `skills/<name>/`，在 `skills-lock.json` 登记版本与 `license_sha256`；
3. 本仓校验（frontmatter、LICENSE、树摘要）、打包、随 Release 发布。

（本仓已在 `skills-lock.json` 收录工具指导；新增素材沿用同一登记流程。）

## 发布

1. 直接修改 `packaging/*.json` 清单（新增工具/Skill/MCP/来源）。
2. `python -m unittest discover -s scripts -p 'test_*.py' -v` 与清单校验。
3. 提交；打 tag（如 `v1.2.0`）时 CI 只把 `channels/stable.json` 的 `release` 前移，不产出任何构建物。

清单改动即生效（客户端按 raw 拉取）；不需要 Release 资产。
