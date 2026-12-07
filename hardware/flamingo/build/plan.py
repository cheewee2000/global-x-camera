#!/usr/bin/env python3
"""Global X camera, Flamingo board: turns the upstream ESP32-P4 beta circuit into Flamingo tool calls.

Inputs, all beside this file:
  circuit/*.json  upstream circuit files (bigjosh/global-x-camera, branch ccr-2fc483d6-bkdh6g, commit 63b409fd)
  kpads.json      every pad position on the upstream routed board (from its gxb.kicad_pcb), front view, y down
  mpn.json        JLCPCB library lookups by manufacturer part number
  pads.json       pad lists of the LCSC footprints, as Flamingo's parts_get reports them
Output: calls.json (tool calls for the Flamingo server). `plan.py inject` then adds the hand-soldered footprints
Flamingo has no library part for (CUSTOM below) to the saved board file; reopen the board afterwards.

STALE since 2026-12-04: the board file is now edited directly in Flamingo (second thumbwheel on the back in place of the
slider, shutter switch beside the wheels, regulator and latch parts moved; see ../NOTES.md). The positions below are the first placement only.
`plan.py check <board>` still lists parts that sit too close. Rebuild (starts the board again from nothing: every
edit made in Flamingo is lost, and `inject` puts the custom parts back where they first were):
  python3 plan.py rebuild && node fl.mjs calls.json && python3 plan.py inject ../global-x.flamingo
then reopen the board in Flamingo (open_board). fl.mjs sends calls.json to the Flamingo server (FLAMINGO_URL).
Coordinates here are the upstream front view (x right, y down from the top-left
corner); Flamingo's y is up, so y_flamingo = H - y.
"""
import json, glob, math, os, sys
D = os.path.dirname(os.path.abspath(__file__))
W, H = 85.6, 53.98
L = lambda f: json.load(open(os.path.join(D, f)))
kp, mpn = L('kpads.json'), L('mpn.json')

# LCSC ids that differ from the automatic "most stock for this MPN" pick, or replace an upstream part.
LCSC = {'U303': 'C69446',     # TLV70012DDCR, TI
        'Q101': 'C183004',    # SI2333DDS-T1-GE3, Vishay (not the clone)
        'L101': 'C269773',    # DFE201610E-R47M=P2, Murata
        'U601': 'C5366550',   # RV-3032-C7 ...-QA: the -QC upstream names is out of stock
        'U201': 'C9900231729',  # Waveshare ESP32-P4-Module footprint; bought from Waveshare, hand soldered
        'D501': 'C5355463'}   # Amicc A-SP1513R6GHB1C-A01-2A reverse-mount RGB: the SunLED part is out of stock
SKIP = {'RV501', 'RV502', 'SW101', 'AE701', 'R701', 'J101', 'J102', 'J103', 'J104', 'J201'}  # replaced below

def padmap(ref, pad):
    """Upstream pad name -> pad numbers of the LCSC footprint."""
    if ref == 'J301':   # upstream numbers pads as the camera plug's pins (odd row, even row); LCSC goes round
        if pad == 'MP': return ['31', '32', '33', '34']
        n = int(pad); k = (n - 1) // 2
        return [str(16 + k)] if n % 2 else [str(15 - k)]
    if ref == 'J401' and pad == 'SH': return ['11']
    if ref == 'D501':   # Amicc datasheet p.9: 1 common anode, 2 blue, 3 green, 4 red
        return [{'2': '1', '1': '4', '4': '3', '3': '2'}[pad]]
    return [pad]

parts, nets = [], {}
for f in sorted(glob.glob(os.path.join(D, 'circuit/*.json'))):
    for p in json.load(open(f))['parts']:
        ref = p['ref']
        if ref in SKIP or ref.startswith('TP') or p.get('fit') is False: continue
        lcsc = LCSC.get(ref) or (mpn.get(p.get('mpn') or '') or {}).get('lcsc')
        assert lcsc, ref
        value = {'U201': 'ESP32-P4-Module', 'D501': 'A-SP1513R6GHB1C-A01-2A', 'J301': 'BM28B0.6-30DS/2-0.35V(51)',
                 'U601': 'RV-3032-C7'}.get(ref, p['value'])
        parts.append(dict(ref=ref, lcsc=lcsc, value=value, role=(p.get('description') or '')[:90], kref=ref))
        for pin in p['pins']:
            if pin['net']:
                nets.setdefault(pin['net'], []).extend(f'{ref}.{n}' for n in padmap(ref, pin['pad']))

