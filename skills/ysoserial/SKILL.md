---
name: ysoserial
description: 使用 ysoserial 生成 Java 反序列化 payload，按目标 classpath 选择 gadget 链；生成物只用于已授权验证，需配合实际反序列化入口。
license: AGPL-3.0-only
---

# Java 反序列化 payload 生成

适用版本：以 `github:frohoff/ysoserial` 构建的 0.0.6 为准；JDK 版本影响可用链。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。先确认目标反序列化入口与依赖库（从 pom/依赖或错误回显推断）。不同链依赖不同库，选错链会直接失败；`--help` 列出全部链。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `<gadget> '<command>'` | 生成指定链的 payload（stdout 为原始字节） |
| `-o out.bin` | 写文件 |
| `--help / -h` | 列出可用链 |
| `CommonsCollections5/6, URLDNS` | 常见链：命令执行 / 仅 DNS 探测 |

```bash
java -jar /opt/ysoserial.jar URLDNS 'http://OAST_DOMAIN/x' > /work/run-001/urldns.bin
```

## 解释结果

先用手感最轻的 `URLDNS` 验证入口是否存在反序列化（看 OOB 回连），再用命令执行链。payload 字节不要贴进报告正文，只记录链名、命令与回连证据。

## 故障与停止

- `ClassNotFoundException` 于目标侧：目标缺该库，换链
- 回连无响应：入口可能未触发或做了白名单过滤，记录限制
- 生成失败/版本不匹配：核对 JDK 与 ysoserial 版本，改用匹配的构建
