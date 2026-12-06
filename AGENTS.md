# AGENTS — Artemis-registry 维护手册

本仓是 Artemis 的**唯一功能发布仓**：自己打包发布工具 / Skill / MCP，并跟踪并入社区索引。
共识知识在独立仓 [Artemis-knowledge](https://github.com/x0rz4/Artemis-knowledge)。

## 心智模型

- **一个稳定索引**：客户端只读 `channels/stable.json`；其 `tools/skills/mcp/sources` 各引用一个
  带 SHA-256 的清单。客户端不直连第三方源。
- **本仓自编 + 社区并入**：内容可以自己写（锁文件），也可以登记社区来源（`packaging/sources.json`）
  由 `build_registry.py` 并入。同名冲突以本仓锁定为准。
- **不依赖 tools-skill 打包**：`Artemis-tools-skill` 是收件箱（Agent 产出素材），本仓人工审核后并入
  `skills/` 并登记版本。

## 新增一个工具（二进制）

1. 在 `packaging/catalog-lock.json` 增加条目：`name/purpose/kind/install_recipe/category/version/upstream/license`（`install_recipe` 形如 `apt:nmap`、`github:owner/repo`、`script`）。
2. 需要许可证归档时放 `licenses/<name>-LICENSE` 并在条目里记 `license_file`。
3. `python -m unittest discover -s scripts -p 'test_*.py' -v` → 提交（清单即发布物，无构建产物）。

## 新增一个 Skill

1. 素材来自 `Artemis-tools-skill`（或自写）：`skills/<name>/SKILL.md`（`---\nname: <name>\n...---` frontmatter）
   + `references/` + `LICENSE`。
2. 复制进本仓 `skills/<name>/`，在 `packaging/skills-lock.json` 登记 `name/version/license/license_sha256/description/changes`。
3. 校验：SKILL.md frontmatter 含 `name: <name>`；`LICENSE` 的 sha256 与锁一致；树可打包。
4. **catalog 里每个工具都要有同名 Skill**：新增工具（二进制）必须同时补 `skills/<tool>/`，否则
   `test_catalog_tools_have_skill` 失败。工具型 Skill 按统一四段骨架写（调用准备 / 参数与示例 / 解释结果 /
   故障与停止），并附 `references/sources.md` 记固定版本依据。
5. **同步云更新索引**：跑 `python scripts/gen_skill_index.py` 生成 `packaging/skills.json`
   （`skills-lock.json` 的纯清单副本，不含 zip），`channels/stable.json` 的 `skills` 引用不能缺
   （`test_skill_index_matches_lock` 校验一致）。

## 新增一个 MCP 服务器（配置）

1. 在 `packaging/mcp-lock.json` 增加 `{id,name,title,transport,command,args,url,env,requires}`。
2. stdio 用 `command`+`args`；http/sse 用 `url`；`env` 给占位（密钥由用户本地填）。
3. 客户端按 name 幂等登记、默认禁用、保留用户 env；不含可执行体。
4. **不得与 Artemis 内置常用预设重名**（playwright / chrome-devtools / burp / fetch /
   sequential-thinking / memory / filesystem / context7 / fofa / hexstrike / quake / censys / zoomeye，
   见客户端 `web/src/components/mcp-presets.tsx`）：索引只发布系统未内置的补充项，
   `test_mcp_does_not_duplicate_builtin_presets` 会拦下重复登记。

## 登记一个社区来源

1. 在 `packaging/sources.json` 增加 `{name,type(github|http),repo/branch/path|url,kind(community|inbox),license,enabled}`。
2. 启用前先人工核验来源可信、许可合规、摘要完整；`build_registry.py` 拉取并入时同名以本仓为准。
3. `last_merged` 记录并入的版本/时间。

## 从收件箱并入（Artemis-tools-skill）

见上文「新增一个 Skill」——把 tools-skill 里定稿的 `skills/<name>/` 复制进本仓并登记版本。
tools-skill 的 `catalog/tool-coverage.json` 与 `sources.json` 可用于核对来源与许可。

## 边界

- 禁止上游 latest；一切钉版本 + 摘要。
- 工具只用于获得授权的环境；CI 不发目标扫描，只跑 help/version 与架构检查。
- 不引入公共 OAST、外部 LLM 额度、Quake/Censys/ZoomEye 等第三方计费托管为默认依赖。
