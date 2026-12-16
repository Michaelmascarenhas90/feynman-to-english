"""Build a reproducible, skills-only plugin ZIP from an explicit file allowlist."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile
import xml.etree.ElementTree as ET

import yaml

if __package__:
    from .validate import ROOT, validate_progress, validate_skill
else:
    from validate import ROOT, validate_progress, validate_skill

# Deliberately do not glob: private or unexpected files must never enter a release.
PACKAGE_FILES = (
    'plugin.json', 'assets/icon.svg',
    'skills/feynman-to-english/SKILL.md',
    'skills/feynman-to-english/assets/progress.schema.json',
    'skills/feynman-to-english/assets/progress.template.json',
    'skills/feynman-to-english/references/persistence.md',
    'README.md', 'README.pt-BR.md', 'LICENSE', 'PRIVACY.md', 'SECURITY.md',
    'CONTRIBUTING.md', 'docs/openai-plugin.md', 'tests/conversation.md',
)


def package_contents(root=ROOT):
    root = Path(root).resolve()
    files = {}
    for name in PACKAGE_FILES:
        path = root / name
        if any(p.is_symlink() for p in (path, *path.parents)):
            raise ValueError(f'Symlinks are not allowed: {name}')
        files[name] = path.read_bytes()
    manifest = json.loads(files['plugin.json'])
    if manifest['$schema'] != 'https://agent-plugins.org/schemas/1.0.0/plugin.schema.json':
        raise ValueError('Unsupported plugin manifest schema')
    if manifest['name'] != 'feynman-to-english' or manifest['license'] != 'MIT':
        raise ValueError('Unexpected package identity or license')
    if not re.fullmatch(r'\d+\.\d+\.\d+', manifest['version']):
        raise ValueError('Expected a semantic release version')
    skill_dir = root / 'skills' / manifest['name']
    validate_skill(skill_dir)
    frontmatter = yaml.safe_load(files[f'skills/{manifest["name"]}/SKILL.md'].decode('utf-8').split('---', 2)[1])
    if frontmatter['metadata']['version'] != manifest['version']:
        raise ValueError('Plugin and skill versions differ')
    extension = manifest['extensions']['com.openai']
    if set(extension) - {'interface', 'publication'}:
        raise ValueError('This package must contain only skills and listing metadata')
    interface = extension['interface']
    for key, limit in {'displayName':30, 'shortDescription':30, 'longDescription':4000, 'developerName':80, 'category':80}.items():
        value = interface[key]
        if not isinstance(value, str) or not value.strip() or len(value) > limit:
            raise ValueError(f'Invalid listing field: {key}')
    prompts = interface['defaultPrompt']
    if not 1 <= len(prompts) <= 3 or any(not p.strip() or len(p) > 128 for p in prompts):
        raise ValueError('Invalid starter prompts')
    for key in ('composerIcon', 'logo'):
        if not interface[key].startswith('./') or interface[key][2:] not in files:
            raise ValueError(f'Missing packaged asset: {key}')
    icon = ET.fromstring(files['assets/icon.svg'])
    if icon.tag != '{http://www.w3.org/2000/svg}svg' or icon.get('viewBox') != '0 0 256 256':
        raise ValueError('Expected the square 256px SVG icon')
    template = json.loads(files[f'skills/{manifest["name"]}/assets/progress.template.json'])
    validate_progress(template)
    if (template['revision'] != 0 or template['updated_at'] is not None
            or template['last_session'] is not None or template['next_session'] is not None
            or template['learner']['interests']
            or template['learner']['native_language'] != 'pt-BR'
            or template['learner']['target_language'] != 'en-US'
            or template['learner']['preferences']['explanation_language'] != 'pt-BR'
            or any(v is not None for k, v in template['assessment'].items() if k != 'skills')
            or any(v is not None for v in template['assessment']['skills'].values())
            or any(template['learning_state'].values())):
        raise ValueError('Template must be a blank checkpoint')
    return manifest, files


def build_plugin(destination=None, root=ROOT):
    manifest, files = package_contents(root)
    destination = Path(destination) if destination else Path(root) / 'dist'
    destination.mkdir(parents=True, exist_ok=True)
    path = destination / f'{manifest["name"]}-chatgpt-{manifest["version"]}.zip'
    with zipfile.ZipFile(path, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
        for name, data in sorted(files.items()):
            entry = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data)
    with zipfile.ZipFile(path) as archive:
        if archive.testzip() is not None or set(archive.namelist()) != set(PACKAGE_FILES):
            raise ValueError('Invalid archive contents')
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    path.with_suffix('.zip.sha256').write_text(f'{digest}  {path.name}\n', encoding='utf-8')
    return path


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, help='Destination directory (default: dist/)')
    args = parser.parse_args()
    print(build_plugin(args.output_dir))
