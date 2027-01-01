"""Run from any folder with Python 3. Add --sculta for the optional model checks."""
import argparse
import csv
import json
import math
from pathlib import Path
import re
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
EXAMPLES = ROOT / 'examples'
HELPER = ROOT / 'sp-modeller/scripts/intake.py'


def cli(*args):
    return subprocess.check_output([sys.executable, str(HELPER), *map(str, args)], text=True)


def cases():
    inputs = json.loads((HERE / 'test-cases/interiors.json').read_text())
    expected = json.loads((HERE / 'expected-results/interiors.json').read_text())
    assert inputs.keys() == expected.keys()
    for name, args in inputs.items():
        result = json.loads(cli(*args))
        assert all(result[k] == v for k, v in expected[name].items()), (name, result)
    print(len(inputs), 'interior and boundary checks passed')
    sample = EXAMPLES / 'kitchen-remodel/intake.json'
    data = json.loads(sample.read_text())
    with tempfile.TemporaryDirectory() as folder:
        form = Path(folder) / 'form.html'
        cli('form', sample, form)
        seed = form.read_text().split('id="initial" type="application/json">')[1].split('</script>')[0]
        assert json.loads(seed) == data
        for outputs in [[], ['Interior floor plan'], ['Kitchen layout'], ['Custom cabinetry'], data['outputs']]:
            path = Path(folder) / 'draft.json'
            path.write_text(json.dumps(dict(data, outputs=outputs)))
            groups = json.loads(cli('review', path))['by_status']
            active = {item['id'] for key, values in groups.items()
                      if key != 'Outside current scope' for item in values}
            assert 'planControl' in active and 'phases' in active
            assert ('aisles' in active) == ('Kitchen layout' in outputs)
            assert ('runs' in active) == ('Custom cabinetry' in outputs)
            assert ('roof' in active) == (not outputs)
            assert not groups.get('Confirmed')
    print('Form prefill and five interview routes passed')


def scene(code):
    args = ['sculta','eval','--strict','--no-fs','--scene','--critique','--json','-']
    data = json.loads(subprocess.check_output(args, input=code.encode(), timeout=30))
    assert all(p['watertight'] and p['consistent_winding'] for p in data['parts'].values())
    assert all(c['kind'] == 'FlushContact' for c in data['lint']['contacts'])
    return {k: [round(x*1000) for x in p['bbox_min'] + p['bbox_max']]
            for k, p in data['parts'].items()}


def models():
    kitchen = EXAMPLES / 'kitchen-remodel'
    existing = scene((kitchen / 'existing.sculta').read_text())
    option = scene((kitchen / 'option-b.sculta').read_text())
    assert len(existing) == 2 and len(option) == 10
    assert all(option[k] == v for k, v in existing.items())
    assert option['ENTRY_001'][1:5:3] == [1250,2150]
    edge = 82
    names = ['PANEL_001'] + ['BASE_%03d' % n for n in range(1,6)] + ['PANEL_002']
    for key, width in zip(names, [18,600,900,600,700,600,18]):
        assert option[key] == [edge,0,0,edge+width,650,1]
        edge += width
    island, drawer = option['ISLAND_001'], option['BASE_003']
    assert island == [1000,1600,0,2600,2400,1]
    assert drawer[0] < island[3] and drawer[3] > island[0]
    assert island[1] - drawer[4] - 500 == 450
    shed = scene((EXAMPLES / 'garden-shed/shed.sculta').read_text())
    inner_tip = round(975 + 1863 * math.sqrt(1 - (1650 / 1875)**2))
    assert shed['ROOF_001'] == [-150,-150,inner_tip,3150,5150,2850]
    assert shed['BASE_001'] == [0,0,-150,3000,5000,0]
    assert len(scene((EXAMPLES / 'detached-garage/cutaway.sculta').read_text())) == 9
    print('Existing plan, option B, shed and garage cutaway passed')


def garage(render):
    source = (EXAMPLES / 'detached-garage/garage.sculta').read_text()
    with (HERE / 'benchmarks/garage.csv').open() as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 33
    for r in rows:
        wall = int(r['wall'])
        q = json.loads(cli('fit','--span',r['depth'],'--occupied',wall,500,5100,2500,wall,'--target',500))
        assert q['gap_mm'] == int(r['suv_gap_mm'])
        assert (q['meets_minimum'] and int(r['aisle_mm']) >= 900) == (r['target'] == 'Pass')
        if render:
            code = source
            for key, column in [('buildingWidth','width'),('buildingDepth','depth'),
                                ('wallAllowance','wall'),('bayWidth','bay'),('pitch','pitch')]:
                value = float(r[column]) / (1 if key == 'pitch' else 1000)
                code, count = re.subn('^'+key+' = .*$', f'{key} = {value:.3f}', code, flags=re.M)
                assert count == 1
            parts = scene(code)
            assert len(parts) == 12 and parts['ROOF_001'][5] == int(r['ridge_mm'])
            assert parts['ZONE_002'][1] - parts['SUV_001'][4] == q['gap_mm']
            assert parts['SUV_001'][0] - parts['CAR_001'][3] == int(r['aisle_mm'])
    print(len(rows), 'garage cases passed', 'with Sculta' if render else 'using the helper')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O to enable checks.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sculta', action='store_true')
    args = parser.parse_args()
    cases()
    if args.sculta:
        models()
    garage(args.sculta)
