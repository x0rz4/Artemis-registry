---
name: libreoffice
description: 使用 LibreOffice 无头模式把 Word/Excel/PPT 转成 PDF 或图片，用于报告排版检查与附件缩略图生成。
license: AGPL-3.0-only
---

# Office 文档转 PDF 预览

适用版本：以 `apt:libreoffice-writer libreoffice-calc libreoffice-impress` 包为准（7.x）。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认输入文件类型与输出格式。无头转换需独占用户配置目录，多任务并行时用 `-env:UserInstallation` 指定不同目录，避免锁冲突。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `--headless --convert-to pdf` | 转 PDF |
| `--convert-to pdf --outdir <dir>` | 指定输出目录 |
| `-env:UserInstallation=file:///tmp/lo1` | 独立配置目录（并发必需） |
| `--convert-to png` | 转图片（仅首屏） |
| `--infilter` | 指定输入过滤器（格式识别异常时） |

```bash
libreoffice --headless -env:UserInstallation=file:///tmp/lo1 --convert-to pdf --outdir /work/run-001/pdf /work/run-001/doc/report.docx
```

## 解释结果

转换成功会在输出目录生成同名 PDF；用 `pdfinfo` 核对页数与尺寸是否与原文档一致。字体替换会导致版式偏移，需目视抽查。

## 故障与停止

- 进程挂起/无输出：确认没有其他 LibreOffice 实例占用同一配置目录
- 中文变成方框：安装中文字体（如 Noto CJK）后重试
- 转换后页数异常：检查原文档是否含不支持的嵌入对象
