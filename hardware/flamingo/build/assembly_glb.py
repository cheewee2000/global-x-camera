"""One GLB of the whole assembly, with the board in full detail, for CADgang's viewer.

  python3 assembly_glb.py <enclosure.step> <flamingo-hd.step> <board.flamingo> <out.glb>
      [--board flamingo|model] [--board-z 3.7,5.7] [--skip R1,R2] [--drop 'custom pcb'] [--mask f4f4f0] [--silk 101010]

  enclosure.step    the CADgang cell model without the board's parts (cadgang_cells_export, STEP)
  flamingo-hd.step  GET <flamingo server>/api/export.step?detail=hd&side=both
  board.flamingo    the board file: gives each part its value for its name

Why a mesh file and not cells: Flamingo's HD export is about 280,000 faces, and its part models are
open triangle meshes. CADgang's cells hold exact solids in a kernel with a 2 GB heap, which this fills.
A GLB is only triangles, so the viewer opens it whole. This is the route the Random Together assembly
took (Random Together/v3.1/enclosure/blender/cadgang/tess_named.py), in one step and without Blender.

What it does:
  - enclosure: every named body is tessellated (OpenCascade, `pip install cadquery-ocp`) and given a
    material from the words in its name, the way CADgang's own viewer reads them.
  - board, silk and pads (exact solids in Flamingo's file): tessellated the same way.
  - part models (triangle meshes in Flamingo's file): read straight from the text, one body per part
    with a material per colour.
  - Flamingo's board thickness is stretched to --board-z (the model's board), parts and silk keep
    their own height above and below it.
  - --board flamingo (default) shows Flamingo's board body and leaves out the enclosure bodies that
    match --drop. --board model keeps the enclosure's own board (for one with countersinks or cut-outs
    the board file does not have) and leaves Flamingo's board body out; silk, pads and parts still go on.
The GLB is written as glTF asks: metres, y up. CADgang turns that back into mm, z up.
"""
import json, re, struct, sys
import numpy as np

KIND, IDS = re.compile(r'#(\d+)=([A-Z_0-9]+)'), re.compile(r'#(\d+)')
STYLES = ('FILL_AREA_STYLE_COLOUR', 'FILL_AREA_STYLE', 'SURFACE_STYLE_FILL_AREA', 'SURFACE_SIDE_STYLE', 'SURFACE_STYLE_USAGE', 'PRESENTATION_STYLE_ASSIGNMENT')


def kind_of(name, board):
    return 'board' if name == board else 'silk' if name.endswith('.Silk') else 'pad' if '.' in name else 'part'


def read_part_meshes(src, skip):
    """(board solid's name, {ref: {rrggbb: [triangle corners]}}) for the part models, which are flat triangles."""
    style, parts, board, ref = {}, {}, None, None
    pts, vtx, ec, oe, loop, tris = {}, {}, {}, {}, {}, []
    for line in open(src):
        m = KIND.match(line)
        if not m:
            continue
        eid, typ = m.groups()
        ids = IDS.findall(line)[1:]   # what the entity points at
        if typ == 'CARTESIAN_POINT':
            pts[eid] = tuple(map(float, line[line.index(',(') + 2:line.index('))')].split(',')))
        elif typ == 'VERTEX_POINT':
            vtx[eid] = ids[0]
        elif typ == 'EDGE_CURVE':
            ec[eid] = ids[:2]
        elif typ == 'ORIENTED_EDGE':
            oe[eid] = (ids[0], '.T.)' in line)
        elif typ == 'EDGE_LOOP':
            loop[eid] = ids
        elif typ in ('FACE_OUTER_BOUND', 'FACE_BOUND'):
            if ids[0] in loop and all(o in oe for o in loop[ids[0]]):   # a hole's VERTEX_LOOP or a circle has no polygon: not a part mesh
                ring = [pts[vtx[ec[e][0 if fwd else 1]]] for e, fwd in (oe[o] for o in loop[ids[0]])]
                tris += [(ring[0], ring[i], ring[i + 1]) for i in range(1, len(ring) - 1)]
        elif typ == 'MANIFOLD_SOLID_BREP':
            ref = line[line.index("('") + 2:line.index("',")]
            board = board or ref   # Flamingo writes the board first
        elif typ == 'STYLED_ITEM':
            if kind_of(ref, board) == 'part' and ref not in skip and tris:
                parts.setdefault(ref, {}).setdefault(style[ids[0]], []).extend(tris)
            pts, vtx, ec, oe, loop, tris = {}, {}, {}, {}, {}, []
        elif typ == 'COLOUR_RGB':
            style[eid] = '%02x%02x%02x' % tuple(round(float(v) * 255) for v in line[line.index("',") + 2:line.index(');')].split(','))
        elif typ in STYLES:
            style[eid] = style[ids[0]]   # each style entity points at the one before it
    return board, parts


