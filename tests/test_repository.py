import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NUM = r'(?:0|[1-9][0-9]*)'
IDENT = r'(?:0|[1-9][0-9]*|[0-9]*[A-Za-z-][0-9A-Za-z-]*)'
SEMVER = re.compile(rf'{NUM}\.{NUM}\.{NUM}(?:-{IDENT}(?:\.{IDENT})*)?(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?')
REQUIRED = (
    'README.md', 'ROADMAP.md', 'CONTRIBUTING.md', 'CHANGELOG.md',
    'SECURITY.md', 'CODE_OF_CONDUCT.md', 'VERSION', '.gitignore',
    '.editorconfig', 'docs/licensing.md', 'docs/governance.md',
    'docs/branch-protection.md', 'docs/decisions.md', 'docs/master-report.md',
    'LICENSES/README.md', '.github/workflows/ci.yml',
    '.github/pull_request_template.md', '.github/ISSUE_TEMPLATE/bug_report.md',
    '.github/ISSUE_TEMPLATE/feature_request.md', 'src/README.md',
    'hardware/README.md', 'examples/README.md', 'scripts/README.md',
    'assets/branding/README.md',
)


class RepositoryTests(unittest.TestCase):
    def test_required_files(self):
        for path in REQUIRED:
            with self.subTest(path=path):
                self.assertTrue((ROOT / path).is_file())
                self.assertTrue((ROOT / path).read_text(encoding='utf-8').strip())

    def test_semver(self):
        for version in ('0.1.0-dev', '1.0.0', '1.2.3-rc.1+build.01', '1.2.3-01a'):
            self.assertIsNotNone(SEMVER.fullmatch(version), version)
        for version in ('01.2.3', '1.2', '1.2.3-01', '1.2.3-', 'v1.2.3'):
            self.assertIsNone(SEMVER.fullmatch(version), version)

    def test_version_consistency(self):
        version = (ROOT / 'VERSION').read_text().strip()
        self.assertIsNotNone(SEMVER.fullmatch(version))
        for path in ('README.md', 'CHANGELOG.md', 'docs/governance.md', 'docs/master-report.md'):
            with self.subTest(path=path):
                self.assertIn(version, (ROOT / path).read_text(encoding='utf-8'))

    def test_document_links(self):
        for path in ROOT.rglob('*.md'):
            if any(part.startswith('.') and part != '.github' or part in {'build', 'dist', 'runs'} for part in path.relative_to(ROOT).parts):
                continue
            for target in re.findall(r'\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
                if '://' not in target and not target.startswith('#') and not target.startswith('mailto:'):
                    with self.subTest(path=path, target=target):
                        self.assertTrue((path.parent / target.split('#')[0]).exists())

    def test_workflow_baseline(self):
        workflow = (ROOT / '.github/workflows/ci.yml').read_text()
        self.assertIn('permissions:\n  contents: read\n', workflow)
        self.assertIn('persist-credentials: false', workflow)
        self.assertNotIn('pull_request_target:', workflow)
        actions = re.findall(r'^\s*- uses:\s*([^\s#]+)', workflow, re.MULTILINE)
        self.assertTrue(actions)
        for action in actions:
            self.assertRegex(action, r'^[^@]+@[0-9a-f]{40}$')
