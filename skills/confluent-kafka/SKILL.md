---
name: confluent-kafka
description: 使用 confluent-kafka 连接 Kafka 枚举 topic、分区与消费组，按需取样消息验证暴露面；不提交偏移以免影响业务。
license: AGPL-3.0-only
---

# Kafka topic 与消费组枚举

适用版本：以 `pip:confluent-kafka` 安装的 2.x 为准（依赖 librdkafka）。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认 bootstrap servers、安全协议（PLAINTEXT/SASL_SSL）与凭据。`list_topics()` 是只读入口；消费取样用独立 `group.id` 且 `enable.auto.commit=false`。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `AdminClient({'bootstrap.servers': ...})` | 管理客户端 |
| `list_topics()` | topic 与分区元数据 |
| `Consumer({... 'group.id': 'probe', 'auto.offset.reset': 'earliest'})` | 取样消费者 |
| `subscribe([topic]) / poll(timeout)` | 订阅与拉取 |
| `enable.auto.commit=False` | 不提交偏移 |

```bash
python3 -c "from confluent_kafka.admin import AdminClient; a=AdminClient({'bootstrap.servers':'192.0.2.10:9092'}); print(list(a.list_topics().topics))")
```

## 解释结果

`list_topics()` 返回 topic → partitions/replicas；消费取样只取 schema 特征（字段名、条数），不导出业务内容。`__consumer_offsets` 等内部 topic 说明集群已启用消费组。

## 故障与停止

- `_TRANSPORT` 超时：确认 broker 地址、advertised.listeners 与网络
- `_AUTHENTICATION` 失败：核对 SASL 机制与 JAAS 配置
- 拉取阻塞：设 `poll(timeout)` 与总时长上限
