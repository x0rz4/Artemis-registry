# 贡献指南

欢迎向 Artemis 的工具 / Skill / MCP / 社区来源贡献。**本仓是唯一发布仓**，客户端只订阅它。

## 我要投稿工具用法 / Skill（来自 Agent 或人工）

1. 先把素材提交到**收件箱仓** [Artemis-tools-skill](https://github.com/x0rz4/Artemis-tools-skill)：
   - 工具用法：`skills/<tool>/SKILL.md`（frontmatter 含 `name`）+ `references/`；
   - 在其 `catalog/tool-coverage.json` 登记覆盖与来源。
2. 维护者审核后，**并入本仓** `skills/<name>/` 并在 `packaging/skills-lock.json` 登记版本，随 Release 发布。
3. （也可直接在本仓提 PR：`skills/<name>/` + 锁文件登记，需通过 `scripts` 校验。）

## 我要登记一个社区来源（第三方工具/Skill 索引）

- 在 `packaging/sources.json` 增加来源（github 仓或 http 清单 URL），注明 `kind` 与 `license`；
- 启用前请确保：来源可访问、内容许可合规、清单带 SHA-256、无凭据/恶意载荷；
- 启用后把来源条目并入 `packaging/catalog-lock.json`/`skills-lock.json`（同名以本仓锁定为准）。

## 我要加一个 MCP 服务器

- 在 `packaging/mcp-lock.json` 加配置条目（stdio/http/sse + env 占位），无二进制。
- `id` 与 `name` 保持一致、`title`/`requires` 必填（说明依赖与凭据由谁填）。
- **不要重复系统内置的 13 条常用预设**（playwright / chrome-devtools / burp / fetch /
  sequential-thinking / memory / filesystem / context7 / fofa / hexstrike / quake / censys / zoomeye）。
  预设归客户端 `web/src/components/mcp-presets.tsx`，本仓只发补充项。

## 提交前自检

```bash
python -m unittest discover -s scripts -p 'test_*.py' -v
```

校验覆盖：catalog 工具 ↔ Skill 一一对应、`skills/` 目录与 `skills-lock.json` 一致、SKILL.md frontmatter
（`name`/`description`/`license`）、`LICENSE` 的 SHA-256、`references/` 链接可解析、MCP 条目字段完整且不与
内置预设重名。

## 边界

- 一切钉版本 + 摘要，禁止 latest；不提交真实凭据、目标私有数据或可执行载荷到 MCP/Skill 文本。
- 工具仅用于获得授权的环境。共识知识（方法论）请投到 [Artemis-knowledge](https://github.com/x0rz4/Artemis-knowledge)。
