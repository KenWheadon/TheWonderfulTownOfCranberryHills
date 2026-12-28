"""Hand-written human motion: foot-planted walking, stopping, looking, blinking, breathing."""
import math
import numpy as np
from mathutils import Matrix, Vector, Quaternion

X, Y, Z = Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1))


def rot(axis, deg):
    return Matrix.Rotation(math.radians(deg), 3, axis)


def smooth(x):
    x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)


def curve(keys, t):
    """keys = [[time, value], ...] eased between keys; value may be a list."""
    if t <= keys[0][0]: return keys[0][1]
    for (a, va), (b, vb) in zip(keys, keys[1:]):
        if t <= b:
            u = smooth((t - a) / (b - a))
            if isinstance(va, (list, tuple)): return [p + (q - p) * u for p, q in zip(va, vb)]
            return va + (vb - va) * u
    return keys[-1][1]


def frame(d, side):
    d = d.normalized(); s = (side - d * side.dot(d)).normalized()
    return Matrix((s, d.cross(s), d)).transposed()


class Walker:
    def __init__(self, rig, act, ground):
        self.rig, self.a, self.ground = rig, act, ground
        self.rest = {b.name: b.matrix_local.copy() for b in rig.data.bones}
        self.head = {b.name: b.head_local.copy() for b in rig.data.bones}
        self.tail = {b.name: b.tail_local.copy() for b in rig.data.bones}
        self.parent = {b.name: b.parent.name if b.parent else None for b in rig.data.bones}
        for pb in rig.pose.bones: pb.rotation_mode = 'QUATERNION'
        self.T = act.get('step_time', 0.54); self.V = act.get('speed', 1.25)
        self.phase = act.get('phase', 0.0)
        stop = act.get('stop_at'); self.pre = 3.0
        self.dt = 1 / 240; n = int((self.pre + 40) / self.dt)
        ts = np.arange(n) * self.dt - self.pre
        if act.get('type') == 'stand': v = np.zeros(n)
        elif stop is None: v = np.full(n, self.V)
        else:
            u = np.clip((ts - (stop - 1.0)) / 1.0, 0, 1); v = self.V * (1 - u * u * (3 - 2 * u))
        s = np.cumsum(v) * self.dt; self.s_arr = s - np.interp(0, ts, s); self.v_arr = v; self.ts = ts
        self._steps()

    def s(self, t): return float(np.interp(t, self.ts, self.s_arr))
    def v(self, t): return float(np.interp(t, self.ts, self.v_arr)) / max(self.V, 1e-6)

    def _steps(self):
        S = 1.24 * self.T; self.S = S
        self.falls = {'Left': [], 'Right': []}
        for k in range(-4, 60):
            t = (k + self.phase) * self.T; side = 'Left' if k % 2 == 0 else 'Right'
            p = 0.5 * (self.s(t) + self.s(t + S)); f = self.falls[side]
            if f and abs(p - f[-1][1]) < 0.05: continue
            f.append((t, p))

    def foot(self, side, t):
        f = self.falls[side]; i = max([j for j, (a, _) in enumerate(f) if a <= t], default=0)
        t0, p0 = f[i]; nxt = f[i + 1] if i + 1 < len(f) else None
        length = 0.0 if nxt is None else nxt[1] - p0
        k = min(1.0, abs(length) / (2 * self.V * self.T)) if nxt else 0.0
        came = min(1.0, abs(p0 - f[i - 1][1]) / (2 * self.V * self.T)) if i else 0.0
        pitch = -20 * came * (1 - smooth((t - t0) / (0.18 * self.T * 2)))
        pos, lift, toe = p0, 0.0, 0.0
        if nxt:
            off = nxt[0] - 0.76 * self.T; roll = off - 0.42 * self.T
            if t > roll and t <= off:
                pitch = 48 * k * smooth((t - roll) / (off - roll)) ** 1.4; toe = pitch
            elif t > off:
                u = (t - off) / (nxt[0] - off); e = smooth(u)
                pos = p0 + length * e; lift = 0.085 * k * math.sin(math.pi * u) ** 1.2 * (1 - 0.35 * u)
                pitch = 48 * k * (1 - smooth(u / 0.55)) - 20 * k * smooth((u - 0.45) / 0.55); toe = max(0, pitch) * (1 - u)
        return pos, lift, pitch, toe

    def pose(self, t):
        """Sets the rig for time t (seconds into the shot). Returns root location along the path."""
        a = self.a; v = self.v(t); s = self.s(t); T = self.T; self.now = t
        cyc = (t / T - self.phase) * math.pi  # pi per step, left contact at even multiples
        R = {}
        # pelvis
        bob = -0.014 * v - 0.017 * v * math.cos(2 * cyc)
        sway = 0.022 * v * math.sin(cyc)
        hipR = rot(Z, -6 * v * math.cos(cyc)) @ rot(Y, 3.0 * v * math.sin(cyc)) @ rot(X, 3 * v)
        breath = math.sin(2 * math.pi * t / 3.6)
        hip_off = Vector((sway + 0.006 * (1 - v) * math.sin(t * 0.9), 0, bob + 0.010))
        R['Hips'] = hipR
        R['Spine'] = rot(Z, 4 * v * math.cos(cyc)) @ rot(Y, -2 * v * math.sin(cyc))
        R['Spine1'] = rot(Z, 4 * v * math.cos(cyc)) @ rot(X, 0.5 * breath)
        R['Spine2'] = rot(Z, 4 * v * math.cos(cyc)) @ rot(Y, -1 * v * math.sin(cyc)) @ rot(X, -0.6 * breath)
        yaw = curve(a.get('look_yaw', [[0, 0]]), t); pit = curve(a.get('look_pitch', [[0, 0]]), t)
        R['Spine2'] = rot(Z, yaw * 0.12) @ R['Spine2']
        R['Neck'] = rot(Z, yaw * 0.35 - 3 * v * math.cos(cyc)) @ rot(X, pit * 0.35 - 1.5 * v)
        R['Head'] = rot(Z, yaw * 0.53 - 3 * v * math.cos(cyc)) @ rot(X, pit * 0.65 - 1.5 * v + 0.4 * breath)
        # arms
        for side, sx in (('Left', 1), ('Right', -1)):
            fwd = math.cos(cyc) * (-1 if side == 'Left' else 1)
            sw = 1 + 17 * v * fwd + a.get('arm_fwd', 0)
            d0 = (self.tail[side + 'Arm'] - self.head[side + 'Arm']).normalized()
            want = Vector((sx * 0.20, -math.sin(math.radians(sw)), -math.cos(math.radians(sw)))).normalized()
            R[side + 'Shoulder'] = rot(Y, sx * 5)
            A = d0.rotation_difference(want).to_matrix()
            R[side + 'Arm'] = A
            e0 = (self.tail[side + 'ForeArm'] - self.head[side + 'ForeArm']).normalized()
            bend = 9 + 11 * v * (0.5 + 0.5 * fwd) + sw * 0.35
            fw = Vector((sx * 0.07, -math.sin(math.radians(sw + bend)), -math.cos(math.radians(sw + bend)))).normalized()
            G = e0.rotation_difference(A.inverted() @ fw).to_matrix()
            R[side + 'ForeArm'] = G
            h = self.head; H = side + 'Hand'
            n = (h[H + 'Index1'] - h[H]).cross(h[H + 'Pinky1'] - h[H]).normalized()
            if n.z > 0: n = -n
            for f, c in (('Index', 13), ('Middle', 17), ('Ring', 20), ('Pinky', 22)):
                for j in (1, 2, 3):
                    b = f'{H}{f}{j}'; ax = (self.tail[b] - self.head[b]).cross(n).normalized()
                    R[b] = rot(ax, c * (1.0 if j > 1 else 0.7))
                    if j == 1:  # close the splayed rest pose towards the middle finger
                        a0 = self.tail[b] - self.head[b]; m = self.tail[H + 'Middle1'] - self.head[H + 'Middle1']
                        R[b] = R[b] @ Matrix.Identity(3).lerp(a0.rotation_difference(m).to_matrix(), 0.6)
            R[H] = rot((self.tail[H] - self.head[H]).cross(n).normalized(), 6)
        B = a['body'](t) if 'body' in a else {}
        if B:
            r3 = B.get('rot', (0, 0, 0)); hip_off = hip_off * B.get('sway', 1) + Vector(B.get('hips', (0, 0, 0)))
            hipR = rot(Z, r3[2]) @ rot(Y, r3[1]) @ rot(X, r3[0]) @ hipR; R['Hips'] = hipR
            be, tw, sd = B.get('bend', 0) / 3, B.get('twist', 0) / 3, B.get('side', 0) / 3
            for b in ('Spine', 'Spine1', 'Spine2'): R[b] = rot(Z, tw) @ rot(Y, sd) @ rot(X, be) @ R[b]
            R['Neck'] = rot(X, B.get('neck', 0)) @ R['Neck']
        # legs
        for side in ('Left', 'Right'):
            pos, lift, pitch, toe = self.foot(side, t)
            leg = B.get(side)
            hip, knee, ank, ball = (self.head[side + b] for b in ('UpLeg', 'Leg', 'Foot', 'ToeBase'))
            fwd = pos - s
            G3 = rot(X, pitch)
            pivot = Vector((ball.x, ball.y, self.ground)) if pitch > 0 else Vector((ank.x, ank.y + 0.05, self.ground))
            target = pivot + G3 @ (ank - pivot) + Vector(((0.085 if side == 'Left' else -0.085) - ank.x, -fwd, lift))
            pole = Vector((0, -1, 0))
            if leg:
                sx = 1 if side == 'Left' else -1; w = leg.get('w', 1); pole = Vector(leg.get('knee', (0, -1, 0))); g3 = rot(Z, leg.get('turn', 0)) @ rot(X, leg.get('pitch', 0))
                G3 = G3.to_quaternion().slerp(g3.to_quaternion(), w).to_matrix(); at = Vector(leg['at']); target = target.lerp(Vector((at.x, at.y, at.z + self.ground)), w); toe = toe * (1 - w) + leg.get('toe', 0) * w
            pc = self.head['Hips']; H = pc + hip_off + hipR @ (hip - pc)
            l1, l2 = (knee - hip).length, (ank - knee).length
            d = target - H; D = min(d.length, (l1 + l2) * 0.9985); dn = d.normalized()
            cosA = (l1 * l1 + D * D - l2 * l2) / (2 * l1 * D); A = math.acos(max(-1, min(1, cosA)))
            pp = (pole - dn * pole.dot(dn)).normalized(); k_dir = dn * math.cos(A) + pp * math.sin(A); sax = pp.cross(dn).normalized()
            K = H + k_dir * l1
            G1 = frame(k_dir, sax) @ frame(knee - hip, X).inverted()
            G2 = frame(H + dn * D - K, sax) @ frame(ank - knee, X).inverted()
            R[side + 'UpLeg'] = hipR.inverted() @ G1
            R[side + 'Leg'] = G1.inverted() @ G2
            R[side + 'Foot'] = G2.inverted() @ G3
            R[side + 'ToeBase'] = rot(X, -min(38, toe))
        if getattr(self, 'hands', None): self._hands(t, s, R, hip_off)
        for name, r in R.items():
            pb = self.rig.pose.bones[name]; q = self.rest[name].to_3x3()
            pb.rotation_quaternion = (q.inverted() @ r @ q).to_quaternion()
        self.rig.pose.bones['Hips'].location = self.rest['Hips'].to_3x3().inverted() @ hip_off
        return s

    def bake(self, fps, frames):
        a = self.a; p0 = Vector((*a['from'], 0)); h = math.radians(a['heading'])
        d = Vector((math.sin(h), -math.cos(h), 0))
        self.rig.rotation_euler = (0, 0, h)
        for f in range(-1, frames + 3):
            s = self.pose((f - 1) / fps)
            self.rig.location = p0 + d * s + Vector((0, 0, -self.ground))
            self.rig.keyframe_insert('location', frame=f)
            for pb in self.rig.pose.bones:
                pb.keyframe_insert('rotation_quaternion', frame=f)
            self.rig.pose.bones['Hips'].keyframe_insert('location', frame=f)

    # ---- hands: reach for a point in the world, with a grip
    def to_local(self, p, s):
        a = self.a
        if 'root' in a:
            x, y, z, hd = a['root'](self.now); h = math.radians(hd); q = Vector(p) - Vector((x, y, z)); q.rotate(Matrix.Rotation(-h, 3, 'Z')); return q + Vector((0, 0, self.ground))
        h = math.radians(a['heading']); d = Vector((math.sin(h), -math.cos(h), 0))
        q = Vector(p) - Vector((*a['from'], a.get('z', 0))) - d * s; q.rotate(Matrix.Rotation(-h, 3, 'Z')); return q + Vector((0, 0, self.ground))

    def _hands(self, t, s, R, hip_off):
        """self.hands(t) -> {side: dict(at=world wrist point, w=weight, dir=finger direction (body space), palm=palm normal, grip=0..1)}"""
        I = Matrix.Identity(3); G, Pn = {}, {}
        def chain(b):
            if b in G: return
            p = self.parent[b]
            if p is None: G[b] = R.get(b, I); Pn[b] = self.head[b] + hip_off
            else: chain(p); G[b] = G[p] @ R.get(b, I); Pn[b] = Pn[p] + G[p] @ (self.head[b] - self.head[p])
        for side, k in self.hands(t).items():
            w = k.get('w', 1)
            if w <= 0: continue
            sx = 1 if side == 'Left' else -1; A, F, H = side + 'Arm', side + 'ForeArm', side + 'Hand'; chain(H)
            tgt = self.to_local(k['at'], s); sh = Pn[A]; l1 = (self.head[F] - self.head[A]).length; l2 = (self.head[H] - self.head[F]).length
            d = tgt - sh; D = min(d.length, (l1 + l2) * .995); dn = d.normalized(); pole = Vector(k.get('pole', (sx * .45, .45, -.8))); pole = (pole - dn * pole.dot(dn)).normalized()
            c = max(-1, min(1, (l1 * l1 + D * D - l2 * l2) / (2 * l1 * D))); K = sh + (dn * c + pole * math.sqrt(1 - c * c)) * l1; W = sh + dn * D
            ra = (self.head[F] - self.head[A]).normalized(); rf = (self.head[H] - self.head[F]).normalized()
            Ga = (G[A] @ ra).rotation_difference((K - sh).normalized()).to_matrix() @ G[A]
            Gf0 = Ga @ R[F]; Gf = (Gf0 @ rf).rotation_difference((W - K).normalized()).to_matrix() @ Gf0
            hd = (self.head[H + 'Middle1'] - self.head[H]).normalized(); n = (self.head[H + 'Index1'] - self.head[H]).cross(self.head[H + 'Pinky1'] - self.head[H]).normalized()
            if n.z > 0: n = -n
            Gh = frame(Vector(k.get('dir', (0, -1, -.25))), Vector(k.get('palm', (0, 0, -1)))) @ frame(hd, n).inverted()
            for b, new in ((A, G[self.parent[A]].inverted() @ Ga), (F, Ga.inverted() @ Gf), (H, Gf.inverted() @ Gh)):
                R[b] = R[b].to_quaternion().slerp(new.to_quaternion(), w).to_matrix()
            g = k.get('grip', 0) * w
            for f in ('Index', 'Middle', 'Ring', 'Pinky'):
                for j in (1, 2, 3):
                    b = f'{H}{f}{j}'; ax = (self.tail[b] - self.head[b]).cross(n).normalized(); R[b] = rot(ax, g * (46 if j == 1 else 50)) @ R[b]
