#!/usr/bin/env python3
"""Write CADgang's explode plan for the card: the aluminium shell stands still and nearly everything else leaves it along y.

usage: python3 explode_plan.py <file open in CADgang> [...]      (the assembly GLB, or cadgang/cells.json)

CADgang explodes every body on its own. It also keeps a plan per file, by body name (GET|PUT /api/view/parts): an entry
{pull: 0, stage: 0, rides: <carrier's key>} makes a body travel with its carrier and no further. This reads the bodies the
open page reports, writes such an entry for every board part and battery part, and keeps whatever else the plan held.
Every other body gets {axis, pull, stage: 0} from vectors() below, worked out from the boxes the page reports (y is the
card's thickness there): the shell pull 0, the rest stacked under it GAP apart. The microSD card rides the board, then slides out.
The page reads the plan when it loads the file: reopen the file afterwards (cadgang_open). Run again after parts are added.
"""
import json, re, sys, urllib.parse, urllib.request

API = 'http://localhost:4477/api/view/'
BOARD, CELL = r'^custom pcb', r'^LiPo pouch cell'
ON_BOARD = (r'^[A-Z]{1,2}\d{3} |^pads,|^[FB]\.?Silk|^switch (case|lever|terminals)|thumbwheel|^camera (head|module|riser)|^BM28|header J101'
            r'|^ESP32|^USB-C receptacle|^microSD socket|LED D50\d')
ON_CELL = r'^VHB foam tape|^cell lead|plug on the cell leads'
SHELL = r'^card shell'
SIDE = r'window|IR filter|microSD card'    # set in the shell's edge: out through that edge, not along y
SCREW = r'McMaster|screw'
GAP = 6.0                                  # mm of air between layers at full explode: the knob


def carrier(name):
    """Which carrier a body rides: 'board', 'cell' or None. Page names have _ for spaces in a GLB."""
    n = name.replace('_', ' ')
    return 'board' if re.search(ON_BOARD, n) else 'cell' if re.search(ON_CELL, n) else None


def demo():
    want = {'R505_510': 'board', 'AE701 RFANT3216120A5T, antenna, ceramic': 'board', 'FSilk,_silk': 'board', 'pads,_gold': 'board',
            'USB-C_receptacle_contacts,_gold': 'board', 'green_LED_D502,_plastic_#2ecc40': 'board', 'green_LED_window,_plastic_#2ecc40': None,
            'JST_SM02B-SRSS-TB_header_J101,_plastic_#e3dcc8': 'board', 'JST_SHR-02V-S_plug_on_the_cell_leads,_plastic_#f2efe6': 'cell',
            'cell lead +, red PVC, plastic': 'cell', 'microSD_card,_plastic_#20242c': None, 'card_shell,_aluminum': None,
            'ASA_wheel_cover,_aluminum_#d9d9d9': None, 'ASA_thumbwheel,_plastic_#3a3a3a': 'board', 'exposure_thumbwheel_terminals_and_lugs,_steel': 'board',
            'camera riser board (custom part), fr4': 'board', 'BM28_plug_and_socket_J301': 'board', 'VHB_foam_tape,_cell_to_roof,_plastic': 'cell', 'white_LED_window,_plastic': None,
            'foam_pad_under_the_camera_head,_PORON': None, 'McMaster_92125A050_M2x4_hex_flat_head': None}
    for name, c in want.items():
        assert carrier(name) == c, (name, carrier(name), c)
    v = vectors([0, 0, 0, 54, 10.3, 85.6], [('screw', 'McMaster M2x4', [[2.5, 3.7, 26.4, 6.5, 7.7, 30.4]]),
                                             ('board', 'custom pcb', [[1.6, 3.7, 1.6, 52.8, 5.7, 84]]), ('cell', 'LiPo', [[2.6, 5.7, 2.2, 36.1, 8.5, 26.1]]),
                                             ('cover', 'ASA wheel cover', [[38.6, 7.4, 67.9, 53.6, 10.3, 82.9]]), ('ir', 'IR filter glass', [[0, 2.6, 72.4, 0.5, 8.6, 78.4]]),
                                             ('sd', 'microSD_card', [[21.5, 6, 70.6, 32.5, 6.9, 85.6]])], gap=6)
    want = {'cell': ([0, -1, 0], 14.5), 'board': ([0, -1, 0], 20.5), 'screw': ([0, -1, 0], 30.5), 'cover': ([0, 1, 0], 8.9), 'ir': ([-1, 0, 0], 6.5), 'sd': ([0, 0, 1], 21)}
    assert v.keys() == want.keys() and all(v[k][0] == a and abs(v[k][1] - d) < 1e-9 for k, (a, d) in want.items()), v


