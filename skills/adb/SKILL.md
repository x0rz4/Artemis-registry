---
name: adb
description: 使用 adb 直连已授权的 Android 设备或模拟器，做应用安装、日志抓取、文件拉取与端口转发，为移动端测试提供通道。
license: AGPL-3.0-only
---

# Android 设备直连与日志抓取

适用版本：以 `apt:adb` 包为准（platform-tools 34+）；`adb version` 复核，设备端版本过低会限制部分命令。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。先 `adb devices` 确认设备在线（`device` 而非 `unauthorized`）。多设备时用 `-s <serial>` 显式指定；模拟器与真机行为不同，结论要注明环境。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `devices -l` | 列出设备与型号 |
| `-s <serial>` | 多设备时指定目标 |
| `install -r app.apk / uninstall pkg` | 安装（覆盖）/ 卸载 |
| `logcat -s <tag>:V` | 按标签过滤日志，避免全量刷屏 |
| `pull / push` | 从设备取文件 / 推文件到设备 |
| `forward tcp:8080 tcp:8080` | 端口转发（访问设备本地服务） |
| `shell pm list packages -3` | 列出第三方包 |

```bash
adb -s emulator-5554 shell pm list packages -3; adb -s emulator-5554 logcat -d -s ActivityManager:I > /work/run-001/logcat.txt
```

## 解释结果

`logcat -d` 是一次性 dump，适合事后分析；长期观察用 `logcat | grep`。包名、版本与 `dumpsys package <pkg>` 的信息是后续静态分析的输入。

## 故障与停止

- 设备显示 `unauthorized`：在设备上确认调试授权，或重新 `adb kill-server` 后连接
- `no devices/emulators found`：确认 USB 调试/模拟器端口与 udev 规则
- install 报 `INSTALL_FAILED_*`：按错误码判断签名冲突或版本降级限制，记录原文
