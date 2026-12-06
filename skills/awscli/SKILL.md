---
name: awscli
description: 使用 AWS CLI 验证已授权凭据并做只读资源枚举（调用方身份、S3、IAM、EC2），评估权限边界；默认不执行写操作。
license: AGPL-3.0-only
---

# AWS 凭据验证与只读枚举

适用版本：以 `apt:awscli` 包为准（2.x）；`aws --version` 复核。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。凭据通过环境变量或 `--profile` 提供，不要写进仓库。先 `sts get-caller-identity` 确认身份与账号，再按最小必要范围枚举；写操作（创建/删除）需单独授权。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `sts get-caller-identity` | 确认身份与账号 ID |
| `--profile / --region` | 显式指定配置与区域 |
| `s3 ls / s3api list-buckets` | 列出存储桶 |
| `iam list-users / list-attached-user-policies` | IAM 枚举 |
| `ec2 describe-instances --filters` | 按条件查询实例 |
| `--output json --query` | JSON 输出与字段裁剪 |

```bash
aws sts get-caller-identity --output json; aws s3api list-buckets --query 'Buckets[].Name' --output json
```

## 解释结果

`get-caller-identity` 返回 `Account`/`Arn`/`UserId`，决定后续可用范围。枚举结果只取标识与关键属性；权限不足的错误码（`AccessDenied`/`UnauthorizedOperation`）本身就是权限边界证据。

## 故障与停止

- `InvalidClientTokenId`/`ExpiredToken`：凭据失效，记录时间点，不猜测新凭据
- `AccessDenied`：记录为权限边界，换只读接口验证其他资源
- 区域错误导致空结果：显式 `--region` 或逐区域枚举
