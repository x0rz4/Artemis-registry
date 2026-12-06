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
| `tools-lock.json` | `tools.json` | 工具固定版本 + 上游 URL + 每架构 SHA-256 + 许可证；产物为 ZIP |
| `skills-lock.json` | `skills.json` | Skill 包（`skills/<name>/SKILL.md` + references + LICENSE） |
| `mcp-lock.json` | `mcp.json` | MCP 服务器**配置**（stdio/http/sse；不含可执行体） |
| `sources.json` | `sources.json` | **社区索引**：本仓跟踪并入的第三方 / 社区来源清单（见下） |

`build_registry.py` 依据上述锁文件产出各 catalog + 稳定索引 `channels/stable.json`，并把
`tools/skills/mcp/sources` 的 `{url,sha256}` 写入索引。已发布版本的清单摘要不可变化。

## 社区索引（packaging/sources.json）

本仓不仅发布自己写的内容，也**跟踪社区来源**：`sources.json` 登记可并入的第三方源（github/http 清单），
每个源给出定位（repo/path 或 url）、许可、启用状态与最近并入记录。流程：

1. 在 `sources.json` 增加/更新一条来源（指向其 `tools.json`/`skills.json` 清单或 GitHub 仓）；
2. `build_registry.py` 拉取、校验摘要、把条目并入本仓 `tools.json`/`skills.json`（同名以本仓锁定为准）；
3. 随下个 Release 一起发布——客户端只认本仓一个稳定索引，无需直连各社区源。

这样既有「自编内容」，又能「汇聚社区索引」，符合破军式「一个目录统管 + 多来源并入」的组织方式。

## 从 Artemis-tools-skill 收件箱并入

`Artemis-tools-skill` 收 Agent 产出的工具用法 / Skill 素材。并入步骤：

1. 从 tools-skill 取定稿的 `skills/<name>/`（含 `SKILL.md` frontmatter 与 `LICENSE`）；
2. 复制进本仓 `skills/<name>/`，在 `skills-lock.json` 登记版本与 `license_sha256`；
3. 本仓校验（frontmatter、LICENSE、树摘要）、打包、随 Release 发布。

（本仓已在 `skills-lock.json` 收录工具指导；新增素材沿用同一登记流程。）

## 发布

1. 修改锁文件 / 收录来源中的明确版本、上游 URL、SHA-256、许可证与更新内容，禁止使用上游 latest。
2. `python -m unittest discover -s scripts -p 'test_*.py' -v`。
3. 提交源码，创建并推送语义版本 tag，例如 `v1.1.0`。
4. Actions 打包 ZIP（含 MCP 配置清单与社区来源清单），检查两种架构，只运行帮助/版本命令；全部通过后
   上传草稿 Release，重新下载比对所有资产，再公开 Release，最后提交 `channels/stable.json`。

已存在的 Release 拒绝覆盖，失败不推进稳定索引。回退稳定渠道见发布脚本说明。
