import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class RepositoryTests(unittest.TestCase):
    def test_required_files(self):
        for path in ('README.md', 'ROADMAP.md', 'CONTRIBUTING.md', 'CHANGELOG.md', 'SECURITY.md', 'CODE_OF_CONDUCT.md', 'docs/licensing.md', 'docs/governance.md', 'VERSION'):
            with self.subTest(path=path):
                self.assertTrue((ROOT / path).is_file())
                self.assertTrue((ROOT / path).read_text(encoding='utf-8').strip())

    def test_version(self):
        version = (ROOT / 'VERSION').read_text().strip()
        self.assertRegex(version, r'^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$')
        self.assertIn(version, (ROOT / 'README.md').read_text(encoding='utf-8'))

    def test_readme_links(self):
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        for target in re.findall(r'\]\(([^)]+)\)', readme):
            if '://' not in target and not target.startswith('#'):
                self.assertTrue((ROOT / target.split('#')[0]).exists(), target)
