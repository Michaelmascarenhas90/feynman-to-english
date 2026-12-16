import json
from pathlib import Path
import shutil
import tempfile
import unittest
import zipfile

from scripts.build_plugin import PACKAGE_FILES, build_plugin
from scripts.validate import ROOT


class PluginPackageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / 'source'
        for name in PACKAGE_FILES:
            target = self.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, target)
        self.output = Path(self.temp.name) / 'output'

    def test_package_is_reproducible_and_excludes_private_files(self):
        (self.root / 'progress.json').write_text('{"synthetic_secret":"DO_NOT_SHIP"}')
        (self.root / 'skills/feynman-to-english/assets/student.json').write_text('DO_NOT_SHIP')
        first = build_plugin(self.output, self.root)
        original = first.read_bytes()
        second = build_plugin(self.output, self.root)
        self.assertEqual(original, second.read_bytes())
        with zipfile.ZipFile(second) as archive:
            self.assertEqual(set(PACKAGE_FILES), set(archive.namelist()))
            self.assertEqual(archive.read('skills/feynman-to-english/SKILL.md'), (ROOT / 'skills/feynman-to-english/SKILL.md').read_bytes())
            self.assertIn('plugin.json', archive.namelist())
            self.assertNotIn(b'DO_NOT_SHIP', b''.join(archive.read(n) for n in archive.namelist()))

    def test_rejects_symlink(self):
        path = self.root / 'assets/icon.svg'
        path.unlink()
        path.symlink_to(ROOT / 'assets/icon.svg')
        with self.assertRaises(ValueError): build_plugin(self.output, self.root)

    def test_rejects_symlinked_directory(self):
        shutil.rmtree(self.root / 'assets')
        (self.root / 'assets').symlink_to(ROOT / 'assets', target_is_directory=True)
        with self.assertRaises(ValueError): build_plugin(self.output, self.root)

    def test_rejects_nonblank_template(self):
        path = self.root / 'skills/feynman-to-english/assets/progress.template.json'
        data = json.loads(path.read_text())
        data['learner']['interests'] = ['synthetic private interest']
        path.write_text(json.dumps(data))
        with self.assertRaises(ValueError): build_plugin(self.output, self.root)

    def test_rejects_mismatched_version(self):
        path = self.root / 'plugin.json'
        data = json.loads(path.read_text())
        data['version'] = '0.2.0'
        path.write_text(json.dumps(data))
        with self.assertRaises(ValueError): build_plugin(self.output, self.root)

    def test_rejects_missing_referenced_icon(self):
        path = self.root / 'plugin.json'
        data = json.loads(path.read_text())
        data['extensions']['com.openai']['interface']['logo'] = './assets/missing.svg'
        path.write_text(json.dumps(data))
        with self.assertRaises(ValueError): build_plugin(self.output, self.root)
