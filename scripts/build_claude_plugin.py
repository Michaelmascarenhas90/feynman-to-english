"""Generate or check the text-only Claude directory submission folder."""
import argparse
import json
from pathlib import Path
import struct
import zlib

if __package__:
    from .build_plugin import package_contents
    from .validate import ROOT
else:
    from build_plugin import package_contents
    from validate import ROOT

PLUGIN = ROOT / 'plugins' / 'feynman-to-english'


def png_dimensions(data):
    if len(data) > 2_000_000 or data[:8] != b'\x89PNG\r\n\x1a\n':
        raise ValueError('Expected a PNG under 2 MB')
    offset, chunks, dimensions = 8, [], None
    while offset < len(data):
        size = struct.unpack('>I', data[offset:offset + 4])[0]
        kind = data[offset + 4:offset + 8]
        body = data[offset + 8:offset + 8 + size]
        end = offset + 12 + size
        crc = data[offset + 8 + size:end]
        if len(crc) != 4 or zlib.crc32(kind + body) != struct.unpack('>I', crc)[0]:
            raise ValueError('Invalid PNG checksum')
        # No metadata, embedded files, animation or trailing archive contents.
        if kind not in {b'IHDR', b'IDAT', b'IEND', b'bKGD'}:
            raise ValueError('Unexpected PNG chunk')
        if kind == b'IHDR':
            if chunks or size != 13:
                raise ValueError('Invalid PNG header')
            dimensions = struct.unpack('>II', body[:8])
        chunks.append(kind)
        offset = end
        if kind == b'IEND':
            if body or offset != len(data):
                raise ValueError('Trailing PNG data')
            break
    if not dimensions or b'IDAT' not in chunks or chunks[-1:] != [b'IEND']:
        raise ValueError('Incomplete PNG')
    width, height = dimensions
    if width != height or not 512 <= width <= 2048:
        raise ValueError('Icon must be square, 512–2048 px')
    return dimensions


def expected_files(root=ROOT):
    root = Path(root)
    manifest, source = package_contents(root)
    repo = manifest['repository']
    claude = {
        'name': manifest['name'],
        'displayName': 'Feynman to English',
        'version': manifest['version'],
        'description': 'Practice English through natural conversation, contextual correction and portable progress. Creator: Michael Mascarenhas. GitHub: https://github.com/Michaelmascarenhas90',
        'author': manifest['author'],
        'homepage': manifest['homepage'],
        'repository': repo,
        'license': manifest['license'],
        'keywords': manifest['keywords'],
        'icon': './.claude-plugin/icon.png',
        'documentationUrl': repo + '/tree/main/plugins/feynman-to-english',
        'supportUrl': repo + '/issues',
        'privacyPolicyUrl': repo + '/blob/main/PRIVACY.md',
    }
    files = {name: data for name, data in source.items() if name.startswith('skills/')}
    files.update({
        '.claude-plugin/plugin.json': (json.dumps(claude, ensure_ascii=False, indent=2) + '\n').encode('utf-8'),
        '.claude-plugin/icon.png': (root / 'assets/icon.png').read_bytes(),
        'README.md': (root / 'packaging/claude/README.md').read_bytes(),
        'LICENSE': source['LICENSE'],
        'PRIVACY.md': source['PRIVACY.md'],
    })
    png_dimensions(files['.claude-plugin/icon.png'])
    text_size = 0
    for name, data in files.items():
        if name.endswith('.png'):
            continue
        text = data.decode('utf-8')
        if '\x00' in text or text.startswith('#!'):
            raise ValueError(f'Unsupported text content: {name}')
        text_size += len(data)
    if text_size > 500 * 1024:
        raise ValueError('Plugin text exceeds 500 KiB')
    return files


def build_claude_plugin(root=ROOT, destination=None, check=False):
    root = Path(root)
    destination = Path(destination) if destination else root / 'plugins/feynman-to-english'
    files = expected_files(root)
    if destination.is_symlink():
        raise ValueError('Plugin destination must not be a symlink')
    actual = set()
    if destination.exists():
        for path in destination.rglob('*'):
            if path.is_symlink():
                raise ValueError(f'Symlink in plugin: {path.name}')
            if path.is_file():
                actual.add(path.relative_to(destination).as_posix())
    unexpected = actual - set(files)
    if unexpected:
        raise ValueError(f'Unexpected plugin files: {sorted(unexpected)}')
    if check:
        if actual != set(files) or any((destination / n).read_bytes() != data for n, data in files.items()):
            raise ValueError('Claude bundle is stale; run python scripts/build_claude_plugin.py')
        if any((destination / n).stat().st_mode & 0o111 for n in files):
            raise ValueError('Plugin files must not be executable')
    else:
        for name, data in files.items():
            path = destination / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            path.chmod(0o644)
    return destination


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Check tracked bundle matches canonical source')
    args = parser.parse_args()
    print(build_claude_plugin(check=args.check))
