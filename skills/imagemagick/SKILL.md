---
name: imagemagick
description: 使用 ImageMagick（magick/convert）处理证据图片：裁剪、放大、拼接、加水印与脱敏，满足报告配图要求。
license: AGPL-3.0-only
---

# 证据图片处理与脱敏

适用版本：以 `apt:imagemagick` 包为准（6.9/7.x）；命令名在不同发行版为 `magick` 或 `convert`，先探测。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认输入格式与输出要求（尺寸、格式、是否去元数据）。处理前保留原图副本；批量转换时用 `mogrify` 谨慎，先在小样本上验证参数。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `magick in.png -resize 1200x out.png` | 缩放（保持比例） |
| `-crop WxH+X+Y` | 裁剪指定区域 |
| `+append / -append` | 横向 / 纵向拼接多图 |
| `-annotate / -draw text` | 添加标注文字 |
| `-blur 0x8` | 模糊脱敏（对敏感区域） |
| `-strip` | 去除 EXIF 等元数据 |
| `identify -verbose` | 查看尺寸、色彩与元数据 |

```bash
magick /work/run-001/raw/shot.png -crop 900x600+120+80 +repage -strip /work/run-001/report/crop.png && identify /work/run-001/report/crop.png
```

## 解释结果

`identify` 确认输出尺寸与格式是否符合报告模板；脱敏区域要用像素级检查（放大后目视）确认不可复原。

## 故障与停止

- `convert: command not found`：改用 `magick` 或安装对应包
- 中文字体缺失：指定 `-font` 为系统已装字体，或用英文标注
- 输出体积过大：改 JPEG 并设 `-quality 85`
