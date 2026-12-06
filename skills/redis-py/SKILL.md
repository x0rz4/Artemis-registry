---
name: redis-py
description: 使用 redis-py 连接 Redis 枚举键空间、读取配置与持久化状态，验证未授权访问与危险配置；不执行破坏性命令。
license: AGPL-3.0-only
---

# Redis 键空间与配置枚举

适用版本：以 `pip:redis`（redis-py）安装的 5.x 为准。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认主机端口与是否有密码/ACL。先用 `PING`、`INFO` 验证连通，再 `SCAN`（不要用 `KEYS *`）枚举键；`CONFIG GET` 可判断持久化与危险参数。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `redis.Redis(host,port,password,decode_responses=True)` | 建立连接 |
| `ping() / info()` | 连通与版本信息 |
| `scan_iter(match='*', count=100)` | 游标式枚举键 |
| `config_get('*')` | 配置项（含 dir/dbfilename） |
| `type(key) / ttl(key)` | 键类型与过期 |

```bash
python3 -c "import redis; r=redis.Redis(host='192.0.2.10',port=6379,socket_timeout=5,decode_responses=True); print(r.ping()); print(r.info('server')['redis_version'])"
```

## 解释结果

`INFO` 的 `redis_version`、`connected_clients`、`role`（master/slave）；`CONFIG GET dir` 与 `dbfilename` 是写文件类风险的前提条件。键名模式常暴露业务结构，取样即可。

## 故障与停止

- `NOAUTH Authentication required`：需要密码，记录为已启用认证
- 连接被拒：确认 bind 配置与端口
- `KEYS` 卡死实例：改用 `SCAN` 分批，避免阻塞
