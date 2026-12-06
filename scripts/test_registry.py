import hashlib
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from build_registry import ROOT, pack, tree_hash

VALID_KINDS = {"apt", "pip", "github", "script", "manual"}


class ManifestTests(unittest.TestCase):
    """清单即发布物：只校验 packaging/*.json 的结构与引用完整性。"""

    def test_catalog_shape(self):
        cat = json.loads((ROOT / "packaging/catalog-lock.json").read_text(encoding="utf-8"))
        self.assertGreater(len(cat["tools"]), 0)
        names = set()
        for t in cat["tools"]:
            self.assertTrue(t.get("name"), "工具缺 name")
            self.assertNotIn(t["name"], names, f"工具重复: {t['name']}")
            names.add(t["name"])
            self.assertIn(t.get("kind"), VALID_KINDS, f"{t['name']} kind 非法: {t.get('kind')}")
            if t["kind"] in ("apt", "pip", "github"):
                self.assertTrue(t.get("install_recipe"), f"{t['name']} 缺安装配方")
        # 官方工具必须带版本与许可证（原 tools-lock 职责）
        for n in ("httpx", "naabu", "subfinder", "katana", "ffuf", "nuclei", "fscan", "kscan"):
            self.assertIn(n, names, f"缺少官方工具 {n}")
            item = next(x for x in cat["tools"] if x["name"] == n)
            self.assertTrue(item.get("version"), f"{n} 缺 version")
            self.assertTrue(item.get("license"), f"{n} 缺 license")

    def test_mcp_shape(self):
        mcp = json.loads((ROOT / "packaging/mcp-lock.json").read_text(encoding="utf-8"))
        self.assertGreater(len(mcp["items"]), 0)
        for it in mcp["items"]:
            self.assertIn(it["transport"], {"stdio", "http", "sse"}, it["name"])
            if it["transport"] == "stdio":
                self.assertTrue(it.get("command"), f"{it['name']} stdio 缺 command")
            else:
                self.assertTrue(it.get("url"), f"{it['name']} {it['transport']} 缺 url")

    def test_sources_shape(self):
        src = json.loads((ROOT / "packaging/sources.json").read_text(encoding="utf-8"))
        for s in src["sources"]:
            self.assertIn(s["type"], {"github", "http"}, s["name"])
            self.assertIn(s["kind"], {"inbox", "community"}, s["name"])

    def test_stable_references_exist(self):
        st = json.loads((ROOT / "channels/stable.json").read_text(encoding="utf-8"))
        self.assertRegex(st["release"], r"^v\d+\.\d+\.\d+$")
        for kind, ref in st.items():
            if kind == "release" or not isinstance(ref, dict):
                continue
            fname = ref["url"].rsplit("/", 1)[-1]
            self.assertTrue((ROOT / "packaging" / fname).exists(), f"stable.{kind} 指向不存在的 {fname}")

    def test_no_duplicate_tool_lock(self):
        """tools-lock 已合并进 catalog-lock，不得再出现第二份工具清单。"""
        self.assertFalse((ROOT / "packaging/tools-lock.json").exists())


class PackTests(unittest.TestCase):
    def test_deterministic_package_and_tree_digest(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "source"
            root.mkdir()
            (root / "x").write_bytes(b"x")
            (root / "LICENSE").write_bytes(b"license")
            expected = "".join(
                f"{hashlib.sha256(data).hexdigest()}  {name}\n"
                for name, data in [("LICENSE", b"license"), ("x", b"x")]
            )
            self.assertEqual(tree_hash(root), hashlib.sha256(expected.encode()).hexdigest())
            first, second = Path(temp) / "first.zip", Path(temp) / "second.zip"
            pack(root, first)
            pack(root, second)
            self.assertEqual(first.read_bytes(), second.read_bytes())
            with zipfile.ZipFile(first) as bundle:
                self.assertEqual(bundle.namelist(), ["LICENSE", "x"])
            (root / "x").write_bytes(b"edited")
            self.assertNotEqual(tree_hash(root), hashlib.sha256(expected.encode()).hexdigest())


if __name__ == "__main__":
    unittest.main()
