---
name: wedecode
description: 使用 wedecode 做高质量小程序解包（WXML/WXS/WASM/4.x 加密），还原可读工程结构；GPL-3.0 外部工具，仅用于授权样本。
license: AGPL-3.0-only
---

# 小程序高质量解包

适用版本：以 `script` 方式部署的 wedecode 快照为准；`wedecode --help` 复核参数。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认输入为 wxapkg 或已解密的包目录。wedecode 强调 WXML/WXS 还原质量，适合需要看模板逻辑与 WASM 的场景；输出目录一次任务一个。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-i <path>` | 输入 wxapkg/目录 |
| `-o <dir>` | 输出目录 |
| `--no-wasm` | 跳过 WASM 还原（更快） |
| `--no-merge` | 不合并分包 |
| `--format` | 格式化输出代码 |

```bash
wedecode -i /work/samples/app.wxapkg -o /work/run-001/wedecode --format
```

## 解释结果

关注 `pages/` 下的 `.wxml` 与 `.js` 对应关系，`app.json` 的路由与权限配置；WASM 反编译产物需人工核对，不能直接当源码。

## 故障与停止

- 输入格式不识别：确认是 wxapkg 而非已解包目录，或反之
- WASM 还原失败：加 `--no-wasm` 先拿到其余产物
- 输出结构混乱：关闭 `--no-merge` 保持分包独立，便于定位
