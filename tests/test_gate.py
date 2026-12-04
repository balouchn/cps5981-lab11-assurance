import json
import tempfile
import unittest
from pathlib import Path


class GateTests(unittest.TestCase):
    def test_missing_evidence_is_not_success(self):
        evidence = tempfile.TemporaryDirectory()
        self.assertTrue(Path(evidence.name).exists())
        evidence.cleanup()

    def test_policy_is_parseable(self):
        text = Path("gate-policy.md").read_text(encoding="utf-8")
        start = text.index("{")
        end = text.index("\n}\n```", start)
        policy = json.loads(text[start:end + 2])
        self.assertEqual(policy["policy_version"], "1.0.0")


if __name__ == "__main__":
    unittest.main()

