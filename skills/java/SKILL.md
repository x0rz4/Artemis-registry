---
name: java
description: 使用 JVM 运行时（java/javac/keytool/jarsigner）支撑 apktool、jadx 与 ysoserial 等工具，并完成签名与证书操作；不用于在生产环境随意升级 JDK。
license: AGPL-3.0-only
---

# JVM 运行时与签名操作

适用版本：以 `apt:openjdk-17-jre-headless` 包为准；需要编译时另装 JDK（`openjdk-17-jdk-headless`）。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。先 `java -version` 确认版本；部分工具（如旧版 apktool、ysoserial）对 JDK 版本敏感。`keytool`/`jarsigner` 用于 APK/JAR 签名，需先生成或取得 keystore。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-version / -Xmx2g` | 版本检查 / 提高堆内存 |
| `-jar tool.jar` | 运行 jar 工具 |
| `keytool -genkeypair -keystore k.jks -alias a -keyalg RSA` | 生成签名密钥 |
| `jarsigner -sigalg SHA256withRSA -digestalg SHA-256 app.apk a` | v1 签名 |
| `keytool -list -v -keystore k.jks` | 查看证书信息 |

```bash
keytool -genkeypair -v -keystore /work/run-001/test.jks -alias test -keyalg RSA -keysize 2048 -validity 365 -storepass changeit -keypass changeit -dname 'CN=test'
```

## 解释结果

`java -version` 的输出决定能否运行目标工具；签名后用 `apksigner verify` 或 `jarsigner -verify` 确认。证书信息只记录别名与有效期，不导出私钥。

## 故障与停止

- `UnsupportedClassVersionError`：工具要求更高 JDK，安装匹配版本或改用对应构建
- OOM：加 `-Xmx` 并减少并行任务
- 签名校验失败：确认 v1/v2 签名方案与 minSdk 要求
