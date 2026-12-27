"""Indira Gandhi Rashtriya Manav Sangrahalaya, Bhopal: Veethi Sankul, the indoor museum (Ram Sharma).

The museum's main building on its open-air hill: a grid of ten-metre bays in pink sandstone, each under a barrel vault or a
dome cut in two, the southern half raised above the northern so that light comes in between. Five of the ten domes stand out
as pavilions with a short vault on each side.

The plan is read from Esri's satellite picture, which OpenStreetMap's outline matches. A drawn section with a scale bar (a
CEPT University study of the building) gives 9.6 m to the roof, about 12 m to the vaults, 14.6 and 16.5 m to the two
halves of the domes, measured from the lower floor. Photographs seen: a long view of the roofs, the entrance court and
the terraces. The hill's slope is not drawn, so uphill walls look taller than they stand. Estimated: the auditorium's vault
(13.5 m) and the entrance bridge (4 m). The flat service block to the south-west, the amphitheatre and the open-air houses
are left out.
`along` runs north-east (62 degrees), `out` south-east.
"""
import math


def draw(h):
    s = h.site(62, 23.2321, 77.3775)
    part, box = h.part, s.box
    R = 9.6
    p = [part(box(*b), 0, z) for b, z in (
        ((-38, 11.5, -54, -42), R), ((-34, -22, -59, -38), R), ((-6.5, 6.5, -59, -38), R),        # north-west pavilions
        ((-16, 7.5, -38, 23.5), R), ((-22, -16, -15.5, -3), R), ((7.5, 18.5, -27.5, 8.8), R),     # the spine
        ((18.5, 50.5, -27.5, -4.5), R), ((28.2, 40.3, -33.8, 1), R),
        ((-33, -16, -37.2, -31), 7.5), ((-31, -16, 12.3, 18.5), 7.5),
        ((-36.5, 14, 23.5, 36), R), ((-31.5, -20, 18.5, 41), R), ((-3.8, 8.5, 23.5, 41), R),      # south-east pavilions
        ((50.5, 69, -45, -3.8), R), ((52, 63, -3.8, 25), R), ((46, 69, 6, 18.5), R),              # auditorium and its pavilion
        ((29, 41, 1, 27), 4.0))]

    def vault(a, o, w, d, along, top=12.0, base=R):
        """A barrel over the bay w by d about (a, o); along: its ridge runs with `along`."""
        q = part(box(a - w / 2, a + w / 2, o - d / 2, o + d / 2), base, top, top - base, 'round')
        if along != (w >= d):
            q[6] = 1
        p.append(q)

    for a, o in ((-10, -32), (-10, -21), (-10, 1.2), (-10, 13), (12.8, -21.5), (12.8, 0.8), (23.7, -21.5), (23.7, -10), (45.6, -21.5), (45.6, -10)):
        vault(a, o, 10.2, 9.4, True)
    for a, o in ((0.5, -32), (1.5, 12.5), (34.3, -29.5), (34.3, -21.5), (34.3, -10.5), (34.3, -2)):
        vault(a, o, 9.4, 10.2 if o not in (-29.5, -2) else 5.6, False)
    vault(-24.3, -34, 15.5, 4.6, True, 9.2, 7.5)
    vault(-23.3, 15.2, 14.5, 4.6, True, 9.2, 7.5)
    vault(59.3, -28.3, 15.6, 22, False, 13.5)

    # A dome cut in two: a full low one, and the higher southern half built up in steps.
    b = math.radians(180 - 62)                           # due south, as an angle from `along` towards `out`

    def dome(a, o):
        p.append(part(s.circle(a, o, 5.2, 28), R, 14.6, 4.6, 'dome'))
        z0, z1, n = 10.4, 16.5, 5
        for i in range(n):
            lo, hi = z0 + (z1 - z0) * i / n, z0 + (z1 - z0) * (i + 1) / n
            r = 5.3 * math.sqrt(1 - ((i + 0.35) / n) ** 2)
            ang = [b - math.pi / 2 + math.pi * j / 12 for j in range(13)]
            p.append(part(s.ring([(a + r * math.cos(t), o + r * math.sin(t)) for t in ang]), lo, hi))

    for a, o in ((1.2, -21.3), (-10, -10), (1.2, -10), (12.5, -10), (1.3, 1.5)):
        dome(a, o)
    for a, o in ((-27.8, -48.5), (0.5, -48.8), (-25.3, 29.8), (2.2, 29.8), (57.5, 12.3)):      # the pavilions
        dome(a, o)
        for x, y in ((0, -8.2), (0, 8.4)):
            vault(a + x, o + y, 8.6, 4.8, False, 11.6)
        for x, y in ((-8.6, 0), (8.6, 0)):
            vault(a + x, o + y, 4.6, 8.6, True, 11.6)
    mark = ['...##......',
            '..#.##.....',
            '.#..###....',
            '.######....',
            '.######.##.',
            '##########.',
            '###########',
            '#.#..#..#.#',
            '###########',
            '###########']
    outline = [s.ring([(-38, -54), (-34, -54), (-34, -59), (-22, -59), (-22, -54), (-6.5, -54), (-6.5, -59), (6.5, -59), (6.5, -54), (11.5, -54),
                       (11.5, -42), (7.5, -42), (7.5, -27.5), (28.2, -27.5), (28.2, -33.8), (40.3, -33.8), (40.3, -27.5), (50.5, -27.5),
                       (50.5, -45), (69, -45), (69, -3.8), (63, -3.8), (63, 6), (69, 6), (69, 18.5), (63, 18.5), (63, 25), (52, 25),
                       (52, 18.5), (46, 18.5), (46, 6), (52, 6), (52, -4.5), (41, -4.5), (41, 27), (29, 27), (29, 1), (28.2, 1), (28.2, -4.5),
                       (18.5, -4.5), (18.5, 8.8), (7.5, 8.8), (7.5, 23.5), (14, 23.5), (14, 36), (8.5, 36), (8.5, 41), (-3.8, 41), (-3.8, 36),
                       (-20, 36), (-20, 41), (-31.5, 41), (-31.5, 36), (-36.5, 36), (-36.5, 23.5), (-31.5, 23.5), (-31, 12.3), (-16, 12.3),
                       (-16, -3), (-22, -3), (-22, -15.5), (-16, -15.5), (-16, -31), (-33, -31), (-33, -38), (-34, -42), (-38, -42)])]
    return {'o': outline, 'p': p, 'v': 75, 'g': mark}
