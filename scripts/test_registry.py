import hashlib
import json
import re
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


class SkillPackageTests(unittest.TestCase):
    """每个 catalog 工具都要有可加载的 Skill 包；锁文件与磁盘内容一致。"""

    @staticmethod
    def _lock():
        return json.loads((ROOT / "packaging/skills-lock.json").read_text(encoding="utf-8"))["skills"]

    def test_catalog_tools_have_skill(self):
        cat = json.loads((ROOT / "packaging/catalog-lock.json").read_text(encoding="utf-8"))
        have = {s["name"] for s in self._lock()}
        missing = sorted(t["name"] for t in cat["tools"] if t["name"] not in have)
        self.assertEqual(missing, [], f"catalog 工具缺 Skill: {missing}")

    def test_skill_lock_unique(self):
        names = [s["name"] for s in self._lock()]
        self.assertEqual(len(names), len(set(names)), "skills-lock 有重复条目")

    def test_skill_dirs_match_lock(self):
        locked = {s["name"] for s in self._lock()}
        on_disk = {p.name for p in (ROOT / "skills").iterdir() if p.is_dir()}
        self.assertEqual(locked, on_disk, f"锁与目录不一致: {locked ^ on_disk}")

    def test_skill_frontmatter_and_license(self):
        for s in self._lock():
            name = s["name"]
            skill_md = ROOT / "skills" / name / "SKILL.md"
            self.assertTrue(skill_md.exists(), f"{name} 缺 SKILL.md")
            text = skill_md.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\n"), f"{name} 缺 frontmatter")
            head = text.split("---\n")[1]
            fields = dict(
                line.split(":", 1) for line in head.splitlines() if ":" in line
            )
            self.assertEqual(fields.get("name", "").strip(), name, f"{name} frontmatter name 不匹配")
            self.assertTrue(fields.get("description", "").strip(), f"{name} 缺 description")
            fm_license = fields.get("license", "").strip()
            if fm_license:
                self.assertEqual(fm_license, s["license"], f"{name} frontmatter license 与锁不一致")
            lic = ROOT / "skills" / name / "LICENSE"
            self.assertTrue(lic.exists(), f"{name} 缺 LICENSE")
            self.assertEqual(
                hashlib.sha256(lic.read_bytes()).hexdigest(),
                s["license_sha256"],
                f"{name} LICENSE 摘要与锁不一致",
            )

    def test_skill_references_links_exist(self):
        for s in self._lock():
            name = s["name"]
            skill_md = ROOT / "skills" / name / "SKILL.md"
            for rel in re.findall(r"\]\((references/[^)]+)\)", skill_md.read_text(encoding="utf-8")):
                self.assertTrue((ROOT / "skills" / name / rel).exists(), f"{name} 引用缺失: {rel}")


class SkillIndexTests(unittest.TestCase):
    """stable.json 必须发布 skills 索引；清单与包要满足客户端 registryCatalog 契约。"""

    RAW = "https://raw.githubusercontent.com/x0rz4/Artemis-registry/main/packaging/"

    def test_stable_publishes_skills(self):
        st = json.loads((ROOT / "channels/stable.json").read_text(encoding="utf-8"))
        ref = st.get("skills", {}).get("url", "")
        self.assertTrue(ref.startswith(self.RAW), "stable.skills 未指向本仓 packaging/")
        self.assertEqual(ref[len(self.RAW):], "skills.json", "stable.skills.url 必须是 skills.json")

    def test_skill_index_is_plain_manifest(self):
        """skills.json 是纯清单：复刻 skills-lock 的 version/skills，不含 zip/assets。"""
        cat = json.loads((ROOT / "packaging/skills.json").read_text(encoding="utf-8"))
        self.assertIn("version", cat)
        self.assertGreater(len(cat["skills"]), 0)
        for s in cat["skills"]:
            for key in ("name", "version", "license", "description", "changes", "license_sha256"):
                self.assertTrue(s.get(key), f"{s.get('name')} 缺 {key}")
            self.assertNotIn("assets", s, "skills.json 不应带 zip/assets")

    def test_skill_index_matches_lock(self):
        """skills.json 必须与 skills-lock.json 完全一致（无独立版本）。"""
        index = json.loads((ROOT / "packaging/skills.json").read_text(encoding="utf-8"))
        lock = json.loads((ROOT / "packaging/skills-lock.json").read_text(encoding="utf-8"))
        self.assertEqual(index, lock, "skills.json 与 skills-lock.json 不一致，重跑 scripts/gen_skill_index.py")


class McpCatalogTests(unittest.TestCase):
    # 与 Artemis 客户端内置常用预设重名（web/src/components/mcp-presets.tsx 的 name，
    # 对应 server/mcp_local_seeds.go 的 commonMCPPresetNames）。索引再发布会在
    # mcp_servers 里产生重复行，因此这里不允许出现。
    BUILTIN_PRESETS = {
        "playwright", "chrome-devtools", "burp", "fetch", "sequential-thinking",
        "memory", "filesystem", "context7", "fofa", "hexstrike", "quake", "censys", "zoomeye",
    }

    def test_mcp_ids_unique_and_complete(self):
        items = json.loads((ROOT / "packaging/mcp-lock.json").read_text(encoding="utf-8"))["items"]
        ids = [i["id"] for i in items]
        self.assertEqual(len(ids), len(set(ids)), "mcp-lock 有重复 id")
        for it in items:
            self.assertEqual(it["id"], it["name"], f"{it['id']} 的 id 与 name 不一致")
            self.assertTrue(it.get("title"), f"{it['id']} 缺 title")
            self.assertTrue(it.get("requires"), f"{it['id']} 缺 requires 说明")

    def test_mcp_does_not_duplicate_builtin_presets(self):
        """索引只发布系统未内置的 MCP；与常用预设重名即视为重复登记。"""
        items = json.loads((ROOT / "packaging/mcp-lock.json").read_text(encoding="utf-8"))["items"]
        dup = sorted({i["name"] for i in items} & self.BUILTIN_PRESETS)
        self.assertEqual(dup, [], f"mcp-lock 与系统内置预设重复: {dup}")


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
