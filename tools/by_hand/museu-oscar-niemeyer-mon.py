"""Museu Oscar Niemeyer (MON), Curitiba (Oscar Niemeyer: Edificio Castelo Branco, 1967 to 1978; the Eye, 2002).

Two buildings. The first is the long slab of the old Castelo Branco building. Arquitectura Viva gives it as 200 by 45 m,
in prestressed concrete: one upper floor carried on four 5.5 m deep beams, with spans up to 65 m, set on pilotis over a
glazed, set-back ground floor. The second is the Eye. It is a lens 70 m long (Parana state government) and 30 m high
(pt.wikipedia: the tower is 30 m, with four floors), held up on a yellow pier over the reflecting pool. Sinuous ramps
run over the pool from the street to the Eye and on to the slab. OpenStreetMap maps both outlines as the museum's
multipolygon (relation 11727496): the slab, 207 by 46 m, with a low wing on its west side, and the Eye, 71 by 30 m.
Both match the Esri imagery once its lean is allowed for: the imagery shows the Eye's roof about 18 m west of its true
place, and roads and ground line up. The outlines are kept as they are. The ramps follow OpenStreetMap's two footway
bridges.
From photographs (Wikimedia Commons: "Museu-Oscar-Niemeyer.jpg" from Rua Marechal Hermes, "Ctba-MON.jpg",
"MON e estacao tubo, Curitiba.jpg", the museum's own model in "MON maquete.jpg"), estimated: the Eye's pointed ends
at 18.5 m, the underside of its belly at 11.5 m, the top at 30 m (published), the pier about 10 m square, the slab
from 4.5 m to 10 m (OpenStreetMap height 10 m), the west wing 4 m, and the ramps rising to about 4.5 m.
`along` runs north-north-east (bearing 12.1) up the slab's length; `out` runs east-south-east, towards the Eye and the
street. The slab lies from along = -114 to 93 and out = -15.3 to 30.6. The Eye lies from along = -12 to 59 and
out = 51.4 to 81.6.
"""
import math


def draw(h):
    s = h.site(12.1)
    part = h.part
    p = []
    # The old building: a glazed ground floor set back under the pilotis, the 5.5 m band of the upper floor over it,
    # and the low wing on the west side (the model's long box by the sculpture court).
    p.append(part(s.box(-110, 89, -11.3, 26.6), 0, 4.5))
    slab = s.ring([(93.0, -14.6), (93.0, 30.6), (-114.0, 30.6), (-114.0, -15.3)])
    p.append(part(slab, 4.5, 10.0))
    p.append(part(s.box(-36.9, 27.8, -30.1, -15.3), 0, 4.0))
    # The Eye's yellow pier, standing in the pool.
    ea, eo, half, hw = 23.6, 66.5, 35.5, 15.1
    p.append(part(s.box(ea - 5, ea + 5, eo - 5, eo + 5), 0, 11.5))

    def lens(a_half, w_half, z0, z1):
        """One slice of the Eye: a long box with rounded ends."""
        r = min(4.0, a_half * 0.3)
        pts = []
        for ca, co, d0 in ((a_half - r, w_half - r, 0), (-(a_half - r), w_half - r, 90),
                           (-(a_half - r), -(w_half - r), 180), (a_half - r, -(w_half - r), 270)):
            for i in range(5):
                t = math.radians(d0 + 90 * i / 4)
                pts.append((ea + ca + r * math.cos(t), eo + co + r * math.sin(t)))
        p.append(part(s.ring(pts), z0, z1))
    # The belly: from the pier (11.5 m) out to the pointed ends (18.5 m), each slice longer than the one below.
    zs = [11.5, 12.9, 14.3, 15.7, 17.1, 18.5]
    for z0, z1 in zip(zs, zs[1:]):
        zm = (z0 + z1) / 2
        lens(half * math.sqrt((zm - 11.5) / 7.0), hw, z0, z1)
    # The upper shell: from the ends up to the crown at 30 m, shorter and, near the top, narrower.
    zs = [18.5, 20.2, 21.9, 23.6, 25.3, 27.0, 28.6, 30.0]
    for i, (z0, z1) in enumerate(zip(zs, zs[1:])):
        zm = (z0 + z1) / 2
        lens(half * math.sqrt(1 - (zm - 18.5) / 11.5), hw - (1.2, 3.2)[i - 5] if i >= 5 else hw, z0, z1)

    # The two ramps over the pool, as OpenStreetMap's footway bridges: up from the street to the Eye and on to the slab.
    def ramp(line, z0, z1, width=4.5):
        n = len(line) - 1
        for i in range(n):
            (a0, o0), (a1, o1) = line[i], line[i + 1]
            d = math.hypot(a1 - a0, o1 - o0)
            na, no = -(o1 - o0) / d * width / 2, (a1 - a0) / d * width / 2
            z = z0 + (z1 - z0) * (i + 0.5) / n
            p.append(part(s.ring([(a0 + na, o0 + no), (a1 + na, o1 + no), (a1 - na, o1 - no), (a0 - na, o0 - no)]),
                          max(0.0, z - 1.0), z + 1.2))
    ramp([(17, 108), (16, 99), (22, 91), (27, 87), (34, 83), (39, 79), (42, 81)], 0.6, 4.0)
    ramp([(16, 99), (28, 93), (37, 89), (45, 84), (51, 77), (53, 81)], 1.0, 4.5)
    ramp([(53, 52), (52, 41), (52, 31)], 4.5, 4.5, 4.0)

    # The ground covered, as OpenStreetMap outlines it: the slab with its west wing, and the Eye.
    ground = s.ring([(93.0, -14.6), (93.0, 30.6), (-114.0, 30.6), (-114.0, -15.3), (-36.9, -15.3), (-36.9, -30.1),
                     (27.8, -30.2), (27.8, -14.5)])
    eye = s.box(-12.0, 59.1, 51.4, 81.6)
    # Its mark: the Eye on its pier, the long slab on its pilotis behind.
    mark = ['....###....',
            '..#######..',
            '.#########.',
            '###########',
            '..#######..',
            '....###....',
            '....###....',
            '###########',
            '#.#.....#.#']
    # Seen from Rua Marechal Hermes, as in the photographs: the camera looks west-north-west at the Eye's long side.
    return {'o': [ground, eye], 'p': p, 'v': 282, 'g': mark}