def tessellate(shape, deflection=0.02):
    """(points, smooth normals, triangles) of a shape. Normals are averaged inside each face, so edges stay sharp."""
    from OCP.BRepMesh import BRepMesh_IncrementalMesh
    from OCP.BRep import BRep_Tool
    from OCP.TopExp import TopExp_Explorer
    from OCP.TopAbs import TopAbs_FACE, TopAbs_REVERSED
    from OCP.TopoDS import TopoDS
    from OCP.TopLoc import TopLoc_Location
    BRepMesh_IncrementalMesh(shape, deflection, False, 0.3, True)
    P, N, T, base = [], [], [], 0
    to_face = getattr(TopoDS, 'Face_s', None) or TopoDS.Face   # the name differs between OpenCascade bindings
    fx = TopExp_Explorer(shape, TopAbs_FACE)
    while fx.More():
        f = to_face(fx.Current())
        fx.Next()
        loc = TopLoc_Location()
        tri = BRep_Tool.Triangulation_s(f, loc)
        if tri is None or tri.NbTriangles() == 0:
            continue
        tr = loc.Transformation()
        pts = np.array([(p.X(), p.Y(), p.Z()) for p in (tri.Node(k).Transformed(tr) for k in range(1, tri.NbNodes() + 1))])
        t = np.array([tri.Triangle(k).Get() for k in range(1, tri.NbTriangles() + 1)], np.int64) - 1
        if f.Orientation() == TopAbs_REVERSED:
            t = t[:, [0, 2, 1]]
        n = np.zeros_like(pts)
        fn = np.cross(pts[t[:, 1]] - pts[t[:, 0]], pts[t[:, 2]] - pts[t[:, 0]])   # length = twice the area: big triangles count more
        for k in range(3):
            np.add.at(n, t[:, k], fn)
        P.append(pts), N.append(n), T.append(t + base)
        base += len(pts)
    if not T:
        return None
    return np.vstack(P), np.vstack(N), np.vstack(T)


def soup(tris):
    """(points, flat normals, triangles) of loose triangles: a part model's facets stay facets."""
    p = np.array(tris, float).reshape(-1, 3)
    fn = np.cross(p[1::3] - p[0::3], p[2::3] - p[0::3])
    return p, np.repeat(fn, 3, axis=0), np.arange(len(p)).reshape(-1, 3)


