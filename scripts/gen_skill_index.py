#!/usr/bin/env python3
"""从 skills-lock.json 生成 packaging/skills.json（纯清单，不含 zip），并给 stable.json 加 skills 索引。

stable.json.skills.url -> packaging/skills.json
skills.json 直接复刻 skills-lock.json 的 version/skills 结构；Skill 内容随仓在 skills/<name>/，
客户端读取源码树，不需要也不发布任何 zip 包。
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://raw.githubusercontent.com/x0rz4/Artemis-registry/main/packaging/"


def main():
    lock = json.loads((ROOT / "packaging/skills-lock.json").read_text(encoding="utf-8"))
    (ROOT / "packaging/skills.json").write_text(
        json.dumps(lock, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    st_path = ROOT / "channels/stable.json"
    st = json.loads(st_path.read_text(encoding="utf-8"))
    st["skills"] = {"url": BASE + "skills.json"}
    st_path.write_text(json.dumps(st, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"skills.json skills={len(lock['skills'])}  stable keys={list(st)}")


if __name__ == "__main__":
    sys.exit(main())
