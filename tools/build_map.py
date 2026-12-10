#!/usr/bin/env python3
"""
build_map.py - adds a 5th map ("Map_Scrapyard") to the Getaway Shootout Unity WebGL build.

Reads the ORIGINAL Build/GetawayShootoutPoki.data.unityweb (never modifies it) and writes
Build/GetawayShootoutScrapyard.data.unityweb + Build/GetawayShootoutScrapyard.json.

    pip install UnityPy
    python3 tools/build_map.py            # 5 maps: original 4 + Scrapyard
    python3 tools/build_map.py --only-new # TEST build: Scrapyard is the only map
"""
import UnityPy, copy, struct, os, sys, json, argparse
from UnityPy.streams import EndianBinaryReader

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
ORIG = os.path.join(ROOT, 'Build', 'GetawayShootoutPoki.data.unityweb')
FN = 'sharedassets1.assets'
# object ids inside sharedassets1.assets of the ORIGINAL build (found in INVESTIGATION notes / tools)
TOWN = 343          # Map_Town prefab root GameObject
GM_PID, MAPS_OFF = 520, 308   # level1 Gamemanager MonoBehaviour; offset of its Map[] array


def read_container(path):
    b = open(path, 'rb').read(); assert b[:16] == b'UnityWebData1.0\x00'
    hdr = struct.unpack_from('<I', b, 16)[0]; p = 20; ents = []
    while p < hdr:
        off, size, nl = struct.unpack_from('<III', b, p); p += 12
        ents.append([b[p:p+nl], b[off:off+size]]); p += nl
    return ents

def write_container(ents, out):
    hsize = 20 + sum(12 + len(n) for n, _ in ents)
    head = bytearray(b'UnityWebData1.0\x00' + struct.pack('<I', hsize)); off = hsize; body = []
    for n, d in ents:
        head += struct.pack('<III', off, len(d), len(n)) + n; off += len(d); body.append(d)
    open(out, 'wb').write(bytes(head) + b''.join(body))