def vectors(shell, groups, gap=GAP):
    """{key: (axis, pull)} with the shell standing still. groups: [(key, name, [box, ...])], a body's own box first, then its riders'.
    A SIDE part leaves through the shell face it sits at; a part flush with the shell's top goes up; the rest go down in the order
    of their undersides (screws last among equals), each as far as clears, by gap, everything already placed that it lies over."""
    out, down, placed = {}, [], [(0, [shell])]          # placed: (pull along -y, boxes)
    for key, name, boxes in groups:
        b = boxes[0]
        if re.search(SIDE, name.replace('_', ' ')):
            i = min((0, 3, 2, 5), key=lambda i: abs(b[i] - shell[i]))      # nearest of the shell's x and z faces
            out[key] = ([(1 if i > 2 else -1) * (j == i % 3) for j in range(3)], b[i % 3 + 3] - b[i % 3] + gap)
        elif b[4] > shell[4] - 0.05:
            out[key] = ([0, 1, 0], shell[4] - b[1] + gap)
        else:
            down.append((key, name, boxes))
    down.sort(key=lambda g: (-g[2][0][1], bool(re.search(SCREW, g[1])), -g[2][0][4]))
    for key, name, boxes in down:
        pull = max([p[4] - (q[1] - d) + gap for d, qs in placed for q in qs for p in boxes
                    if p[0] < q[3] and q[0] < p[3] and p[2] < q[5] and q[2] < p[5]] + [0])
        placed.append((pull, boxes))
        out[key] = ([0, -1, 0], pull)
    return out


def get(path, subject):
    return json.load(urllib.request.urlopen(API + path + '?subject=' + urllib.parse.quote(subject)))


def main(subject):
    bodies = get('joints', subject).get('bodies') or []
    key = lambda pat: next((b['key'] for b in bodies if re.search(pat, b['name'].replace('_', ' '))), None)
    carriers = {'board': key(BOARD), 'cell': key(CELL)}
    parts = get('parts', subject).get('parts') or {}
    n = {'board': 0, 'cell': 0}
    groups = {b['key']: (b['key'], b['name'], [b['box']]) for b in bodies}      # a free body and the boxes that travel with it
    for b in bodies:
        c = carrier(b['name'])
        if c and carriers[c]:
            parts[b['key']] = {'axis': None, 'pull': 0, 'stage': 0, 'rides': carriers[c]}
            groups[carriers[c]][2].append(groups.pop(b['key'])[2][0])
            n[c] += 1
    shell = groups.pop(key(SHELL), None)
    assert shell, f'no body named {SHELL} in {subject}: is the file open in CADgang?'
    parts[shell[0]] = {'axis': None, 'pull': 0, 'stage': 0}
    for k, (axis, pull) in vectors(shell[2][0], list(groups.values())).items():
        parts[k] = {'axis': axis, 'pull': round(pull, 2), 'stage': 0}
        print(f"  {'+-'[min(axis) < 0]}{'xyz'[[abs(a) for a in axis].index(1)]} {pull:6.2f}  {k}")
    sd = key(r'^microSD card')
    if sd and carriers['board']:
        parts[sd]['rides'] = carriers['board']      # it sits in the socket: down with the board, then out of the edge
    req = urllib.request.Request(API + 'parts', json.dumps({'subject': subject, 'parts': parts, 'from': 'explode_plan.py'}).encode(),
                                 {'Content-Type': 'application/json'}, method='PUT')
    urllib.request.urlopen(req).read()
    print(f"{subject.split('/')[-1]}: {len(bodies)} bodies reported; {n['board']} ride the board ({carriers['board']}), {n['cell']} ride the cell ({carriers['cell']})")


if __name__ == '__main__':
    demo()
    for s in sys.argv[1:]:
        main(s)
