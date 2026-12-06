---
name: gobuster
description: 使用 gobuster 做目录/文件、DNS 与 vhost 爆破，用状态码与长度过滤收敛候选；爆破规模与速率必须与任务预算一致。
license: AGPL-3.0-only
---

# 目录/DNS/vhost 爆破

适用版本：以 `apt:gobuster` 包为准（3.6.x）；子命令 `dir/dns/vhost/fuzz` 参数不同。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。明确模式（`dir`/`dns`/`vhost`）、字典与线程数。先小字典观察基线响应（404 页面长度），再决定过滤条件；vhost 爆破需要目标 IP 与域名列表。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `dir -u URL -w wordlist` | 目录/文件枚举 |
| `-x php,js,txt` | 追加扩展名 |
| `-s 200,204,301,302,403` | 保留状态码 |
| `--exclude-length` | 排除基线长度，处理软 404 |
| `dns -d domain -w subs.txt` | DNS 子域爆破 |
| `vhost -u URL --domain domain` | 虚拟主机枚举 |
| `-t / --delay / --timeout` | 线程、延时、超时 |

```bash
gobuster dir -u https://app.example.com -w /work/wordlists/common.txt -x php,js -s 200,204,301,302,403 -t 10 --timeout 10s -o /work/run-001/gobuster.txt
```

## 解释结果

输出每行含路径、状态码与长度。软 404（全部 200 且长度相同）必须先用 `--exclude-length` 处理；403 说明存在但受限，值得记录而非丢弃。

## 故障与停止

- 全部 200 同长度：存在通配响应，取基线长度后排除，或改用 `fuzz` 模式
- 连接超时/被限流：降低 `-t`、加 `--delay`，重复错误即停
- 字典缺失：报告依赖缺口，不从不明来源临时下载
