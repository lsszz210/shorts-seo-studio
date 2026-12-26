"""Consistency tests between code, plugin references, and manifests.

These guard the invariants a Claude directory review cares about: read-only tools, no code
inside the plugin bundle, no web links inside skill bodies, matching versions, and rule IDs
that exist in both the references and the code.
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

from tests.helpers import PLUGIN_DIR, TOOLS_DIR

RULE_RE = re.compile(r"\b([THDGC]-\d{2})\b")
ALLOWED_TOOLS = "Read, Grep, Glob, LS"
EXPECTED_RULES = {
    *[f"T-{i:02d}" for i in range(1, 10)],
    *[f"H-{i:02d}" for i in range(1, 6)],
    *[f"D-{i:02d}" for i in range(1, 7)],
    *[f"G-{i:02d}" for i in range(1, 7)],
    *[f"C-{i:02d}" for i in range(1, 7)],
}


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _frontmatter(text: str) -> str:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    return m.group(1) if m else ""


class PluginBundleTests(unittest.TestCase):
    def test_plugin_has_no_code_or_scripts(self):
        bad = []
        for path in PLUGIN_DIR.rglob("*"):
            if not path.is_file():
                continue
            if path.suffix.lower() in {".py", ".sh", ".js", ".ts", ".mjs", ".cjs", ".exe",
                                       ".bat", ".ps1", ".rb", ".go"}:
                bad.append(str(path))
            if path.is_symlink():
                bad.append(f"symlink {path}")
        self.assertEqual(bad, [])

    def test_plugin_files_within_size_limit(self):
        for path in PLUGIN_DIR.rglob("*"):
            if path.is_file() and path.suffix.lower() not in {".png", ".jpg", ".jpeg"}:
                self.assertLessEqual(path.stat().st_size, 256 * 1024, str(path))

    def test_no_web_links_in_skill_or_command_bodies(self):
        dirs = [PLUGIN_DIR / "skills", PLUGIN_DIR / "agents", PLUGIN_DIR / "rules"]
        hits = []
        for d in dirs:
            for path in d.rglob("*.md"):
                text = _read(path)
                if "http://" in text or "https://" in text:
                    hits.append(str(path))
        self.assertEqual(hits, [])

    def test_skills_request_read_only_tools(self):
        for path in (PLUGIN_DIR / "skills").rglob("SKILL.md"):
            fm = _frontmatter(_read(path))
            self.assertIn(f"allowed-tools: {ALLOWED_TOOLS}", fm, str(path))

    def test_no_commands_folder_for_antigravity_compatibility(self):
        # Antigravity strict validation warns on unused command files; skills cover them.
        self.assertFalse((PLUGIN_DIR / "commands").exists())

    def test_agent_requests_read_only_tools(self):
        path = PLUGIN_DIR / "agents" / "seo-reviewer.md"
        fm = _frontmatter(_read(path))
        self.assertIn("tools: [Read, Grep, Glob, LS]", fm)
        self.assertNotIn("Write", fm)
        self.assertNotIn("Bash", fm)

    def test_skill_frontmatter_has_name_and_description(self):
        for path in (PLUGIN_DIR / "skills").rglob("SKILL.md"):
            fm = _frontmatter(_read(path))
            self.assertRegex(fm, r"(?m)^name: [a-z0-9-]+$")
            self.assertRegex(fm, r"(?m)^description: .+")
            self.assertNotIn("description: |", fm)

    def test_plugin_manifest_fields(self):
        data = json.loads(_read(PLUGIN_DIR / ".claude-plugin" / "plugin.json"))
        self.assertEqual(data["name"], "shorts-seo-studio")
        self.assertEqual(data["license"], "MIT")
        self.assertTrue(data["description"])
        self.assertIn("icon", data)
        self.assertTrue((PLUGIN_DIR / data["icon"].removeprefix("./")).is_file())

    def test_versions_match_across_manifests_and_changelog(self):
        claude = json.loads(_read(PLUGIN_DIR / ".claude-plugin" / "plugin.json"))
        ag = json.loads(_read(PLUGIN_DIR / ".antigravity-plugin" / "plugin.json"))
        gem = json.loads(_read(PLUGIN_DIR / "gemini-extension.json"))
        self.assertEqual(claude["version"], "1.0.0")
        self.assertEqual(ag["version"], claude["version"])
        self.assertEqual(gem["version"], claude["version"])
        self.assertIn(f"## [1.0.0]", _read(PLUGIN_DIR / "CHANGELOG.md"))

    def test_antigravity_logo_exists(self):
        ag = json.loads(_read(PLUGIN_DIR / ".antigravity-plugin" / "plugin.json"))
        self.assertTrue((PLUGIN_DIR / ag["logo"]).is_file())

    def test_readme_word_count_at_least_40(self):
        text = _read(PLUGIN_DIR / "README.md")
        words = len(text.split())
        self.assertGreaterEqual(words, 40)

    def test_privacy_and_license_exist(self):
        self.assertTrue((PLUGIN_DIR / "PRIVACY.md").is_file())
        self.assertTrue((PLUGIN_DIR / "LICENSE").is_file())

    def test_marketplace_points_to_plugin_folder(self):
        data = json.loads(_read(TOOLS_DIR.parent / ".claude-plugin" / "marketplace.json"))
        self.assertEqual(data["plugins"][0]["source"], "./plugin")
        self.assertEqual(data["plugins"][0]["name"], "shorts-seo-studio")


class RuleConsistencyTests(unittest.TestCase):
    def _reference_text(self) -> str:
        return "\n".join(_read(p) for p in (PLUGIN_DIR / "skills").rglob("*.md"))

    def test_every_code_rule_id_is_documented(self):
        text = self._reference_text()
        documented = set(RULE_RE.findall(text))
        missing = sorted(EXPECTED_RULES - documented)
        self.assertEqual(missing, [])

    def test_no_unknown_rule_ids_in_references(self):
        documented = set(RULE_RE.findall(self._reference_text()))
        unknown = sorted(documented - EXPECTED_RULES)
        self.assertEqual(unknown, [])

    def test_limits_documented_in_platform_reference(self):
        text = _read(PLUGIN_DIR / "skills" / "shorts-pack" / "references" /
                     "platform-limits.md")
        for needle in ("100", "40", "5,000", "60", "500", "2,200", "Two to four", "five to eight"):
            self.assertIn(needle.lower(), text.lower(), needle)

    def test_scoring_weights_match_code(self):
        text = _read(PLUGIN_DIR / "skills" / "shorts-pack" / "references" / "scoring.md")
        for needle in ("Search fit — 25", "Hook — 25", "Clarity and trust — 20",
                       "Description and hashtags — 15", "Compliance — 15", "below 80"):
            self.assertIn(needle, text, needle)

    def test_meta_schema_keys_match_normalizer(self):
        from shortsseo.linter import normalize_meta

        text = _read(PLUGIN_DIR / "skills" / "shorts-batch" / "references" / "meta-schema.md")
        block = re.search(r"```json\n(.*?)\n```", text, re.S)
        self.assertIsNotNone(block)
        example = json.loads(block.group(1))
        normalized = normalize_meta(example)
        for key in normalized:
            self.assertIn(key, example, key)

    def test_claim_patterns_documented(self):
        text = _read(PLUGIN_DIR / "skills" / "shorts-pack" / "references" /
                     "claim-patterns.md")
        for needle in ("조회수", "무조건", "guaranteed", "쿠팡", "affiliate", "H-02"):
            self.assertIn(needle, text, needle)


if __name__ == "__main__":
    unittest.main()
