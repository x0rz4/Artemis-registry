---
name: kombu
description: 使用 kombu 通过统一接口连接 AMQP/Redis/SQS 等消息中间件，做队列声明查询与单条取样，适合多协议快速比对。
license: AGPL-3.0-only
---

# 多协议消息队列比对

适用版本：以 `pip:kombu` 安装的 5.x 为准。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认 broker URL（`amqp://`、`redis://`、`sqs://`）与凭据。`simple_queue_declare` 可只查队列深度；取样用 `basic_get`，不要建立长期消费者。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `kombu.Connection('amqp://user:pass@host:5672//')` | 建立连接 |
| `channel.queue_declare(queue, passive=True)` | 被动查询（不创建） |
| `simple_queue_declare(queue)` | 简化版队列信息 |
| `basic_get(queue, no_ack=True)` | 单条取样 |
| `ensure_connection(max_retries=1)` | 连接与重试控制 |

```bash
python3 -c "from kombu import Connection; c=Connection('amqp://guest:guest@192.0.2.10:5672//'); c.ensure_connection(max_retries=1); ch=c.channel(); print(ch.queue_declare(queue='tasks',passive=True).message_count)"
```

## 解释结果

`queue_declare(passive=True)` 返回 `queue`/`message_count`/`consumer_count`；`basic_get` 返回 `(message, delivery_tag)`。多协议场景注意各 broker 的语义差异（Redis 无真正队列声明）。

## 故障与停止

- `ConnectionRefused`：核对 broker URL 与端口
- `ChannelError: NOT_FOUND`：队列不存在，先用管理接口列清单
- Redis 协议语义不符：改用 redis-py 做精确枚举