# Parts this board changes or adds.
parts += [
    dict(ref='RV501', lcsc='C470766', value='RK10J11R0A0H', role='ASA dial: 10k thumbwheel, read in 4 zones; detent is in the enclosure', at=(77.6, 7.9, 0)),
    dict(ref='RV502', lcsc='C370980', value='RS30111A602N', role='Exposure slider: 10k linear, 30 mm travel', at=(35.0, 4.6, 0)),
    dict(ref='L701', lcsc='C77110', value='6.8nH', role='Antenna series match (Walsin datasheet p.3)', kref='R701'),
    dict(ref='AE701', lcsc='C127629', value='RFANT3216120A5T', role='2.4 GHz chip antenna, replaces the printed antenna', at=(33.0, 50.2, 0)),
]
for net, pins in {'3V3': ['RV501.1', 'RV502.1'], 'GND': ['RV501.3', 'RV501.6', 'RV502.3', 'RV502.4', 'RV502.5'],
                  'DIAL_ASA': ['RV501.2'], 'DIAL_EXP': ['RV502.2'],
                  'RF_OUT': ['L701.1'], 'ANT_FEED': ['L701.2', 'AE701.1']}.items():
    nets.setdefault(net, []).extend(pins)

# Footprints with no LCSC part, written straight into the board file. Origin (x, y down), side, then pads as
# (number, local x, local y up, w, h, shape, net).
CELL = (2.1, 14.88, 26.2, 51.38)   # Grepow GRP292434 pack, 24.1 x 36.5 mm, lying on the parts side of the whole board
SMD = lambda ref, x, y, w, net, role: (ref, x, y, 'top', '', role, [('1', 0, 0, w, w, 'rect', net)])
CUSTOM = [
    # Omron D2MQ lying flat, lever over the top edge: upstream's OMRON_D2MQ-4L-105-1_Flat footprint
    ('SW101', 7.0, 0.0, 'top', 'D2MQ-4L-1', 'Shutter switch, flat, hand soldered: trim terminals to 2.2 mm and joggle down',
     [('1', 2.5, -9.2, 1.6, 2.6, 'rect', 'SHUTTER_COM'), ('2', 0, -9.2, 1.6, 2.6, 'rect', 'SHUTTER_NO'),
      ('3', -2.5, -9.2, 1.6, 2.6, 'rect', 'SHUTTER_NC')]),
    SMD('J101', 40.1, 45.4, 3.0, 'VCELL', 'Cell + wire pad'), SMD('J102', 36.1, 45.4, 3.0, 'GND', 'Cell - wire pad'),
    SMD('J103', 52.0, 47.5, 2.5, 'VCELL', 'Charge + wire pad'), SMD('J104', 56.0, 47.5, 2.5, 'GND', 'Charge - wire pad'),
    # programming and charging contacts on the back, where upstream has them (its adapter fits): x mirrors on the back
    ('J201', 16.45, 46.6, 'bottom', '', 'Programming/charging contact row for the magnetic adapter',
     [(n, -(x - 16.45), -(y - 46.6), 1.6, 1.6, 'circle', net) for n, x, y, net in (
         ('1', 18.65, 47.7, 'GND'), ('2', 14.25, 45.5, '3V3'), ('3', 16.45, 47.7, 'UART_TX'),
         ('4', 16.45, 45.5, 'UART_RX'), ('5', 14.25, 47.7, 'BOOT'), ('6', 18.65, 45.5, 'CONTACT_BAT'))]),
    # antenna tuning: unfitted shunt positions either side of the series part
    ('C701', 31.23, 43.98, 'top', 'DNP', 'Antenna match shunt, not fitted',
     [('1', -0.48, 0, 0.56, 0.62, 'rect', 'RF_OUT'), ('2', 0.48, 0, 0.56, 0.62, 'rect', 'GND')]),
    ('C702', 30.27, 46.82, 'top', 'DNP', 'Antenna match shunt, not fitted',
     [('1', 0.48, 0, 0.56, 0.62, 'rect', 'ANT_FEED'), ('2', -0.48, 0, 0.56, 0.62, 'rect', 'GND')]),
]

