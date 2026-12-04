"""Render the same Markdown on GitHub and the docs site; copy public downloads unchanged."""
import re
import subprocess
import sys
from pathlib import Path
from mkdocs.structure.files import File, Files

ROOT = Path(__file__).resolve().parent.parent

def on_pre_build(config):
    generator = ROOT / "scripts/generate-llms.py"
    subprocess.run([sys.executable, str(generator), "--check"], cwd=ROOT, check=True)


def on_files(files, config):
    paths = [ROOT / p for p in (
        'README.md', 'FAQ.md', 'llms.txt', 'llms-full.txt',
    )]
    for folder in ('docs', 'zh', 'proofs', 'site/assets'):
        paths.extend(sorted((ROOT / folder).rglob('*')))
    # Keep Material/search assets supplied by MkDocs before adding repository sources.
    rendered = Files(f for f in files if f.src_uri.startswith(('assets/', 'search/')))
    for path in paths:
        if path.is_symlink():
            raise ValueError('Documentation source must not be a symlink')
        if path.is_file():
            rendered.append(File.generated(config, path.relative_to(ROOT).as_posix(), abs_src_path=str(path)))
    for path in sorted((ROOT / 'site/static').glob('*')):
        if path.is_symlink():
            raise ValueError('Static source must not be a symlink')
        if path.is_file():
            rendered.append(File.generated(config, path.name, abs_src_path=str(path)))
    for name in (
        'ai-room/index.html', 'ai-room/index.js',
        'ai-room/owner/index.html', 'ai-room/owner/index.js',
        'ai-room/icons/claude.svg',
        'ai-room/icons/deepseek.svg',
        'ai-room/icons/doubao.png',
        'ai-room/icons/gemini.svg',
        'ai-room/icons/grok.png',
        'ai-room/icons/kimi.svg',
        'ai-room/icons/muse.svg',
        'ai-room/icons/openai.svg',
    ):
        path = ROOT / 'site' / name
        if path.is_symlink() or not path.is_file():
            raise ValueError(f'Invalid AI Room static asset: {name}')
        rendered.append(File.generated(config, name, abs_src_path=str(path)))
    return rendered


def on_page_markdown(markdown, page, config, files):
    if page.file.src_uri != 'FAQ.md':
        return markdown
    # Preserve the FAQ's original text and numbering in the rendered headings.
    return '# ' + re.sub(
        r'(?<=\n\n)\d+\. [^\n]+(?=\n\n|$)',
        lambda match: ('### ' if match[0].endswith('?') else '## ') + match[0],
        markdown,
    )
