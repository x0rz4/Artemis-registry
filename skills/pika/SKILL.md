---
name: pika
description: 使用 pika 连接 RabbitMQ 枚举队列、交换机与绑定，按需读取消息验证暴露面；生产队列只取样，不消费清空。
license: AGPL-3.0-only
---

# RabbitMQ 队列枚举与取样

适用版本：以 `pip:pika` 安装的 1.3.x 为准。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认 AMQP 端口（5672/5671）、vhost 与凭据。管理 API（15672）与 AMQP 是两套入口。读取消息用 `basic_get` 单条取样，不要 `basic_consume` 长连消费。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `pika.BlockingConnection(Parameters)` | 建立连接 |
| `queue_declare(passive=True)` | 只查询队列是否存在（不创建） |
| `basic_get(queue, auto_ack=False)` | 单条取样后 nack/requeue |
| `queue_bind / exchange_declare` | 声明类操作会改变服务端状态 |
| `heartbeat / blocked_connection_timeout` | 连接保活与超时 |

```bash
python3 -c "import pika; c=pika.BlockingConnection(pika.ConnectionParameters('192.0.2.10',5672,'/',pika.PlainCredentials('guest','guest'))); ch=c.channel(); print(ch.queue_declare(queue='tasks',passive=True).method.message_count)"
```

## 解释结果

`queue_declare(passive=True)` 返回 `message_count`/`consumer_count`；`basic_get` 返回 `method, properties, body`，取样后按需 `basic_nack(requeue=True)` 归还。消息体只取结构特征，不整段落盘。

## 故障与停止

- `ACCESS_REFUSED`：核对 vhost 与用户权限（guest 通常仅限 localhost）
- `NOT_FOUND` 队列不存在：先 `queue_declare(passive=True)` 探测或用管理 API 列表
- 连接被重置：确认 TLS 要求（5671 + ssl_options）
