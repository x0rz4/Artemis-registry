---
name: kubectl
description: 使用 kubectl 在已授权集群做资源枚举与 RBAC 权限探测（auth can-i），并读取 Pod/Secret 配置；不做破坏性变更。
license: AGPL-3.0-only
---

# K8s 资源枚举与 RBAC 探测

适用版本：以 `script` 方式部署的 kubectl 1.29+ 为准；`kubectl version --client` 复核，与集群版本偏差不宜过大。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认 kubeconfig 来源与当前 context（`config current-context`）。先做只读枚举，再评估是否有 `create pods`、`get secrets` 等敏感权限；不要在未确认的 context 上执行删除类命令。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `get nodes,pods,svc -A -o wide` | 全命名空间只读枚举 |
| `auth can-i --list` | 当前身份的权限清单 |
| `auth can-i create pods -n ns` | 单点权限判定 |
| `get secret <name> -o jsonpath='{.data}'` | 读取 Secret（base64） |
| `exec -it pod -- sh` | 进入 Pod（留痕） |
| `--context / -n` | 显式指定 context 与命名空间 |

```bash
kubectl auth can-i --list; kubectl get pods -A -o wide
```

## 解释结果

`auth can-i --list` 按资源列出 `yes/no`；`get secret` 的 base64 需解码后判断是否为真实凭据。汇报给出资源、命名空间与权限结论，不粘贴 Secret 原文。

## 故障与停止

- `Unauthorized`/证书过期：核对 kubeconfig 与集群地址，不猜测 token
- 权限不足：以 `can-i --list` 的实际结果说明边界
- 版本不兼容告警：用与集群匹配的 kubectl 版本
