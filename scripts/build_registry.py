"""清单校验与打包工具函数（无 dist 产物）。

本仓为 Pojun 式「清单云更新」：`packaging/*.json` 就是发布物，客户端从 raw 直接拉取，
不构建 dist、不打 Release。本模块只保留校验/打包所需的纯函数，供测试与 CI 使用。
"""
import hashlib
import json
import re
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "x0rz4/Artemis-registry"


def tree_hash(root):
    """目录内容摘要：相对路径 + 文件 sha256 排序后聚合（与客户端 registryTreeHash 语义一致）。"""
    root = Path(root)
    entries = []
    for p in sorted(root.rglob("*")):
        if p.is_file():
            rel = p.relative_to(root).as_posix()
            h = hashlib.sha256(p.read_bytes()).hexdigest()
            entries.append(f"{h}  {rel}")
    return hashlib.sha256(("\n".join(entries) + "\n").encode()).hexdigest()


def pack(root, destination):
    """把目录打成确定性 ZIP（固定时间戳/权限，仅普通文件）。"""
    root = Path(root)
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(destination, "w", zipfile.ZIP_DEFLATED) as bundle:
        for p in sorted(root.rglob("*")):
            if p.is_file():
                info = zipfile.ZipInfo(p.relative_to(root).as_posix(), date_time=(1980, 1, 1, 0, 0, 0))
                info.external_attr = (0o644 & 0xFFFF) << 16
                info.compress_type = zipfile.ZIP_DEFLATED
                bundle.writestr(info, p.read_bytes())
        if bundle.testzip() is not None:
            raise ValueError("ZIP validation failed")


def write_json(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sha256_of(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_packaging(name):
    return json.loads((ROOT / "packaging" / name).read_text(encoding="utf-8"))


def catalog_release_ok(release):
    return bool(re.fullmatch(r"v\d+\.\d+\.\d+", release or ""))
