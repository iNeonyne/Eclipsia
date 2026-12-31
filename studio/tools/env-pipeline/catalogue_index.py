#!/usr/bin/env python3
"""Generate studio/props/CATALOGUE.md from catalogue.json (sorted)."""
import collections
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2] / 'props'


def render(cat):
    entries = sorted(cat['entries'],
                       key=lambda x: (x['category'], x['subcategory'],
                                      x['id']))
    by_cat = collections.Counter(x['category'] for x in entries)
    by_status = collections.Counter(x['status'] for x in entries)
    lines = ['# Prop catalogue (generated, do not hand-edit)',
             '',
             'Source: `studio/props/catalogue.json` · taxonomy: '
             '`studio/props/taxonomy.json` · rules: '
             '`studio/PROPS-TAXONOMY.md`',
             '',
             f"**Entries: {len(entries)}** · " +
             ' · '.join(f'{k} {v}' for k, v in sorted(by_cat.items())),
             '',
             'Status: ' + ' · '.join(
                 f'{k} {v}' for k, v in sorted(by_status.items())) +
             ' · final art 0 until QC85+85 + owner verdict',
             '']
    cur = None
    for x in entries:
        if x['category'] != cur:
            cur = x['category']
            lines += [f'## {cur}', '',
                      '| Prop | Sub | Tier | Status | QC | Variants | Tags |',
                      '|---|---|---|---|---|---|---|']
        qc = x.get('qc')
        qcs = f"{qc['visual']}/{qc['style']}" if qc else '—'
        lines.append(
            f"| `{x['id']}` | {x['subcategory']} | {x['tier']} | "
            f"{x['status']} | {qcs} | {', '.join(x['variants'])} | "
            f"{', '.join(x['tags'])} |")
    lines.append('')
    return '\n'.join(lines)


if __name__ == '__main__':
    cat = json.loads((ROOT / 'catalogue.json').read_text())
    out = ROOT / 'CATALOGUE.md'
    out.write_text(render(cat))
    print(out)