class Mod:
    def __init__(self, data_unity3d):
        self.env = UnityPy.load(data_unity3d)
        self.bf = list(self.env.files.values())[0]
        self.objs = self.bf.files[FN].objects
        self.next = max(self.objs) + 1
        self.log = []
    # --- low level
    def raw(self, pid):
        o = self.objs[pid]; return o.data if o.data is not None else o.get_raw_data()
    def set_data(self, pid, data):
        o = self.objs[pid]; data = bytes(data); o.data = data
        o.reader = EndianBinaryReader(data, endian='<'); o.byte_start = 0; o.byte_size = len(data)
    def tt(self, pid):
        self.set_data(pid, self.raw(pid)); return self.objs[pid].read_typetree()
    def put(self, pid, tree):
        o = self.objs[pid]; o.save_typetree(tree); self.set_data(pid, o.data)
    def newpid(self):
        p = self.next; self.next += 1; return p
    def clone_object(self, pid):
        n = self.newpid(); o = copy.copy(self.objs[pid]); o.path_id = n; self.objs[n] = o
        self.set_data(n, bytes(self.raw(pid))); return n
    def closure(self, go):
        res = []
        def walk(g):
            res.append(g); gt = self.tt(g); tr = None
            for c in gt['m_Component']:
                p = c['component']['m_PathID']; res.append(p)
                if self.objs[p].type.name == 'Transform': tr = p
            for ch in self.tt(tr)['m_Children']:
                walk(self.tt(ch['m_PathID'])['m_GameObject']['m_PathID'])
        walk(go); return res
    def clone_subtree(self, go):
        pids = self.closure(go); mp = {p: self.clone_object(p) for p in pids}; n = 0
        for p, q in mp.items():
            b = bytearray(self.raw(q))
            for i in range(0, len(b) - 11, 4):
                if struct.unpack_from('<i', b, i)[0] == 0:
                    t = struct.unpack_from('<q', b, i + 4)[0]
                    if t in mp: struct.pack_into('<q', b, i + 4, mp[t]); n += 1
            self.set_data(q, bytes(b))
        self.log.append(f'clone_subtree {go}->{mp[go]}: {len(mp)} objects, {n} PPtr remaps'); return mp
    # --- helpers
    def comp(self, go, typename):
        return [c['component']['m_PathID'] for c in self.tt(go)['m_Component']
                if self.objs[c['component']['m_PathID']].type.name == typename]
    def tr(self, go): return self.comp(go, 'Transform')[0]
    def attach(self, parent_go, child_go):
        pt, ct = self.tr(parent_go), self.tr(child_go)
        t = self.tt(ct); t['m_Father'] = {'m_FileID': 0, 'm_PathID': pt}; self.put(ct, t)
        t = self.tt(pt); t['m_Children'].append({'m_FileID': 0, 'm_PathID': ct}); self.put(pt, t)
    def place(self, go, x=None, y=None, sx=None, sy=None):
        t = self.tt(self.tr(go))
        if x is not None: t['m_LocalPosition']['x'] = x
        if y is not None: t['m_LocalPosition']['y'] = y
        if sx is not None: t['m_LocalScale']['x'] = sx
        if sy is not None: t['m_LocalScale']['y'] = sy
        self.put(self.tr(go), t)
    def rename(self, go, name):
        g = self.tt(go); g['m_Name'] = name; self.put(go, g)
    def active(self, go, on):
        g = self.tt(go); g['m_IsActive'] = bool(on); self.put(go, g)
    def box(self, go, w, h, trigger=None, effector=None, material=None):
        """resize BOTH the sprite renderer (tiled) and the BoxCollider2D of a platform piece"""
        for s in self.comp(go, 'SpriteRenderer'):
            t = self.tt(s); t['m_Size'] = {'x': w, 'y': h}; self.put(s, t)
        for c in self.comp(go, 'BoxCollider2D'):
            t = self.tt(c); t['m_Size'] = {'x': w, 'y': h}
            if trigger is not None: t['m_IsTrigger'] = trigger
            if effector is not None: t['m_UsedByEffector'] = effector
            if material is not None: t['m_Material'] = {'m_FileID': 0, 'm_PathID': material}
            self.put(c, t)
    def sprite(self, go, sprite_pptr=None, color=None, order=None):
        for s in self.comp(go, 'SpriteRenderer'):
            t = self.tt(s)
            if sprite_pptr: t['m_Sprite'] = sprite_pptr
            if color: t['m_Color'] = dict(zip('rgba', color))
            if order is not None: t['m_SortingOrder'] = order
            self.put(s, t)
    def add_component(self, go, template_comp):
        n = self.clone_object(template_comp); t = self.tt(n)
        t['m_GameObject'] = {'m_FileID': 0, 'm_PathID': go}; self.put(n, t)
        g = self.tt(go); g['m_Component'].append({'component': {'m_FileID': 0, 'm_PathID': n}}); self.put(go, g)
        return n
    def set_maps(self, new_go, only_new):
        o = self.bf.files['level1'].objects[GM_PID]
        raw = bytearray(o.data if o.data is not None else o.get_raw_data())
        assert struct.unpack_from('<i', raw, MAPS_OFF)[0] == 4
        old = [bytes(raw[MAPS_OFF+4+12*k: MAPS_OFF+16+12*k]) for k in range(4)]
        ents = [struct.pack('<iq', 3, new_go)] if only_new else old + [struct.pack('<iq', 3, new_go)]
        out = bytes(raw[:MAPS_OFF]) + struct.pack('<i', len(ents)) + b''.join(ents) + bytes(raw[MAPS_OFF+4+48:])
        o.data = out; self.log.append(f'Gamemanager.maps: 4 -> {len(ents)} entries')


