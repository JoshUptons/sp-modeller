"""Prepare or review a local Sculta intake. Standard library only."""
from pathlib import Path
import argparse
import json
import re

HTML = (Path(__file__).resolve().parents[1] / 'assets/intake.html').read_text(encoding='utf-8')
SCHEMA = json.loads(re.search(r'<script id="schema" type="application/json">(.*?)</script>', HTML, re.S)[1])
FIELDS = {f[0]: f[1:] for _, section in SCHEMA['sections'] for f in section}


def read(path):
    d = json.loads(path.read_text(encoding='utf-8-sig'))
    if not isinstance(d, dict) or d.get('version') != 1 or d.get('route') not in SCHEMA['routes']:
        raise ValueError('Expected version 1 and a known project route.')
    if not isinstance(d.get('outputs'), list) or any(o not in SCHEMA['outputs'] for o in d['outputs']):
        raise ValueError('Check the outputs list against fields.')
    if not isinstance(d.get('answers'), dict):
        raise ValueError('Answers must be keyed by field ID.')
    for key, r in d['answers'].items():
        if key not in FIELDS or not isinstance(r, dict) or r.get('status') not in SCHEMA['statuses']:
            raise ValueError(f'Unknown field or status for {key}.')
        if any(not isinstance(r.get(k), str) for k in ('value', 'source')):
            raise ValueError(f'{key} needs value and source strings.')
    return d


def review(d):
    existing = d['route'] in ('Remodel','As-built')
    options = d['route'] in ('Remodel','Design options')
    mass, arch, detail, visual, drawings, quantity, cost, kitchen, cabinet, interior = [o in d['outputs'] for o in SCHEMA['outputs']]
    active = dict(kitchen=kitchen, cabinet=cabinet, envelope=mass or not (kitchen or cabinet or interior),
                  existing=existing, options=options, architecture=any((arch,detail,visual,drawings,quantity,cost,kitchen,cabinet,interior)),
                  detail=detail or quantity or cost, visual=visual, drawings=drawings, quantity=quantity or cost, cost=cost)
    groups = {}
    for key, field in FIELDS.items():
        r = d['answers'].get(key, dict(value='', source='', status='Open'))
        state = r['status']
        if len(field) > 2 and not active[field[2]]:
            if not r['value'] and state == 'Open':
                continue
            state = 'Outside current scope'
        elif state == 'Confirmed' and not (r['value'].strip() and r['source'].strip()):
            state = 'Needs value and source'
        groups.setdefault(state, []).append(dict(id=key, question=field[0], **r))
    return dict(route=d['route'], outputs=d['outputs'], by_status=groups)


def fit(span, occupied, target):
    """Signed gap for a single non-overlapping chain of millimetre lengths."""
    used = sum(occupied)
    gap = span - used
    margin = gap - target
    return dict(gap_mm=gap, minimum_span_mm=used + target, margin_mm=margin,
                meets_minimum=margin >= 0)


def run_fit(samples, widths, ends):
    """Common horizontal interval of a straight, unanchored run in mm."""
    if any(left >= right for left, right in samples) or min(widths) <= 0 or min(ends) < 0:
        raise ValueError('Check ordered offsets, positive module widths and nonnegative end minima.')
    left = max(x for x, _ in samples)
    right = min(y for _, y in samples)
    start = left + ends[0]
    latest = right - ends[1] - sum(widths)
    return dict(common_span_mm=right-left, fixed_width_mm=sum(widths),
                margin_mm=latest-start, meets_minimum=start <= latest,
                start_range_mm=[start, latest] if start <= latest else None)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    modes = p.add_subparsers(dest='mode', required=True)
    for name in ('fields', 'blank', 'form', 'review'):
        cmd = modes.add_parser(name)
        if name in ('form', 'review'):
            cmd.add_argument('input', type=Path)
        if name == 'form':
            cmd.add_argument('output', type=Path)
    check = modes.add_parser('fit', help='Check one static clearance in whole millimetres.')
    check.add_argument('--span', type=int, required=True)
    check.add_argument('--occupied', type=int, nargs='+', required=True)
    check.add_argument('--target', type=int, required=True)
    run = modes.add_parser('run-fit', help='Straight cabinet run in whole mm from one datum.')
    run.add_argument('--sample', action='append', nargs=2, type=int, required=True, metavar=('LEFT','RIGHT'))
    run.add_argument('--widths', nargs='+', type=int, required=True)
    run.add_argument('--ends', nargs=2, type=int, required=True, metavar=('LEFT_MIN','RIGHT_MIN'))
    args = p.parse_args()
    if args.mode == 'run-fit':
        try:
            result = run_fit(args.sample, args.widths, args.ends)
        except ValueError as exc:
            p.error(str(exc))
    elif args.mode == 'fit':
        if args.span <= 0 or min(args.occupied + [args.target]) < 0:
            p.error('Use a positive span and nonnegative occupied lengths and target in mm.')
        result = fit(args.span, args.occupied, args.target)
    elif args.mode == 'fields':
        result = SCHEMA
    elif args.mode == 'blank':
        result = dict(version=1, route='Undecided', outputs=[],
                      answers={k:dict(value='',status='Open',source='') for k in FIELDS})
    else:
        try:
            d = read(args.input)
        except (ValueError, OSError) as exc:
            p.error(str(exc))
        if args.mode == 'review':
            result = review(d)
        else:
            if args.output.suffix.lower() != '.html':
                p.error('Choose a new .html file.')
            safe = json.dumps(d, ensure_ascii=True).replace('<', r'\u003c')
            target = '<script id="initial" type="application/json">'
            assert HTML.count(target+'{}</script>') == 1
            with args.output.open('x', encoding='utf-8') as f:
                f.write(HTML.replace(target+'{}</script>', target+safe+'</script>'))
            print(args.output)
            return
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
