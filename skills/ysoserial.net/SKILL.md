---
name: ysoserial.net
description: 使用 ysoserial.net 生成 .NET 反序列化/ViewState payload，按目标序列化器与 gadget 选择，用于验证 .NET 应用的格式化器缺陷。
license: AGPL-3.0-only
---

# .NET 反序列化 payload 生成

适用版本：以 `script` 方式部署的 ysoserial.net v1.36 为准；需在 Windows 侧运行（.NET Framework）。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认目标序列化器（BinaryFormatter/LosFormatter/Json.Net/ViewState）与可用 gadget。ViewState 场景还需要 machineKey（`--viewstatekey`）。生成物与验证都要在授权环境内。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-g <gadget> -f <formatter> -c <command>` | 链 / 格式化器 / 命令 |
| `-o raw|base64` | 输出形式 |
| `--viewstatekey` | ViewState 场景的 machineKey |
| `-p <plugin>` | 插件（如 Altserialization） |
| `--outputpath` | 写文件 |

```bash
ysoserial.exe -g TypeConfuseDelegate -f LosFormatter -c 'whoami' -o base64
```

## 解释结果

输出为 payload 字符串/字节。验证要在目标入口实际提交并观察结果（回连、延时、响应差异），仅生成成功不代表可利用。

## 故障与停止

- 目标报反序列化异常：格式化器或 gadget 不匹配，换组合
- ViewState 校验失败：machineKey 不对或已启用 MAC 校验，记录为不可行
- 运行时缺失 .NET 组件：在 Windows 环境补齐依赖，不在目标安装
