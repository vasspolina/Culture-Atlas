"""Teshima Art Museum, Karato, Teshima (Ryue Nishizawa with artist Rei Naito, 2010).

One thin concrete shell, poured without columns over a mound of earth, set among rice terraces above the sea; two oval
openings in it let in the weather. Published figures (Benesse Art Site): about 40 by 60 m in plan, 4.5 m at its
highest, the shell 25 cm thick. The plan and its place are OpenStreetMap's footprint of the shell (way 288067978,
tagged tourism=artwork), which measures 60 m east to west and 41 m north to south, smoothed here into the free curve
the aerial photographs show. The rise of the shell is estimated: the slices follow a low cushion that leaves the ground
steeply at the rim and is broad and nearly flat on top. The openings cannot be cut out of solid parts and are left out.
The small white shell of the café and shop, north-west of the museum (OpenStreetMap way 288067987, about 14 m across),
is drawn too; its height, about 3 m, is estimated from photographs.

`along` runs east along the shell's long axis; `out` runs south. Both frames sit on the middle of their shell.
"""
import math


def smooth(pts, rounds=3):
    """Chaikin's corner cutting on a closed list of (along, out) points."""
    for _ in range(rounds):
        q = []
        for i in range(len(pts)):
            a, b = pts[i], pts[(i + 1) % len(pts)]
            q.append((0.75 * a[0] + 0.25 * b[0], 0.75 * a[1] + 0.25 * b[1]))
            q.append((0.25 * a[0] + 0.75 * b[0], 0.25 * a[1] + 0.75 * b[1]))
        pts = q
    return pts


def shell(s, ring_ll, height, levels):
    """Stacked slices of a low shell over a mapped ring: each slice shrinks towards the middle as the shell rises."""
    pts = [s.of(p) for p in ring_ll[:-1]]
    ca = sum(p[0] for p in pts) / len(pts)
    co = sum(p[1] for p in pts) / len(pts)
    pts = smooth([(a - ca, o - co) for a, o in pts])
    pts = pts[::max(1, len(pts) // 40)]
    out = []
    for i in range(levels):
        z0, z1 = height * i / levels, height * (i + 1) / levels
        # a cushion: the plan shrinks slowly near the ground and fast near the top
        f = (1 - (z1 / height) ** 3) ** 0.5 if i < levels - 1 else 0.45
        out.append((s.ring([(ca + a * f, co + o * f) for a, o in pts]), z0, z1))
    return out


MUSEUM = [[134.0911727, 34.489786], [134.091333, 34.4897587], [134.0916119, 34.4897746], [134.0916087, 34.4895834],
          [134.0915639, 34.4894874], [134.0914623, 34.4894275], [134.0912625, 34.4894108], [134.0911139, 34.4894301],
          [134.0910102, 34.48949], [134.0909579, 34.4895808], [134.0909643, 34.4896786], [134.0910252, 34.489749],
          [134.091099, 34.4897816], [134.0911727, 34.489786]]
CAFE = [[134.0909616, 34.4900134], [134.0910091, 34.4899642], [134.0910107, 34.4899246], [134.0909805, 34.4898895],
        [134.0909351, 34.4898827], [134.0908927, 34.489902], [134.0908651, 34.4899386], [134.0908621, 34.489978],
        [134.0908891, 34.490007], [134.0909375, 34.4900195], [134.0909616, 34.4900134]]


def draw(h):
    part = h.part
    s = h.site(90, 34.48960, 134.09129)
    p = []
    rings = shell(s, MUSEUM, 4.5, 9)
    for ring, z0, z1 in rings:
        p.append(part(ring, z0, round(z1, 2)))
    cafe = shell(h.site(90, 34.48995, 134.09093), CAFE, 3.0, 5)
    for ring, z0, z1 in cafe:
        p.append(part(ring, z0, round(z1, 2)))
    return {
        'o': [rings[0][0], cafe[0][0]],
        'p': p,
        'v': 20,
        'g': [
            '...........',
            '...........',
            '...........',
            '...........',
            '...........',
            '...........',
            '...........',
            '...###.##..',
            '.#########.',
            '###########',
            '...........',
        ],
    }
