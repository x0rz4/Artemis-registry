---
name: killwxapkg
description: 使用 killwxapkg 解包微信小程序 wxapkg（自动解密、分包合并、还原工程结构），用于前端逻辑与接口分析。
license: AGPL-3.0-only
---

# 微信小程序解包

适用版本：以 `script` 方式部署的 killwxapkg 快照为准；不同版本对 4.x 加密包支持不同。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。先取得目标小程序的 wxapkg 文件（设备内 `__APP__.wxapkg` 或分包目录）。确认样本来源与授权；解包输出到独立目录，保留原始包。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-id <appid>` | 指定小程序 AppID |
| `-in <path>` | 输入 wxapkg 文件或目录 |
| `-out <dir>` | 输出目录 |
| `-r` | 递归处理分包 |
| `-d` | 解密（新版本加密包需要） |

```bash
python3 killwxapkg.py -id wx1234567890abcdef -in /work/samples/wxapkg -out /work/run-001/wx -r -d
```

## 解释结果

产物含 `app.json`（页面与分包）、`.wxml/.wxss/.js`。先看 `app.json` 的 `pages` 与 `subpackages` 建立路由表，再在 js 里搜 `request`/`baseURL`/`appid` 提取接口。

## 故障与停止

- 解密失败：包为 4.x 加密格式，需对应版本工具或从运行设备取解密后文件
- 分包缺失：加 `-r` 并确认主包与分包目录都在输入路径下
- js 被压缩混淆：先格式化（prettier/js-beautify）再检索关键字
