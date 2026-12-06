---
name: gmqtt
description: 使用 gmqtt（asyncio MQTT 客户端）连接 broker 枚举主题、订阅取样与测试发布，验证未授权访问与主题越权。
license: AGPL-3.0-only
---

# MQTT 主题枚举与取样

适用版本：以 `pip:gmqtt` 安装的 0.6.x 为准。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认 broker 地址端口（1883/8883）、是否需要认证与 TLS。`#` 通配订阅会拉全量消息，先用具体主题或 `+/...` 收窄；发布测试要用独立测试主题。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `MQTTClient(client_id)` | 创建客户端 |
| `connect(host, port)` | 连接（可带 username/password） |
| `subscribe('topic/#', qos=0)` | 订阅（通配慎用） |
| `publish('test/topic', payload, qos=0)` | 测试发布 |
| `on_message 回调` | 消息处理 |
| `set_auth / tls_set` | 认证与 TLS |

```bash
python3 - <<'PY'
import asyncio, gmqtt

async def main():
    c = gmqtt.MQTTClient("probe")
    await c.connect("192.0.2.10", 1883)
    c.subscribe("sensors/+/temp", qos=0)
    await asyncio.sleep(5)
    await c.disconnect()

asyncio.run(main())
PY
```

## 解释结果

`CONNACK` 返回码 0 表示连接成功（可能未授权即开放）；订阅后收到的主题名与 payload 结构说明数据敏感度。汇报给主题模式与条数，不贴业务数据。

## 故障与停止

- 连接被拒（返回码 4/5）：需要认证或无权限，记录为访问控制生效
- 订阅无消息：确认主题是否存在、QoS 与 retained 消息
- TLS 握手失败：确认 8883 与证书校验设置
