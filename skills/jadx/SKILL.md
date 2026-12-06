---
name: jadx
description: 使用 jadx 把 APK/DEX 反编译成 Java 源码，检索接口、密钥与业务逻辑；反编译结果可能有误差，关键结论回到 smali 或动态验证。
license: AGPL-3.0-only
---

# APK/DEX 反编译与检索

适用版本：以 `script` 方式部署的 jadx 1.5.x 为准；`jadx --version` 复核。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。大 APK 反编译耗内存，先 `--no-res` 跳过资源；需要全文检索时用 `-d` 输出到目录再 grep。混淆后的类名可读性差，按字符串常量与 API 调用定位。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-d outdir app.apk` | 输出到目录（便于检索） |
| `--no-res` | 不反编译资源，加快速度 |
| `--deobf` | 尝试反混淆命名 |
| `-j 4` | 并行线程数 |
| `--show-bad-code` | 显示反编译失败的代码片段 |
| `jadx-gui` | 图形界面检索（本地使用） |

```bash
jadx -d /work/run-001/jadx --no-res -j 4 /work/samples/app.apk && grep -rn 'https://' /work/run-001/jadx/sources | head -50
```

## 解释结果

先看 `sources/` 下的包结构与 `resources/AndroidManifest.xml`；用 `grep` 找硬编码域名、密钥、`addJavascriptInterface`、`setSSLPinning` 等。反编译失败的方法会显示 `// decompilation error`，需回退 smali 核对。

## 故障与停止

- 内存不足/OOM：提高 `-Xmx`、减少 `-j`、加 `--no-res`
- 大量反编译错误：样本被混淆/加固，改用 smali 层分析
- 输出目录已存在：换新目录，避免混入上次结果
