"""Offline checks for the institutional repository. Run from its root."""
import re
import subprocess
import sys
from pathlib import Path
from xml.etree import ElementTree

files = [Path(s) for s in subprocess.check_output(['git', 'ls-files', '-z']).decode().split('\0') if s]


def check(ok, path):
    if not ok:
        raise SystemExit(f'Check failed: {path}')


def security(p, text):
    check('review' not in p.parts and not p.name.startswith('.env'), p)
    check(not re.search(r'-----BEGIN [A-Z ]*PRIVATE KEY-----|gh[pousr]_[a-zA-Z0-9]{36}|github_pat_[a-zA-Z0-9_]{50,}|/Users/[\w.-]+/', text), p)
    if p.suffix == '.svg':
        for node in ElementTree.fromstring(text).iter():
            check(node.tag.split('}')[-1] in {'svg', 'path', 'g', 'circle', 'title', 'text', 'rect'}, p)
            for key, value in node.attrib.items():
                check(not key.lower().startswith('on') and not key.endswith('href') and 'url(' not in value.lower(), p)
    if p.suffix == '.yml':
        check('pull_request_target' not in text and 'write-all' not in text, p)
        for ref in re.findall(r'uses:\s*(\S+)', text):
            check(re.fullmatch(r'actions/checkout@[a-f0-9]{40}', ref), p)


def quality(p, text):
    check(text.strip() and chr(174) not in text, p)
    if p.suffix == '.md':
        for link in re.findall(r'\]\(([^)]+)\)', text):
            if not link.startswith(('https://', '#')):
                target = (p.parent / link.split('#')[0]).resolve()
                check(target.is_relative_to(Path.cwd()) and target.exists(), f'{p}: {link}')
        if p.parent.name == 'profile':
            check(text.count('| ![](') == 10 and text.count('<!-- catalog:') == 2, p)


if __name__ == '__main__':
    run = {'quality': quality, 'security': security}[sys.argv[1]]
    for path in files:
        check(not path.is_symlink(), path)
        run(path, path.read_text())
    check(len(list(Path('templates/categories').glob('*.md'))) == 10, 'templates')
    print(f'{run.__name__}: {len(files)} files')