---
name: ssh
description: 使用 OpenSSH 客户端做登录验证、密钥认证与端口/动态转发，建立已授权环境下的运维与隧道通道；不用于口令猜测。
license: AGPL-3.0-only
---

# 登录验证、密钥认证与端口转发

适用版本：以 `apt:openssh-client` 包为准；`ssh -V` 复核版本与算法支持。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认目标主机、账号、认证方式（密钥或密码）与是否允许转发。首次连接的主机指纹要人工核对后再写入 known_hosts，不要用 `StrictHostKeyChecking=no` 掩盖未知主机。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-i key -p 22` | 私钥与端口 |
| `-L 8080:127.0.0.1:80` | 本地转发（把远端服务映射到本机） |
| `-R 9001:127.0.0.1:8080` | 远程转发（把本地服务暴露到远端） |
| `-D 1080` | 动态 SOCKS 代理，配合 proxychains4 |
| `-N -f` | 只建隧道不执行命令，后台运行 |
| `-o ConnectTimeout=10 -o BatchMode=yes` | 超时与非交互，避免卡在密码提示 |

```bash
ssh -i /work/keys/id_ed25519 -p 22 -N -D 1080 -o ConnectTimeout=10 ops@192.0.2.10
```

## 解释结果

先用 `-v` 一次确认协商算法与认证方式；转发是否生效用本地监听端口和一次实际请求验证。汇报不打印私钥内容与完整会话。

## 故障与停止

- `Permission denied (publickey)`：核对密钥权限 600、用户名与服务端允许的算法
- 主机指纹变化：停止并人工确认，不自动删除 known_hosts 条目
- 转发端口被占用：换本地端口，保留原隧道配置说明
