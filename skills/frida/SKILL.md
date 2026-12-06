---
name: frida
description: 使用 Frida 在已授权的 Android/iOS 应用上做动态 Hook（SSL pinning、加密函数、风控判定），观察运行时行为；需 root/越狱或可注入环境。
license: AGPL-3.0-only
---

# 动态 Hook 与运行时观察

适用版本：以 `pip:frida-tools` 安装的 16.x 为准；`frida --version` 与设备端 `frida-server` 版本应一致。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认设备已 root/越狱并部署匹配版本的 `frida-server`，或使用可注入的测试包。`frida-ps -U` 验证连接；脚本先用最小 Hook（打印参数）确认能挂上，再扩展。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-U -f <pkg>` | 连接 USB 设备并以 spawn 方式启动目标 |
| `-l script.js` | 加载 Hook 脚本 |
| `--no-pause` | spawn 后不暂停，直接运行 |
| `frida-ps -Ua` | 列出运行中的应用 |
| `Java.perform / Interceptor.attach` | 脚本内 Hook Java 方法 / native 函数 |
| `Module.findExportByName` | 定位 native 导出函数 |

```bash
frida -U -f com.example.app -l /work/run-001/hook.js --no-pause
```

## 解释结果

脚本用 `console.log` 输出被 Hook 的参数与返回值；确认 pinning 绕过生效要看原本失败的请求是否成功。汇报给出 Hook 点、观察到的值类型与结论，不贴完整密钥。

## 故障与停止

- `Failed to connect`：核对 frida-server 是否运行、端口转发与版本一致
- `java.lang.ClassNotFoundException`：类名被混淆，用 `enumerateLoadedClasses` 搜索
- Hook 后应用崩溃：缩小 Hook 范围或加 try/catch，记录崩溃日志