def enclosure_bodies(path):
    """[(name, shape)] of every named body in a CADgang STEP export, in place."""
    from OCP.STEPCAFControl import STEPCAFControl_Reader
    from OCP.TDocStd import TDocStd_Document
    from OCP.TCollection import TCollection_ExtendedString, TCollection_AsciiString
    from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_ShapeTool
    from OCP.TDF import TDF_Label
    try:
        from OCP.collections import Sequence_TDF_Label as TDF_LabelSequence   # OpenCascade 8
    except ImportError:
        from OCP.TDF import TDF_LabelSequence
    from OCP.TDataStd import TDataStd_Name
    from OCP.TopLoc import TopLoc_Location
    from OCP.IFSelect import IFSelect_RetDone
    doc = TDocStd_Document(TCollection_ExtendedString('step'))
    reader = STEPCAFControl_Reader()
    assert reader.ReadFile(path) == IFSelect_RetDone, 'cannot read ' + path
    reader.Transfer(doc)
    tool, out = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main()), []

    def name(label):
        a = TDataStd_Name()
        return TCollection_AsciiString(a.Get()).ToCString() if label.FindAttribute(TDataStd_Name.GetID_s(), a) else ''

    def walk(label, loc):
        if XCAFDoc_ShapeTool.IsReference_s(label):
            ref = TDF_Label()
            XCAFDoc_ShapeTool.GetReferredShape_s(label, ref)
            return walk(ref, loc * XCAFDoc_ShapeTool.GetLocation_s(label))
        if XCAFDoc_ShapeTool.IsAssembly_s(label):
            parts = TDF_LabelSequence()
            XCAFDoc_ShapeTool.GetComponents_s(label, parts)
            for i in range(1, parts.Length() + 1):
                walk(parts.Value(i), loc)
            return
        out.append((name(label), XCAFDoc_ShapeTool.GetShape_s(label).Moved(loc)))

    free = TDF_LabelSequence()
    tool.GetFreeShapes(free)
    for i in range(1, free.Length() + 1):
        walk(free.Value(i), TopLoc_Location())
    return out


def board_bodies(path, board):
    """[(name, shape)] of the board, silk and pads in Flamingo's file: its exact solids, in file order."""
    from OCP.STEPControl import STEPControl_Reader
    from OCP.IFSelect import IFSelect_RetDone
    from OCP.TopoDS import TopoDS_Iterator
    from OCP.TopAbs import TopAbs_COMPOUND, TopAbs_COMPSOLID
    reader = STEPControl_Reader()
    assert reader.ReadFile(path) == IFSelect_RetDone, 'cannot read ' + path
    reader.TransferRoots()
    found, out = reader.WS().TransferReader(), []

    def collect(shape):   # a solid the reader turned into a compound is still one body: look it up before going inside
        e = found.EntityFromShapeResult(shape, -1)
        if e is not None and e.DynamicType().Name() == 'StepShape_ManifoldSolidBrep':
            if kind_of(e.Name().ToCString(), board) != 'part':
                out.append((e.Name().ToCString(), shape))
        elif shape.ShapeType() in (TopAbs_COMPOUND, TopAbs_COMPSOLID):   # unnamed pieces are part meshes: read_part_meshes has them
            it = TopoDS_Iterator(shape)
            while it.More():
                collect(it.Value())
                it.Next()

    collect(reader.OneShape())
    return out


# material by the words in a body's name, first match wins: (words, default colour, metalness, roughness, glass)
LOOKS = [(r'glass|lens|window', 'c8d8e0', 0, 0.05, True), (r'anodi[sz]', 'c8c8c8', 1, 0.45, False), (r'brass', 'c9a94e', 1, 0.3, False),
         (r'gold', 'd8b545', 1, 0.3, False), (r'alumin|steel|tin plate|spring wire', 'c8ccd0', 1, 0.35, False),
         (r'solder mask|silk', 'f4f4f0', 0, 0.5, False), (r'', '808080', 0, 0.55, False)]


def look(name):
    words, colour, metal, rough, glass = next(l for l in LOOKS if re.search(l[0], name, re.I))
    m = re.search(r'#([0-9a-f]{6})\b', name, re.I)
    return (m.group(1).lower() if m else colour, metal, rough, glass)


def part_look(c):
    r, g, b = (int(c[i:i + 2], 16) for i in (0, 2, 4))
    if max(r, g, b) - min(r, g, b) < 8 and 170 <= r < 245:
        return 'tin', (c, 1, 0.4, False)   # light greys are terminals and leads
    if r > 180 and 120 < g < 200 and b < 110:
        return 'gold', (c, 1, 0.3, False)
    return 'plastic #' + c, (c, 0, 0.6, False)


