---
name: apktool
description: 使用 apktool 解包与重打包 APK（资源 + smali），用于查看 manifest、资源与修改后回编验证；重打包需重新签名。
license: AGPL-3.0-only
---

# APK 解包与重打包

适用版本：以 `apt:apktool` 包为准（2.9.x）；`apktool --version` 复核，framework 版本影响资源解码。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。先解包到独立目录，保留原始 APK 副本。修改 smali/资源后必须 `b` 回编，并用 `keytool`+`apksigner`/`jarsigner` 重新签名才能安装；加固样本解包后多为壳代码。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `d app.apk -o outdir` | 解码（资源 + smali） |
| `d -s app.apk` | 只解资源，不反编译 dex（更快） |
| `b outdir -o patched.apk` | 回编 |
| `--frame-path` | 指定 framework 目录，避免版本冲突 |
| `d -f` | 覆盖已存在目录 |

```bash
apktool d /work/samples/app.apk -o /work/run-001/app_src -f; grep -rn 'setJavaScriptEnabled' /work/run-001/app_src/smali | head
```

## 解释结果

产物里 `AndroidManifest.xml` 已是明文 XML，`smali/` 按包路径组织，`res/` 为资源。搜索关键 API（网络、WebView、加密、root 检测）比通读全部 smali 高效。

## 故障与停止

- 回编失败：多为资源引用或 smali 语法问题，保留错误行号，改回最小改动
- 安装报签名错误：重新签名（v1+v2），并卸载旧版本
- 解包后没有业务代码：样本被加固，需先脱壳，记录限制
