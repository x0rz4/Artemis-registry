---
name: jwt_tool
description: 使用 jwt_tool 解析与测试 JWT（alg 混淆、kid/jku 注入、弱密钥爆破、claims 篡改），验证令牌校验缺陷；仅在授权账号与目标上操作。
license: AGPL-3.0-only
---

# JWT 解析与校验缺陷测试

适用版本：以 `script` 方式安装的 jwt_tool 2.x 为准；`python3 jwt_tool.py -h` 复核子命令。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。准备一个有效的低权限令牌与其对应请求。先 `-d` 解码看清 header/payload；爆破需要字典，篡改后的令牌要放回真实请求验证，不能只看工具判定。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-d token` | 只解码，不发送请求 |
| `-T` | 进入交互式篡改模式 |
| `-M at` | alg=none 测试 |
| `-C -d wordlist` | 弱密钥爆破（HMAC） |
| `-X i -ju URL` | jku/x5u 注入测试 |
| `-t URL -rc cookies` | 带目标请求做自动验证 |

```bash
python3 jwt_tool.py -d eyJhbGciOi... ; python3 jwt_tool.py -C -d /work/wordlists/jwt-secrets.txt eyJhbGciOi...
```

## 解释结果

输出会标出 `EXPLOIT`/`VULNERABLE` 等结论；必须回到目标接口验证响应（是否越权返回数据）。爆破成功只说明密钥弱，仍需证明令牌可被服务端接受。

## 故障与停止

- 所有篡改令牌被拒：说明校验正常，记录为“未发现”而非失败
- 爆破耗时过长：限定字典规模与超时，保留已试部分
- 目标使用非对称算法：改测 kid/jku 类问题，不做 HMAC 爆破
