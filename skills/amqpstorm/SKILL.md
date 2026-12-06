---
name: amqpstorm
description: 使用 amqpstorm 通过 AMQP 与管理 API 枚举 RabbitMQ 拓扑与节点状态，适合需要管理接口的场景；读取消息只取样。
license: AGPL-3.0-only
---

# RabbitMQ 管理 API 枚举

适用版本：以 `pip:amqpstorm` 安装的 2.10.x 为准。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。区分 AMQP（5672）与管理 API（15672，HTTP Basic）。管理 API 可拿到队列深度、连接与用户列表，信息量更大；先确认凭据与权限。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `amqpstorm.Connection(host, user, password, port=5672)` | AMQP 连接 |
| `channel.queue.declare(queue, passive=True)` | 被动查询队列 |
| `basic.get(queue)` | 单条取样 |
| `amqpstorm.management.ManagementApi('http://host:15672', credentials)` | 管理 API |
| `api.queues() / api.connections()` | 拓扑与连接列表 |

```bash
python3 -c "from amqpstorm.management import ManagementApi; a=ManagementApi('http://192.0.2.10:15672','guest','guest'); print([q['name'] for q in a.queues()])"
```

## 解释结果

管理 API 返回 JSON：队列含 `messages`、`consumers`、`arguments`；连接含 `peer_host`、`user`。这些字段能直接说明暴露面，比逐条读消息更安全。

## 故障与停止

- 管理 API 401：核对账号权限（monitoring 标签才可读全局）
- AMQP 握手失败：确认 vhost、heartbeat 与 TLS
- `guest` 被拒：guest 默认仅 localhost，改用实际账号