def inject(path):
    b = json.load(open(path))
    # The camera connector's own pads are 0.17 mm apart (0.35 mm pitch); JLCPCB's 4-layer floor is 0.09 mm.
    b['netClasses'][0]['clearance'] = 0.15
    b['components'] = [c for c in b['components'] if c['refdes'] not in {c[0] for c in CUSTOM}]
    for ref, x, y, side, value, role, pads in CUSTOM:
        xs = [p[1] + s * p[3] / 2 for p in pads for s in (-1, 1)]; ys = [p[2] + s * p[4] / 2 for p in pads for s in (-1, 1)]
        x0, x1, y0, y1 = min(xs) - 0.25, max(xs) + 0.25, min(ys) - 0.25, max(ys) + 0.25
        if ref == 'SW101': x0, x1, y1 = -4.35, 4.35, 0.0          # the switch body, up to the board edge
        b['components'].append(dict(
            refdes=ref, lcsc='', at=dict(x=x, y=round(H - y, 3)), rotation=0, side=side,
            fields=dict(value=value or 'DNP', package='custom', description=role, role=role),
            footprint=dict(name=ref + '-custom', lcsc='', silk=[],
                           courtyard=[[dict(x=x0, y=y0), dict(x=x1, y=y0), dict(x=x1, y=y1), dict(x=x0, y=y1)]],
                           pads=[dict(number=n, shape=sh, at=dict(x=round(px, 3), y=round(py, 3)), rotation=0,
                                      size=dict(w=w, h=h), layer='top', paste=False) for n, px, py, w, h, sh, _ in pads])))
        for n, *_, net in pads:
            e = next((q for q in b['nets'] if q['name'] == net), None)
            if e is None: e = dict(name=net, **{'class': 'default'}, pins=[]); b['nets'].append(e)
            if f'{ref}.{n}' not in e['pins']: e['pins'].append(f'{ref}.{n}')
    json.dump(b, open(path, 'w'), indent=1)
    print('injected', [c[0] for c in CUSTOM])

def check(path, gap=0.15):
    """Flamingo's DRC has no part-to-part check: list same-side parts whose pad boxes come within `gap`."""
    b = json.load(open(path)); boxes = []
    for c in b['components']:
        pts = []
        for p in c['footprint']['pads']:
            w, h = (p['size']['h'], p['size']['w']) if p['rotation'] % 180 else (p['size']['w'], p['size']['h'])
            for sx in (-1, 1):
                for sy in (-1, 1):
                    lx, ly = p['at']['x'] + sx * w / 2, p['at']['y'] + sy * h / 2
                    x, y = rot((-lx if c['side'] == 'bottom' else lx, ly), c['rotation'])
                    pts.append((c['at']['x'] + x, c['at']['y'] + y))
        xs, ys = zip(*pts); boxes.append((c['refdes'], c['side'], min(xs), min(ys), max(xs), max(ys)))
    x0, y0, x1, y1 = CELL; boxes.append(('CELL', 'top', x0, H - y1, x1, H - y0))
    hits = [(a[0], b_[0]) for i, a in enumerate(boxes) for b_ in boxes[i + 1:] if a[1] == b_[1]
            and a[2] < b_[4] + gap and b_[2] < a[4] + gap and a[3] < b_[5] + gap and b_[3] < a[5] + gap]
    print('parts closer than', gap, 'mm:', hits or 'none')

# Where a part moves from its upstream place: new centre (x, y down) and rotation (upstream convention).
REG = ['R111', 'C106', 'C202', 'R107', 'L101', 'C104', 'C105', 'U101', 'R108', 'R109', 'R110']
MOVE = {r: (kp[r]['at'][0] - 1.5, kp[r]['at'][1], kp[r]['at'][2]) for r in REG}   # clear of the ASA wheel
MOVE.update({  # latch, beside the shutter switch and above the cell
    'R102': (13.6, 10.6, 0), 'R104': (5.1, 12.4, 90), 'C103': (9.6, 12.4, 0), 'R101': (15.6, 13.2, 270),
    'Q101': (18.2, 13.0, 0), 'C101': (16.6, 10.6, 180), 'C102': (19.4, 10.6, 0), 'R103': (21.4, 12.0, 270),
    'Q102': (23.8, 12.6, 90), 'R105': (26.2, 12.6, 90),
    'D501': (32.0, 12.4, 0), 'R501': (35.0, 11.6, 0), 'R502': (35.0, 13.2, 0), 'R503': (29.0, 13.2, 180)})