def build(m, only_new=False, debug_start=None, hide=(), test_roof=None, shaft_x=6.0, belt_x=0.0, belt_speed=-5.0, fan_force=28.0, roof_speed=8.0, pad_bounce=1.35, pad_pos=(23.0,-0.2), roof_pos=(14.0,3.345)):
    # ---------- skeleton: clone Map_Town (spawns, AI graph, powerups, backgrounds, zipline, truck, tunnel)
    mp = m.clone_subtree(TOWN); root = mp[TOWN]; M = lambda g: mp[g]
    m.rename(root, 'Map_Scrapyard')
    # ---------- remove Town's opening section (we rebuild it)
    for g in (330, 796, 588, 543, 383, 754): m.active(M(g), False)   # Ground1, Sushi, AC, Market, Fences
    # ---------- reference objects to copy proper values from
    rail_sr = m.tt(m.comp(664, 'SpriteRenderer')[0])            # Train railway strip renderer
    rail_sprite = rail_sr['m_Sprite']
    eff_surface = m.comp(664, 'SurfaceEffector2D')[0]            # Train conveyor effector (copy of its tuned settings)
    force_go = 832                                               # Tower fan "Force": trigger + AreaEffector2D
    # ---------- new physics material: super-bouncy trampoline
    bm = m.clone_object(23); t = m.tt(bm); t.update(m_Name='Trampoline', bounciness=pad_bounce, friction=0.0); m.put(bm, t)

    GT = -5.5                                  # ground top at the start of the map
    # ---------- 1. REVERSE TREADMILL (x -8..8)
    floor = m.clone_subtree(408)[408]          # ground block under the belt
    m.attach(root, floor); m.rename(floor, 'Scrap_Floor')
    m.place(floor, belt_x, GT - 0.69 - 2.5); m.box(floor, 16, 5)
    belt = m.clone_subtree(408)[408]; m.attach(root, belt); m.rename(belt, 'Scrap_ReverseBelt')
    m.place(belt, belt_x, GT - 0.345); m.box(belt, 16, 0.69, effector=True, material=22)
    m.sprite(belt, sprite_pptr=rail_sprite, color=(1, .8, .6, 1), order=1)
    e = m.add_component(belt, eff_surface); t = m.tt(e); t['m_Speed'] = belt_speed; m.put(e, t)
    # sliding junk: heavy crates dropped on the belt ride back toward the players
    for g in (549, 697): m.active(M(g), False)   # tiled crates render badly when moved; not used
    for g, x, y in ((764, 1.0, -4.0), (238, 6.2, -2.0)):
        m.place(M(g), x, y)
    m.place(M(745), -11.0, -4.3)               # dumpster as a step near the start
    # ---------- 2. WIND SHAFT (x 4.5..7.5, y -5.5..0) + spinning fans at its base
    shaft = m.clone_subtree(force_go)[force_go]; m.attach(root, shaft); m.rename(shaft, 'Scrap_WindShaft')
    m.place(shaft, shaft_x, GT + 2.75); m.box(shaft, 3.0, 5.5)
    ae = m.comp(shaft, 'AreaEffector2D')[0]; t = m.tt(ae); t['m_ForceMagnitude'] = fan_force; t['m_ForceAngle'] = 90.0; m.put(ae, t)
    for dx in (-0.9, 0.9):
        fan = m.clone_subtree(500)[500]; m.attach(root, fan); m.rename(fan, 'Scrap_Fan')
        m.place(fan, shaft_x + dx, GT + 0.55, 1.2, 1.2)
    # ---------- 3. ROOF EXPRESS BELT on Building2 (x 8.5..19.5, roof y=3.0)
    rb = m.clone_subtree(408)[408]; m.attach(root, rb); m.rename(rb, 'Scrap_RoofExpress')
    m.place(rb, roof_pos[0], roof_pos[1]); m.box(rb, 11, 0.69, effector=True, material=22)
    m.sprite(rb, sprite_pptr=rail_sprite, color=(1, .6, .5, 1), order=1)
    e = m.add_component(rb, eff_surface); t = m.tt(e); t['m_Speed'] = roof_speed; m.put(e, t)
    # ---------- 4. TRAMPOLINE BRIDGE over the death pit (between Building2 and Building3)
    tb = m.clone_subtree(408)[408]; m.attach(root, tb); m.rename(tb, 'Scrap_Trampoline')
    m.place(tb, pad_pos[0], pad_pos[1]); m.box(tb, 5.6, 0.5, material=bm)
    m.sprite(tb, color=(1.0, .35, .25, 1), order=2)
    # ---------- 5. re-route the AI waypoint chain through the new route
    wps = {620: (-13.5, GT), 461: (-2.0, GT), 597: (3.0, GT), 495: (6.0, -2.5), 399: (6.0, 0.5),
           762: (6.4, 2.0), 711: (7.2, 4.2), 776: (9.5, 3.8), 733: (19.0, 3.8), 278: (23.0, 1.5)}
    for g, (x, y) in wps.items(): m.place(M(g), x, y)
    # ---------- 6. power-ups where the new action is
    pus = {510: (-3.0, -2.2), 780: (6.0, -1.0), 324: (13.0, 6.0), 770: (23.0, 5.0)}
    for g, (x, y) in pus.items(): m.place(M(g), x, y)
    # ---------- 7. DUSK palette: tint buildings, ground and both parallax backgrounds
    for g in (405, 246, 611, 330, 408, 683): m.sprite(M(g), color=(1.0, .80, .68, 1))
    for s in [o for o in mp.values() if m.objs[o].type.name == 'SpriteRenderer']:
        t = m.tt(s); gp = t['m_GameObject']['m_PathID']
        if m.tt(gp)['m_Layer'] in (9, 10): t['m_Color'] = {'r': .85, 'g': .62, 'b': .75, 'a': t['m_Color']['a']}; m.put(s, t)
    if test_roof is not None:   # TEST ONLY: a reference roof slab (top y=3.0) just right of the shaft
        tr_ = m.clone_subtree(408)[408]; m.attach(root, tr_); m.rename(tr_, 'TEST_Roof')
        m.place(tr_, test_roof, 3.0 - 1.0); m.box(tr_, 14, 2.0)
    for g in hide: m.active(M(g), False)   # TEST ONLY
    if debug_start:   # TEST ONLY: drop the players next to a mechanic instead of at the start
        x, y = debug_start; m.place(M(653), x, y + 2.0); m.place(M(638), x, y)
    m.set_maps(root, only_new)
    return root


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--only-new', action='store_true')
    ap.add_argument('--debug-start', default=None, help='TEST ONLY: x,y')
    ap.add_argument('--hide', default='', help='TEST ONLY: comma-separated Map_Town object ids to hide')
    ap.add_argument('--shaft-x', type=float, default=6.0); ap.add_argument('--belt-x', type=float, default=0.0)
    ap.add_argument('--test-roof', type=float, default=None)
    ap.add_argument('--pad-pos', default=None); ap.add_argument('--roof-pos', default=None)
    ap.add_argument('--out', default=os.path.join(ROOT, 'Build'))
    ap.add_argument('--belt-speed', type=float, default=-5.0); ap.add_argument('--fan-force', type=float, default=28.0)
    ap.add_argument('--roof-speed', type=float, default=8.0); ap.add_argument('--pad-bounce', type=float, default=1.35)
    a = ap.parse_args()
    ents = read_container(ORIG); d3 = dict((n.decode(), d) for n, d in ents)['data.unity3d']
    m = Mod(d3); build(m, a.only_new, tuple(map(float,a.debug_start.split(','))) if a.debug_start else None, [int(x) for x in a.hide.split(',') if x], a.test_roof, a.shaft_x, a.belt_x, a.belt_speed, a.fan_force, a.roof_speed, a.pad_bounce, tuple(map(float,a.pad_pos.split(','))) if a.pad_pos else (23.0,-0.2), tuple(map(float,a.roof_pos.split(','))) if a.roof_pos else (14.0,3.345))
    new = m.bf.save(packer='lz4')
    for e in ents:
        if e[0] == b'data.unity3d': e[1] = new
    os.makedirs(a.out, exist_ok=True)
    out = os.path.join(a.out, 'GetawayShootoutScrapyard.data.unityweb'); write_container(ents, out)
    man = json.load(open(os.path.join(ROOT, 'Build', 'GetawayShootoutPoki.json')))
    man['dataUrl'] = 'GetawayShootoutScrapyard.data.unityweb'
    json.dump(man, open(os.path.join(a.out, 'GetawayShootoutScrapyard.json'), 'w'), indent='\t')
    print('\n'.join(m.log)); print('wrote', out, os.path.getsize(out), 'bytes')
