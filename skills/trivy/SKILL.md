---
name: trivy
description: 使用 Trivy 扫描容器镜像、文件系统、IaC 与仓库中的漏洞、密钥与错误配置，按严重级别输出可复现清单。
license: AGPL-3.0-only
---

# 镜像与配置漏洞扫描

适用版本：以 `github:aquasecurity/trivy` 构建为准（0.50+）；`trivy --version` 复核，数据库需联网更新或离线导入。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认扫描对象（image/fs/repo/config）与是否允许拉取漏洞库。离线环境用 `--offline-scan` 并预置 DB；`--scanners` 显式选择，避免默认全量拖慢。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `image <ref>` | 镜像扫描（可加 `--image-src remote`） |
| `fs / repo <path>` | 本地目录 / 仓库 |
| `config <path>` | IaC（Terraform/K8s/Dockerfile）错误配置 |
| `--scanners vuln,secret,misconfig` | 选择扫描器 |
| `--severity HIGH,CRITICAL` | 按严重级别过滤 |
| `--format json -o out.json` | 结构化输出 |
| `--ignore-unfixed` | 忽略无修复版本的漏洞 |

```bash
trivy image --scanners vuln --severity HIGH,CRITICAL --ignore-unfixed --format json -o /work/run-001/trivy.json nginx:1.25
```

## 解释结果

JSON 含 `Results[].Vulnerabilities[]`（`VulnerabilityID`、`PkgName`、`InstalledVersion`、`FixedVersion`、`Severity`）与 `Secrets`/`Misconfigurations`。`FixedVersion` 为空说明暂无修复，需评估缓解措施。

## 故障与停止

- DB 下载失败：改用离线 DB 或 `--skip-db-update`（需已有缓存），说明限制
- 镜像拉取失败：确认 registry 认证与网络，或用 `--input` 扫本地 tar
- 结果过多：用 `--severity`/`--ignore-unfixed` 收敛，保留原始 JSON
