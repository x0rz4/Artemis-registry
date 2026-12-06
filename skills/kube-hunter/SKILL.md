---
name: kube-hunter
description: 使用 kube-hunter 探测 Kubernetes 集群攻击面（API Server 暴露、匿名访问、kubelet、etcd、Dashboard），按风险等级整理发现。
license: AGPL-3.0-only
---

# K8s 攻击面探测

适用版本：以 `pip:kube-hunter` 安装的 0.6.x 为准。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认探测模式：`--remote`（外部视角）、`--internal`（集群内 Pod 视角）或指定 CIDR。主动模式会尝试利用（如匿名创建 Pod），默认只做被动检测。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `--remote HOST` | 远程扫描指定集群 |
| `--internal` | 在集群内运行 |
| `--cidr 10.0.0.0/24` | 网段扫描 |
| `--active` | 启用主动利用检测（有副作用） |
| `--report json --log out.json` | 结构化报告 |
| `--quick` | 只做快速检查 |

```bash
kube-hunter --remote 192.0.2.10 --report json --log /work/run-001/kubehunter.json
```

## 解释结果

报告含 `vulnerabilities` 数组，每项有 `severity`、`vid`、`description`、`evidence`。`evidence` 是判定依据（如匿名返回 200），必须复核；`active` 模式的结果要注明产生了实际对象。

## 故障与停止

- 全部 `unknown`：确认 API Server 端口与是否被网络策略拦截
- 主动检测被拒：说明 RBAC 或准入控制生效，属正常
- 扫描超时：缩小 CIDR 或 `--quick`，保留已产出报告
