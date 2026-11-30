"""CLI contract checks with synthetic data; never modify the user's memory."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


PROJECT = Path(__file__).resolve().parents[1]
SCRIPT = PROJECT / "scripts" / "kapi.py"


class KapiCliTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.manifest = {
            "schema_version": 1,
            "name": "test-persona",
            "version": "0.1",
            "load": {
                "persona": ["RULES.md", "SOUL.md", "IDENTITY.md", "USER.md", "VOICE.md"],
                "memory": ["canonical/stable-memory.md"],
                "context": ["context/session.json"],
            },
        }
        self.write_manifest()
        for filename in self.manifest["load"]["persona"]:
            (self.root / filename).write_text("# " + filename + "\nfixture persona\n", encoding="utf-8")
        (self.root / "context").mkdir()
        (self.root / "context/session.json").write_text(
            json.dumps({"relationship": {}, "conversation_continuity": {}}) + "\n",
            encoding="utf-8")
        (self.root / "sources").mkdir()
        self.events = self.root / "sources/events.jsonl"
        self.write_events([self.event()])

    def write_manifest(self):
        (self.root / "soul.json").write_text(json.dumps(self.manifest), encoding="utf-8")

    def event(self, **changes):
        event = {"id": "test-1", "date": "2026-11-11", "kind": "memory",
                 "summary": "SYNTHETIC_MEMORY_ALPHA", "source": "local"}
        event.update(changes)
        return event

    def write_events(self, events):
        self.events.write_text("".join(json.dumps(event) + "\n" for event in events), encoding="utf-8")

    def cli(self, *args, ok=True, root=True, script=SCRIPT, cwd=None):
        command = [sys.executable, "-X", "utf8", str(script)]
        if root:
            command += ["--root", str(self.root)]
        result = subprocess.run(command + list(args), cwd=cwd or self.root,
                                capture_output=True, text=True, encoding="utf-8")
        if ok:
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        return result

    def test_validate_before_first_compile(self):
        self.assertFalse((self.root / "canonical/stable-memory.md").exists())
        self.cli("validate")

    def test_compile_is_stable_and_excludes_maintenance(self):
        self.write_events([self.event(), self.event(id="test-2", kind="maintenance",
                                                   summary="SYNTHETIC_MAINTENANCE_ONLY")])
        self.cli("compile")
        canonical = self.root / "canonical/stable-memory.md"
        first = canonical.read_bytes()
        self.cli("compile")
        self.assertEqual(first, canonical.read_bytes())
        self.assertIn(b"SYNTHETIC_MEMORY_ALPHA", first)
        self.assertNotIn(b"SYNTHETIC_MAINTENANCE_ONLY", first)
        context = self.cli("context").stdout
        self.assertIn("SYNTHETIC_MEMORY_ALPHA", context)
        self.assertNotIn("SYNTHETIC_MAINTENANCE_ONLY", context)

    def test_context_sees_add_without_recompile(self):
        self.cli("compile")
        canonical = (self.root / "canonical/stable-memory.md").read_bytes()
        self.cli("add", "--kind", "memory", "--summary", "SYNTHETIC_MEMORY_BETA",
                 "--date", "2026-11-11", "--source", "local")
        self.assertIn("SYNTHETIC_MEMORY_BETA", self.cli("context").stdout)
        self.assertEqual(canonical, (self.root / "canonical/stable-memory.md").read_bytes())

    def test_duplicate_id_rejected(self):
        self.write_events([self.event(), self.event(summary="other")])
        self.cli("validate", ok=False)

    def test_invalid_date_rejected(self):
        for date in ["2026-02-30", "2026-1-1"]:
            with self.subTest(date=date):
                self.write_events([self.event(date=date)])
                self.cli("validate", ok=False)

    def test_empty_summary_rejected(self):
        self.write_events([self.event(summary="   ")])
        self.cli("validate", ok=False)

    def test_malformed_json_rejected(self):
        self.events.write_text("{broken json\n", encoding="utf-8")
        self.cli("validate", ok=False)

    def test_manifest_outside_root_rejected(self):
        self.manifest["load"]["persona"][0] = "../outside.md"
        self.write_manifest()
        self.cli("validate", ok=False)

    def test_default_root_uses_script_location_not_cwd(self):
        scripts = self.root / "scripts"
        scripts.mkdir()
        copied = scripts / "kapi.py"
        copied.write_bytes(SCRIPT.read_bytes())
        self.cli("context", root=False, script=copied, cwd=PROJECT.parent)


if __name__ == "__main__":
    unittest.main()
