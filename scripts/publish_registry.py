#!/usr/bin/env python3
"""纯仓库分发发布：把 dist/ 与 channels/stable.json 提交进 main（不打 GitHub Release）。

客户端从 raw.githubusercontent.com/<repo>/main/dist/ 拉清单与 ZIP，靠 stable.json 的 SHA-256 校验。
本脚本：校验 dist 内摘要与 stable.json 一致 → 复制 dist/ 与 stable.json 进仓库 → 提交 main。
（版本号仅作语义标签与展示；内容完整性由 SHA-256 保证。）
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

from install_tools import sha256


def run(*args):
    return subprocess.run(args, check=True, capture_output=True, text=True).stdout


def publish(release):
    if not re.fullmatch(r"v\d+\.\d+\.\d+", release):
        raise ValueError("Invalid release")
    dist = Path("dist")
    index = json.loads((dist / "stable.json").read_text(encoding="utf-8"))
    if index["release"] != release:
        raise ValueError("Catalog release mismatch")
    # 校验：stable 引用的每个清单都存在且摘要一致。
    for kind in ("tools", "skills", "mcp", "sources", "consensus"):
        ref = index.get(kind)
        if not ref:
            continue
        f = dist / ref["url"].rsplit("/", 1)[1]
        if not f.exists():
            raise ValueError(f"缺少清单 {f}")
        if sha256(f) != ref["sha256"]:
            raise ValueError(f"清单摘要不符 {f}")

    # 把 dist/ 落到仓库 dist/（提交进 main）。
    target = Path("dist")
    if not target.exists() or target.resolve() == dist.resolve():
        pass  # 已就地构建
    run("git", "config", "user.name", "github-actions[bot]")
    run("git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com")
    Path("channels").mkdir(exist_ok=True)
    shutil.copyfile(dist / "stable.json", "channels/stable.json")
    # 确保 dist/ 不被 .gitignore 忽略（纯仓库分发需要提交）。
    gi = Path(".gitignore")
    if gi.exists():
        lines = [l for l in gi.read_text(encoding="utf-8").splitlines() if l.strip() not in ("dist/", "/dist")]
        gi.write_text("\n".join(lines) + "\n", encoding="utf-8")
    run("git", "add", "-f", "dist", "channels/stable.json")
    run("git", "commit", "-m", f"release {release}: dist + stable (repo-distributed)")
    run("git", "push", "origin", "HEAD:main")
    print(f"Published {release} to dist/ (repo distribution); stable updated")


if __name__ == "__main__":
    publish(sys.argv[1])
