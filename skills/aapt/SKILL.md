---
name: aapt
description: 使用 aapt 解析 APK 的 manifest 与资源清单（包名、权限、导出组件、SDK 版本），为后续反编译与动态测试提供入口信息。
license: AGPL-3.0-only
---

# APK manifest 与资源解析

适用版本：以 `apt:aapt` 包为准（aapt 1.x）；aapt2 参数不同，先确认实际二进制。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认 APK 路径与是否需要 `aapt2`。`badging` 给概要，`dump xmltree` 给完整 manifest 树；资源 ID 与字符串需要 `dump resources` 才能对应。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `dump badging app.apk` | 包名、版本、权限、启动 Activity |
| `dump permissions app.apk` | 声明的权限清单 |
| `dump xmltree app.apk AndroidManifest.xml` | 完整 manifest 结构（含 exported、intent-filter） |
| `dump resources app.apk` | 资源表（字符串、布局 ID） |
| `list app.apk` | 列出压缩包内文件 |

```bash
aapt dump badging /work/samples/app.apk; aapt dump xmltree /work/samples/app.apk AndroidManifest.xml | grep -E 'activity|exported|intent-filter' -A2
```

## 解释结果

重点：`package name`、`versionName/versionCode`、`uses-permission`、`android:exported=true` 的组件、`minSdkVersion`。导出组件是攻击面线索，需结合代码确认是否做了权限校验。

## 故障与停止

- `AndroidManifest.xml` 解析失败：APK 可能被加固/混淆，改用 apktool 解包后看
- `aapt: command not found`：确认包名（aapt vs aapt2）与 PATH
- 资源 ID 对不上：用 `dump resources` 的完整表或结合 jadx 的 R 类