def rot(v, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return (v[0] * c - v[1] * s, v[0] * s + v[1] * c)

def fit(p, pads):
    """Flamingo x, y, rotation that put the LCSC footprint's pads where upstream's pads are (after any move)."""
    k = kp[p['kref']]
    ox, oy, orot = k['at']
    tgt = {}
    for name, pts in k['pads'].items():
        if len(pts) != 1: continue
        for n in padmap(p['kref'] if p['ref'] != 'L701' else 'R701', name):
            x, y = pts[0][0], H - pts[0][1]
            if p['ref'] in MOVE:
                nx, ny, nrot = MOVE[p['ref']]
                dx, dy = rot((x - ox, y - (H - oy)), nrot - orot)
                x, y = nx + dx, (H - ny) + dy
            tgt[n] = (x, y)
    if p['ref'] == 'D501':   # another LED: centre and rotation are set directly, not fitted to upstream's pads
        nx, ny, nrot = MOVE['D501']; return nx, H - ny, nrot, 0.0
    local = {n: xy for n, xy, *_ in pads if sum(1 for q in pads if q[0] == n) == 1}
    common = [n for n in tgt if n in local]
    assert len(common) >= 2, (p['ref'], list(tgt), list(local))
    best = None
    for r in (0, 90, 180, 270):
        rp = {n: rot(local[n], r) for n in common}
        cx = sum(tgt[n][0] - rp[n][0] for n in common) / len(common)
        cy = sum(tgt[n][1] - rp[n][1] for n in common) / len(common)
        err = max(math.hypot(tgt[n][0] - cx - rp[n][0], tgt[n][1] - cy - rp[n][1]) for n in common)
        if best is None or err < best[3]: best = (cx, cy, r, err)
    return best

if __name__ == '__main__':
    if sys.argv[1:2] == ['inject']: inject(sys.argv[2]); check(sys.argv[2]); sys.exit()
    if sys.argv[1:2] == ['check']: check(sys.argv[2]); sys.exit()
    if sys.argv[1:] not in (['lcsc'], ['rebuild']): sys.exit('plan.py is stale (see the docstring): use check <board>, or rebuild to start over')
    if sys.argv[1:] == ['lcsc']:
        print(json.dumps([['parts_get', {'lcsc': c}] for c in sorted({p['lcsc'] for p in parts})])); sys.exit()
    pads = L('pads.json')
    calls = [['new_board', {'name': 'global-x', 'copperLayers': 4, 'overwrite': True}],
             ['set_board_outline', {'shape': 'rect', 'width': W, 'height': H, 'cornerRadius': 3.18}]]
    worst = []
    for p in parts:
        if 'at' in p: x, y, r, err = p['at'][0], H - p['at'][1], p['at'][2], 0.0
        else: x, y, r, err = fit(p, pads[p['lcsc']])
        worst.append((err, p['ref']))
        calls.append(['place_component', dict(lcsc=p['lcsc'], refdes=p['ref'], x=round(x, 3), y=round(y, 3), rotation=r,
                                              side='top', value=p['value'], role=p['role'])])
    for net, pins in sorted(nets.items()):
        calls.append(['connect_pins', {'net': net, 'pins': sorted(set(pins))}])
    hole = lambda x, y, d, **k: ['add_mounting_hole', dict(x=x, y=round(H - y, 3), drill=d, padDiameter=d, plated=False, **k)]
    calls += [hole(32.0, 12.4, 2.1),                                   # LED shines through (Amicc p.9: 2.1 mm hole)
              hole(9.4, 46.6, 3.2), hole(22.4, 46.6, 3.2),             # adapter magnets, as upstream
              # camera slot 7.1 x 9.2 mm, R0.8 corners, as upstream: milled as four 1.6 mm slots round its edge
              hole(60.067, 23.64, 1.6, slotLength=7.1, rotation=0), hole(60.067, 31.24, 1.6, slotLength=7.1, rotation=0),
              hole(57.317, 27.44, 1.6, slotLength=9.2, rotation=90), hole(62.817, 27.44, 1.6, slotLength=9.2, rotation=90)]
    box = lambda x0, y0, x1, y1: [dict(x=x0, y=H - y0), dict(x=x1, y=H - y0), dict(x=x1, y=H - y1), dict(x=x0, y=H - y1)]
    calls += [['add_keepout', dict(layers='all', polygon=box(56.517, 22.84, 63.617, 32.04))],          # camera slot
              ['add_keepout', dict(layers=['F.Cu', 'In1.Cu', 'In2.Cu', 'B.Cu'], polygon=box(28.4, 47.2, 38.4, H), copper=False, via=False, pour=True)],  # antenna
              ]
    x0, y0, x1, y1 = CELL; c = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]
    calls += [['add_silk_line', dict(layer='F.Silk', start=dict(x=a[0], y=H - a[1]), end=dict(x=b[0], y=H - b[1]), width=0.15)]
              for a, b in zip(c, c[1:])]
    calls += [['add_silk_line', dict(layer='F.Silk', width=0.15, polyline=[dict(x=7.0 + dx, y=H - dy) for dx, dy in   # shutter switch body
                                    ((-4.1, 0.15), (-4.1, 7.8), (4.1, 7.8), (4.1, 0.15))])]]
    calls += [['add_silk_text', dict(text='CELL 24.1 x 36.5', x=(x0 + x1) / 2, y=H - (y0 + y1) / 2, layer='F.Silk', height=1.0)], ['save_board', {}]]
    json.dump(calls, open(os.path.join(D, 'calls.json'), 'w'), indent=0)
    print(len(parts), 'parts,', len(nets), 'nets; worst pad fits (mm):', sorted(worst, reverse=True)[:8])
