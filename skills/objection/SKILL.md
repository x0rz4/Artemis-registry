---
name: objection
description: 使用 objection 基于 Frida 做常见移动端绕过（SSL pinning、root/越狱检测、生物识别）与快速探查，减少手写 Hook 脚本。
license: AGPL-3.0-only
---

# 移动端常见绕过与快速探查

适用版本：以 `pip:objection` 安装的 1.11.x 为准；依赖同版本 frida。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认设备连接与 frida-server 可用。`patchapk` 会重打包并注入 gadget（需 apktool 与签名工具），适合无 root 场景；`explore` 用于交互式探查。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-g com.example.app explore` | 连接并进入交互 shell |
| `android sslpinning disable` | 禁用常见 pinning 实现 |
| `android root disable` | 绕过 root 检测 |
| `android hooking list activities` | 列出 Activity（攻击面） |
| `patchapk -s app.apk` | 重打包注入（无 root 方案） |
| `android keystore list` | 列出 keystore 条目 |

```bash
objection -g com.example.app explore -s 'android sslpinning disable'
```

## 解释结果

命令返回 `(agent) ...` 表示已注入；pinning 是否真被绕过要用代理抓包验证（能解密 HTTPS）。列出组件后与 manifest 的 exported 标记交叉核对。

## 故障与停止

- 注入失败：核对 frida 版本、设备架构与目标是否加固
- pinning 仍生效：目标用了自定义校验，需手写 Frida Hook 定位具体函数
- patchapk 失败：检查 apktool/签名环境，保留原始 APK
