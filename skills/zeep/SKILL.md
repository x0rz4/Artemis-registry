---
name: zeep
description: 使用 zeep 解析 WSDL、枚举 SOAP 操作并按需调用接口，用于 SOAP 服务的功能与越权测试；调用会真实改变服务端状态。
license: AGPL-3.0-only
---

# SOAP 接口解析与调用

适用版本：以 `pip:zeep` 安装的 4.x 为准。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。先 `Client(wsdl)` 加载并打印 `service` 与可用操作；确认认证方式（WS-Security/HTTP Basic/Token）。只读操作优先，写操作需明确授权。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `Client('https://host/svc?wsdl')` | 加载 WSDL |
| `client.service.<operation>(**kwargs)` | 调用操作 |
| `client.wsdl.dump() / client.service` | 查看接口定义 |
| `transport=Transport(...)` | 自定义会话、超时与证书 |
| `settings = Settings(strict=False, xml_huge_tree=True)` | 宽松解析大响应 |

```bash
python3 -c "from zeep import Client; c=Client('http://192.0.2.10:8080/svc?wsdl'); print([o for o in c.service._binding._operations])"
```

## 解释结果

WSDL 里 `operation`、`message`、`complexType` 决定参数结构；调用返回的是反序列化对象，需 `zeep.helpers.serialize_object` 转 dict 再分析。错误 `Fault` 含服务端异常信息，是重要线索。

## 故障与停止

- WSDL 解析失败：确认 URL、是否需要认证或 `?wsdl` 后缀
- `ValidationError`：参数类型/命名空间不符，按 WSDL 定义修正
- `Fault` 返回业务错误：记录 faultcode/faultstring，判断是参数问题还是权限问题
