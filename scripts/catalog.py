"""Build bilingual project lists from anonymous GitHub metadata, never private data."""
import json
import re
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
ORG = 'thegoodcoder-labs'
START, END = '<!-- catalog:start -->', '<!-- catalog:end -->'


def projects(fetch):
    names = set()
    for page in range(1, 101):
        rows = fetch(page)
        if not isinstance(rows, list):
            raise ValueError('Unexpected GitHub response')
        for row in rows:
            name = row['name']
            if (row['owner']['login'].lower() == ORG and row['visibility'] == 'public'
                    and not row['private'] and not row['fork'] and not row['archived']
                    and not row['disabled'] and row['size'] > 0
                    and re.fullmatch('tgc-[a-z0-9]+(-[a-z0-9]+)*', name)
                    and 'thegoodcoder-labs' in row.get('topics', [])
                    and (row.get('license') or {}).get('spdx_id') not in (None, '', 'NOASSERTION')):
                names.add(name)
        if len(rows) < 100:
            return sorted(names)
    raise ValueError('Pagination limit reached; refusing partial catalog')


def fetch(page):
    url = f'https://api.github.com/orgs/{ORG}/repos?type=public&sort=full_name&direction=asc&per_page=100&page={page}'
    with urlopen(url, timeout=25) as response:
        return json.load(response)


def update(text, names, pt):
    if text.count(START) != 1 or text.count(END) != 1:
        raise ValueError('Missing or duplicate catalog boundary')
    before, tail = text.split(START)
    _, after = tail.split(END)
    body = '\n'.join(f'- [{n}](https://github.com/{ORG}/{n})' for n in names)
    empty = 'Nenhum projeto elegível no catálogo por enquanto.' if pt else 'No eligible projects in the catalog yet.'
    return before + START + '\n\n' + (body or empty) + '\n\n' + END + after


if __name__ == '__main__':
    names = projects(fetch)
    paths = [ROOT / 'profile' / f'README{lang}.md' for lang in ('', '.pt-BR')]
    outputs = [update(p.read_text(), names, i == 1) for i, p in enumerate(paths)]
    for p, result in zip(paths, outputs):
        p.write_text(result)
    print(f'{len(names)} eligible public projects')