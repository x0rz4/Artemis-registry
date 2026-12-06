---
name: pwntools
description: 使用 pwntools 编写二进制漏洞利用脚本（交互、打包、ROP、ELF 解析），把 PoC 固化为可复现实验；仅用于授权靶机与 CTF 环境。
license: AGPL-3.0-only
---

# 二进制利用脚本编写

适用版本：以 `pip:pwntools` 安装的 4.x 为准；`pwn version` 复核。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。先确认二进制架构、保护（`checksec`）、交互协议与偏移。脚本里把目标地址、端口、偏移写成常量便于复核；用 `context.log_level` 控制输出。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `from pwn import *` | 常用入口（ELF/remote/process/tube） |
| `ELF('./bin')` | 解析符号、PLT/GOT、段信息 |
| `remote(host, port)` | 远程交互 |
| `p64/p32/u64` | 按架构打包/解包 |
| `ROP(elf)` | 构造 ROP 链 |
| `cyclic / cyclic_find` | 定位溢出偏移 |
| `context.arch / context.log_level` | 架构与日志级别 |

```bash
python3 -c "from pwn import *; context.log_level='error'; io=remote('192.0.2.10',1337); io.sendline(cyclic(200)); print(io.recvall(timeout=3))"
```

## 解释结果

脚本输出用于定位崩溃偏移与可控寄存器；成功标志是拿到目标预期行为（shell/读取 flag）。保留脚本与运行日志，注明依赖版本。

## 故障与停止

- 连接被拒：确认服务端口与协议（TCP/UDP）
- 偏移不对：用 `cyclic_find` 从崩溃值反查，注意架构位宽
- ASLR/PIE 导致地址漂移：改用泄露或部分覆盖，记录保护状态
