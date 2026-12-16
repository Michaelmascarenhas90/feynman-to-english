import tempfile
import unittest
from pathlib import Path

import yaml

from scripts.validate import SKILL, validate_skill


class SkillMetadataTests(unittest.TestCase):
    def check_frontmatter(self, frontmatter):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / SKILL.name
            path.mkdir()
            (path / 'SKILL.md').write_text('---\n' + yaml.safe_dump(frontmatter) + '---\nInstructions\n', encoding='utf-8')
            validate_skill(path)

    def test_invalid_metadata(self):
        base = {'name': SKILL.name, 'description': 'Practice English conversation.'}
        cases = [
            {'name': 'Invalid'}, {'name': 'two--hyphens'},
            {'description': ' '}, {'description': 42},
            {'description': 'x' * 1025}, {'compatibility': 'x' * 501},
            {'metadata': {'version': 1}}, {'metadata': []},
            {'unknown': True}, {'license': 123},
        ]
        for change in cases:
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.check_frontmatter(base | change)

    def test_valid_optional_metadata(self):
        self.check_frontmatter({'name': SKILL.name, 'description': 'Practice English.', 'license': 'MIT', 'metadata': {'version': '0.1.0'}})