class Glb:
    def __init__(self):
        self.j = {'asset': {'version': '2.0', 'generator': 'assembly_glb.py'}, 'scene': 0, 'scenes': [{'nodes': []}], 'nodes': [], 'meshes': [],
                  'materials': [], 'accessors': [], 'bufferViews': [], 'buffers': [], 'extensionsUsed': []}
        self.bin, self.mat, self.tris = bytearray(), {}, 0

    def material(self, name, colour, metal, rough, glass):
        if name not in self.mat:
            lin = [((v / 255 + 0.055) / 1.055) ** 2.4 if v > 10 else v / 255 / 12.92 for v in (int(colour[i:i + 2], 16) for i in (0, 2, 4))]   # glTF colours are linear
            m = {'name': name, 'pbrMetallicRoughness': {'baseColorFactor': lin + [1], 'metallicFactor': metal, 'roughnessFactor': rough}}
            if glass:
                m['extensions'] = {'KHR_materials_transmission': {'transmissionFactor': 0.9}}
                if 'KHR_materials_transmission' not in self.j['extensionsUsed']:
                    self.j['extensionsUsed'].append('KHR_materials_transmission')
            self.mat[name] = len(self.j['materials'])
            self.j['materials'].append(m)
        return self.mat[name]

    def accessor(self, a, kind, target):
        while len(self.bin) % 4:
            self.bin += b'\0'
        self.j['bufferViews'].append({'buffer': 0, 'byteOffset': len(self.bin), 'byteLength': a.nbytes, 'target': target})
        self.bin += a.tobytes()
        acc = {'bufferView': len(self.j['bufferViews']) - 1, 'componentType': 5126 if a.dtype == np.float32 else 5125, 'count': len(a) if a.ndim > 1 else a.size, 'type': kind}
        if kind == 'VEC3' and target == 34962 and a.dtype == np.float32:
            acc['min'], acc['max'] = a.min(0).tolist(), a.max(0).tolist()
        self.j['accessors'].append(acc)
        return len(self.j['accessors']) - 1

    def body(self, name, finishes):
        """finishes: [(material name, (colour, metal, rough, glass), (points mm z-up, normals, triangles))]"""
        prims = []
        for mname, mlook, (p, n, t) in finishes:
            turn = lambda v: np.stack([v[:, 0], v[:, 2], -v[:, 1]], axis=1)   # z up -> y up
            length = np.linalg.norm(n, axis=1, keepdims=True)
            n = np.where(length > 0, n / np.where(length > 0, length, 1), [0, 0, 1])
            pos = self.accessor((turn(p) / 1000).astype(np.float32), 'VEC3', 34962)
            nrm = self.accessor(turn(n).astype(np.float32), 'VEC3', 34962)
            idx = self.accessor(t.astype(np.uint32).ravel(), 'SCALAR', 34963)
            prims.append({'attributes': {'POSITION': pos, 'NORMAL': nrm}, 'indices': idx, 'material': self.material(mname, *mlook)})
            self.tris += len(t)
        self.j['meshes'].append({'name': name, 'primitives': prims})
        self.j['nodes'].append({'name': name, 'mesh': len(self.j['meshes']) - 1})
        self.j['scenes'][0]['nodes'].append(len(self.j['nodes']) - 1)

    def write(self, path):
        if not self.j['extensionsUsed']:
            del self.j['extensionsUsed']
        while len(self.bin) % 4:
            self.bin += b'\0'
        self.j['buffers'].append({'byteLength': len(self.bin)})
        js = json.dumps(self.j, separators=(',', ':')).encode()
        js += b' ' * (-len(js) % 4)
        with open(path, 'wb') as f:
            f.write(struct.pack('<4sII', b'glTF', 2, 28 + len(js) + len(self.bin)))
            f.write(struct.pack('<I4s', len(js), b'JSON') + js)
            f.write(struct.pack('<I4s', len(self.bin), b'BIN\0') + bytes(self.bin))


