#!/usr/bin/env python3
"""Build portable README badges from docs/readme-badges.json (no network)."""
import argparse
import html
import json
from pathlib import Path
import re
import unicodedata
from urllib.parse import urlsplit

START = '<!-- readme-badges:start -->'
END = '<!-- readme-badges:end -->'


def width(text):
    return max(26, sum(11 if unicodedata.east_asian_width(c) in 'WF' else 7 for c in text) + 14)


def svg(item):
    label, message = item.get('label', ''), item['message']
    left = width(label) if label else 0
    right = width(message)
    color = item['color']
    title = html.escape((label + ': ' if label else '') + message)
    def text(value, x):
        return f'<text x="{x}" y="14" fill="#fff">{html.escape(value)}</text>'
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{left+right}" height="20" viewBox="0 0 {left+right} 20" role="img" aria-labelledby="title">', f'<title id="title">{title}</title>', '<linearGradient id="shine" x2="0" y2="100%"><stop stop-color="#fff" stop-opacity=".08"/><stop offset="1" stop-opacity=".04"/></linearGradient>', f'<clipPath id="round"><rect width="{left+right}" height="20" rx="3"/></clipPath>', '<g clip-path="url(#round)">']
    if left:
        parts.append(f'<rect width="{left}" height="20" fill="#343e36"/>')
    parts += [f'<rect x="{left}" width="{right}" height="20" fill="{color}"/>', f'<rect width="{left+right}" height="20" fill="url(#shine)"/>', '</g>', '<g text-anchor="middle" font-family="Verdana,Arial,\'PingFang SC\',\'Microsoft YaHei\',sans-serif" font-size="11">']
    if label:
        parts.append(text(label, left / 2))
    parts += [text(message, left + right / 2), '</g>', '</svg>']
    return '\n'.join(parts) + '\n'


def build(root, check=False):
    data = json.loads((root / 'docs/readme-badges.json').read_text())
    lines = [START, '<p align="center">']
    outputs = {}
    for item in data['badges']:
        if not re.fullmatch(r'[a-z][a-z0-9-]*', item['id']):
            raise ValueError('Invalid badge id')
        target = item['href']
        if urlsplit(target).scheme not in ('', 'https'):
            raise ValueError('Badge links must be HTTPS or repository-relative')
        if 'source_url' in item:
            if data['private']:
                raise ValueError('Private repositories must use local badge assets')
            source = item['source_url']
        else:
            if not re.fullmatch(r'#[0-9a-fA-F]{6}', item['color']):
                raise ValueError('Invalid badge color')
            source = 'docs/assets/badges/' + item['id'] + '.svg'
            outputs[root / source] = svg(item)
        lines.append(f'  <a href="{html.escape(target, quote=True)}"><img src="{html.escape(source, quote=True)}" alt="{html.escape(item["alt"], quote=True)}"></a>')
    lines += ['</p>', END]
    readme = root / 'README.md'
    old = readme.read_text()
    if old.count(START) != 1 or old.count(END) != 1:
        raise ValueError('README must contain exactly one badge block')
    outputs[readme] = old[:old.index(START)] + '\n'.join(lines) + old[old.index(END) + len(END):]
    changed = []
    for path, content in outputs.items():
        if not path.exists() or path.read_text() != content:
            changed.append(str(path.relative_to(root)))
            if not check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content)
    if check and changed:
        raise SystemExit('Rebuild README badges: ' + ', '.join(changed))
    print(('PASS' if check else 'Built') + ': README badge links and SVG assets')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Check without writing')
    args = parser.parse_args()
    build(Path(__file__).resolve().parents[1], args.check)
