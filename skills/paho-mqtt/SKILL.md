---
name: paho-mqtt
description: 使用 paho-mqtt 编写 MQTT 探测脚本（v3.1.1/v5），完成连接、订阅取样与主题枚举，作为 gmqtt 的同步替代。
license: AGPL-3.0-only
---

# MQTT 探测脚本编写

适用版本：以 `pip:paho-mqtt` 安装的 2.x 为准；注意 v2 的回调 API 与 v1 不同。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认协议版本（`MQTTv311`/`MQTTv5`）与认证方式。用 `loop_start()` 后台跑网络循环，脚本里加总时长上限，避免挂死。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)` | v2 回调 API |
| `connect(host, port, keepalive)` | 连接 |
| `subscribe(topic, qos)` | 订阅 |
| `publish(topic, payload, qos)` | 发布 |
| `tls_set()` | 启用 TLS |
| `loop_start / loop_forever` | 网络循环 |

```bash
python3 -c "import paho.mqtt.client as m; c=m.Client(m.CallbackAPIVersion.VERSION2); c.connect('192.0.2.10',1883,30); c.subscribe('sensors/+/temp'); c.loop_start(); import time; time.sleep(5); c.loop_stop()"
```

## 解释结果

`on_connect` 的 `reason_code` 为 0 表示成功；`on_message` 给出主题与 payload。通配订阅结果要按主题层级归类，便于判断越权范围。

## 故障与停止

- 回调签名错误（v1 写法）：按 v2 API 调整参数个数
- `ConnectionRefusedError`：确认端口、协议版本与 TLS
- 收不到 retained 消息：订阅时确认主题与 broker 是否保留消息