def main(argv):
    opt = {argv[i]: argv[i + 1] for i in range(5, len(argv) - 1, 2)}
    enclosure, hd, board_file, out = argv[1:5]
    z0, z1 = map(float, opt.get('--board-z', '3.7,5.7').split(','))
    skip = set(filter(None, opt.get('--skip', '').split(',')))
    own_board = opt.get('--board', 'flamingo') == 'model'
    drop = re.compile('$^' if own_board else opt.get('--drop', 'custom pcb'), re.I)
    mask, silk = opt.get('--mask', 'f4f4f0'), opt.get('--silk', '101010')
    value = {c['refdes']: (c['fields'].get('value') or '') for c in json.load(open(board_file))['components']}
    glb, count = Glb(), {}

    for name, shape in enclosure_bodies(enclosure):
        mesh = None if drop.search(name) else tessellate(shape)
        if mesh:
            glb.body(name, [(name, look(name), mesh)])
            count['enclosure'] = count.get('enclosure', 0) + 1

    board, parts = read_part_meshes(hd, skip)
    solids = [(n, tessellate(s, 0.01)) for n, s in board_bodies(hd, board)]
    t = max(m[0][:, 2].max() for n, m in solids if n == board and m)   # Flamingo's board thickness

    def lift(p):   # below the board, through it (stretched to the model's thickness), above it
        z = p[:, 2]
        p = p.copy()
        p[:, 2] = np.where(z < 0, z + z0, np.where(z > t, z - t + z1, z0 + z * (z1 - z0) / t))
        return p

    def join(meshes):   # many small solids as one body
        P, N, T, base = [], [], [], 0
        for p, n, tr in meshes:
            P.append(lift(p)), N.append(n), T.append(tr + base)
            base += len(p)
        return np.vstack(P), np.vstack(N), np.vstack(T)

    by = {}
    for n, m in solids:
        if m:
            by.setdefault(kind_of(n, board) if kind_of(n, board) != 'silk' else n, []).append(m)
    finish = {'board': ('white solder mask', (mask, 0, 0.45, False)), 'pad': ('gold', ('d8b545', 1, 0.3, False))}
    for k, meshes in by.items():   # board, pad, F.Silk, B.Silk
        if k == 'board' and own_board:
            continue
        mname, mlook = finish.get(k, ('silk', (silk, 0, 0.7, False)))
        glb.body({'board': 'board ' + board + ', white solder mask, fr4', 'pad': 'pads, gold'}.get(k, k + ', silk'), [(mname, mlook, join(meshes))])
        count[k] = len(meshes)
    for ref, colours in parts.items():
        glb.body((ref + ' ' + value.get(ref, '')).strip(), [part_look(c) + (join([soup(tris)]),) for c, tris in colours.items()])
    count['parts'] = len(parts)
    glb.write(out)
    print('%s: %d bodies, %d triangles, %.1f MB; %s; board %.2f mm in the file, drawn z %.2f to %.2f' % (
        out, len(glb.j['nodes']), glb.tris, (len(glb.bin) + 0.0) / 2 ** 20, count, t, z0, z1))


def demo():
    b = 'x'
    assert [kind_of(n, b) for n in ('x', 'F.Silk', 'U1.3', 'J1.A1B12', 'R101')] == ['board', 'silk', 'pad', 'pad', 'part']
    assert look('shutter button, orange anodized aluminum #ff7a1a') == ('ff7a1a', 1, 0.45, False)
    assert look('IR filter glass, glass #7fa8b8')[3] and look('card shell, aluminum')[1] == 1
    assert part_look('c4c4c4')[0] == 'tin' and part_look('404040')[0] == 'plastic #404040'
    p, n, t = soup([((0, 0, 0), (1, 0, 0), (0, 1, 0))])
    assert n[0].tolist() == [0, 0, 1] and t.tolist() == [[0, 1, 2]]


if __name__ == '__main__':
    demo()
    if len(sys.argv) < 5:
        sys.exit(__doc__)
    main(sys.argv)
