import json
from pathlib import Path
import tempfile
import unittest

from scripts.build_claude_plugin import build_claude_plugin, expected_files, png_dimensions
from scripts.validate import ROOT


class ClaudePluginTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.output = Path(self.temp.name) / 'feynman-to-english'
        build_claude_plugin(destination=self.output)

    def test_tracked_bundle_matches_canonical_source(self):
        build_claude_plugin(check=True)
        files = expected_files()
        self.assertEqual(len(files), 9)
        self.assertNotIn('AGENTS.md', files)
        self.assertTrue(all(Path(name).suffix in ('.md', '.json', '.png') or name == 'LICENSE' for name in files))
        self.assertEqual(files['skills/feynman-to-english/SKILL.md'], (ROOT / 'skills/feynman-to-english/SKILL.md').read_bytes())
        manifest = json.loads(files['.claude-plugin/plugin.json'])
        self.assertEqual(manifest['name'], 'feynman-to-english')
        self.assertEqual(manifest['icon'], './.claude-plugin/icon.png')
        self.assertEqual(png_dimensions(files['.claude-plugin/icon.png']), (512, 512))

    def test_rejects_source_copy_drift(self):
        (self.output / 'skills/feynman-to-english/SKILL.md').write_text('stale instructions')
        with self.assertRaises(ValueError): build_claude_plugin(destination=self.output, check=True)

    def test_rejects_unexpected_script(self):
        (self.output / 'extra.py').write_text('print("unexpected")')
        with self.assertRaises(ValueError): build_claude_plugin(destination=self.output, check=True)
        with self.assertRaises(ValueError): build_claude_plugin(destination=self.output)

    def test_rejects_symlink(self):
        path = self.output / 'PRIVACY.md'
        path.unlink()
        path.symlink_to(ROOT / 'PRIVACY.md')
        with self.assertRaises(ValueError): build_claude_plugin(destination=self.output, check=True)

    def test_rejects_executable_file(self):
        (self.output / 'README.md').chmod(0o755)
        with self.assertRaises(ValueError): build_claude_plugin(destination=self.output, check=True)

    def test_rejects_png_with_trailing_archive(self):
        icon = expected_files()['.claude-plugin/icon.png']
        with self.assertRaises(ValueError): png_dimensions(icon + b'PK\x03\x04')

    def test_rejects_corrupted_png(self):
        icon = bytearray(expected_files()['.claude-plugin/icon.png'])
        icon[25] ^= 1
        with self.assertRaises(ValueError): png_dimensions(bytes(icon))
