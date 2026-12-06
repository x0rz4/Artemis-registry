---
name: poppler
description: 使用 poppler 工具（pdftoppm/pdftotext/pdfinfo）把 PDF 渲染成图片或提取文本，用于报告预览与文档证据核对。
license: AGPL-3.0-only
---

# PDF 渲染与文本提取

适用版本：以 `apt:poppler-utils` 包为准（22.x/23.x）。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。先用 `pdfinfo` 看页数与页面尺寸，再决定渲染 DPI（`-r 150` 通常够报告用）。加密 PDF 需要密码参数；提取文本对扫描件无效。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `pdfinfo doc.pdf` | 页数、尺寸、加密状态 |
| `pdftoppm -r 150 -png doc.pdf out/page` | 逐页渲染为 PNG |
| `-f 2 -l 3` | 只渲染指定页范围 |
| `pdftotext -layout doc.pdf out.txt` | 保留版式提取文本 |
| `-upw / -opw` | 用户/所有者密码 |

```bash
pdfinfo /work/run-001/report.pdf; pdftoppm -r 150 -png -f 1 -l 3 /work/run-001/report.pdf /work/run-001/preview/page
```

## 解释结果

`pdfinfo` 的 `Pages`、`Page size`、`Encrypted` 决定后续参数；渲染后检查文字是否可读、图表是否清晰。`pdftotext` 结果用于检索关键字，不能替代版式核对。

## 故障与停止

- `Encrypted` 且无密码：报告需要密码，不尝试破解他人文档
- 渲染为空白：提高 DPI 或确认页面是否矢量/图层异常
- 字体缺失导致乱码：安装对应字体或改用图片形式呈现
