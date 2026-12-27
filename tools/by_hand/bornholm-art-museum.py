"""Bornholms Kunstmuseum, Otto Bruuns Plads 1, Gudhjem (Helligdommen): Johan Fogh and Per Foelner's white museum on the
slope above the cliffs, chosen in a competition of 1990 and extended by them in 2003.

A string of low white boxes runs down towards the sea on both sides of an inner street under a bent glass roof. An
octagonal tower with a glass lantern stands at the entrance, the galleries carry rows of roof lights, a glazed cafe
looks on the meadow, and a footbridge on posts goes out to a roofed lookout.

From OpenStreetMap (way 105149211, bridge 934627887, lookout 934627888): the outline, the bridge, the lookout.
From Esri's aerial photograph: the glass street, the roof lights, the tower's place, which roof is which.
The ground falls some 6 m from the entrance to the far galleries while the roofs keep about one level. The map is flat, so
the ground is taken halfway down: the entrance wing is drawn about 3 m taller than it stands, the far galleries about 3 m
shorter, and the roofs keep their true relation to each other.
Estimated from photographs by the entrance doors and from shadows: tower 9 m and entrance wing 3.7 m above the forecourt,
far galleries about 10 m above their own ground, the lantern, the glass ridge, the lookout. Seen: the entrance, the
meadow side, the sea end, the window side, the roofs from the tower.

`along` runs north-east towards the sea (bearing 40), `out` runs south-east to the meadow.
"""
import math


def draw(h):
    b = 40
    s = h.site(b, 55.223546, 14.89399)
    part, box, ring = h.part, s.box, s.ring
    p = []

    def glass(line, w, eave, ridge):
        """A ridged glass roof over a bent line."""
        for (a0, o0), (a1, o1) in zip(line, line[1:]):
            d = math.hypot(a1 - a0, o1 - o0)
            na, no = -(o1 - o0) / d * w, (a1 - a0) / d * w
            t = math.degrees(math.atan2(no, na))
            for m in (1, -1):
                r = ring([(a0, o0), (a1, o1), (a1 + m * na, o1 + m * no), (a0 + m * na, o0 + m * no)])
                p.append([[r], 0, ridge, round(ridge - eave, 2), 'skillion', round((b + t + (0 if m > 0 else 180)) % 360, 1), 0])

    # The entrance wing with its three roof lights, the hall, the tower and its lantern.
    p.append(part(ring([(-50, -.4), (-22, -.4), (-22, 9), (-33.4, 9), (-33.4, 11.9), (-50, 11.9)]), 0, 6.7))
    p.append(part(box(-59.3, -50, 1.7, 11.9), 0, 6.1))
    for a in (-43, -39.3, -35.6):
        p.append(part(box(a - .7, a + .7, 5, 7.4), 6.7, 7.6))
    p.append(part(box(-33.5, -17.5, -6, -.4), 0, 6.4))
    p.append(part(box(-24, -17.5, -15, -6), 0, 6.2))
    t = lambda r: ring([(-28.2 + r * math.cos(math.radians(22.5 + 45 * i)), -9.3 + r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)])
    p.append(part(t(3.6), 0, 12))
    p.append(part(t(1.9), 12, 13.4))
    p.append(part(t(2.9), 12.6, 12.8))
    p.append(part(t(2.1), 13.4, 13.6))

    # The glazed cafe and the short glass ridge behind it.
    p.append(part(box(-25, -11.5, 6, 15.4), 0, 6))
    p.append(part(box(-22, -5.5, -.4, 7.1), 0, 6.8))
    glass([(-21.5, 6), (-11.8, 6)], 1.2, 6.8, 7.8)

    # The row of small rooms on the west side, its round end, and the metal window hoods that stand up from its edge.
    p.append(part(box(-17.5, -3.7, -11.7, -4), 0, 7))
    p.append(part(ring([(-3.7, -10.3), (13.3, -10.5), (18, -7), (18, -2), (9, -4), (-3.7, -4)]), 0, 7.2))
    p.append(part(s.circle(16, -8.6, 2.3, 20), 0, 7.6))
    for a in (-16.3, -12.8, -9.3, -5.8):
        p.append(part(box(a - .6, a + .6, -11.95, -9.2), 5.8, 8.5))
    for a in (-1.2, 2.6, 6.4, 10.2):
        p.append(part(box(a - .6, a + .6, -10.75, -8), 6, 8.7))

    # The inner street under glass, and its later length between the far galleries.
    glass([(-16.5, -2.6), (0, -2.7), (9.5, -1.7), (18.3, .6)], 2.2, 7.2, 8.8)
    p.append(part(ring([(17.5, -3), (40, 2.6), (38.7, 8.6), (29, 7), (17, 4)]), 0, 7.1))
    glass([(24, 2.9), (36.8, 6)], 1.6, 7.3, 8.8)

    # The galleries on the meadow side and at the sea end, with their roof lights.
    p.append(part(box(-5.5, 9.3, -.6, 10), 0, 7.4))
    p.append(part(ring([(2.2, 9.5), (19, 9.5), (18.6, 17.8), (2, 16.7)]), 0, 7.4))
    p.append(part(ring([(9.3, 1.2), (28, 5.7), (26.2, 11.7), (9.3, 7)]), 0, 7.2))
    p.append(part(ring([(19.8, -5.7), (41.7, -.4), (39.9, 6.3), (18.2, .6)]), 0, 7.6))
    p.append(part(ring([(29.9, 6.3), (49, 11.8), (47.2, 18.1), (28.2, 12.3)]), 0, 7.6))
    for a in (-4.4, 2.8):
        for o in (.8, 3.3, 5.8):
            p.append(part(box(a, a + 4.6, o, o + 1.7), 7.4, 8.2))
    for a in (3.6, 11.2):
        for o in (9.7, 12.1, 14.5):
            p.append(part(box(a, a + 5.4, o, o + 1.6), 7.4, 8.2))
    for (a0, o0), (a1, o1), w, z in (((15, 5), (23.5, 7.4), 1.8, 7.2), ((23.6, -3.2), (36, -.2), 1.4, 7.6), ((32, 9.6), (43.4, 12.8), 1.5, 7.6)):
        d = math.hypot(a1 - a0, o1 - o0)
        na, no = -(o1 - o0) / d * w, (a1 - a0) / d * w
        p.append(part(ring([(a0 + na, o0 + no), (a1 + na, o1 + no), (a1 - na, o1 - no), (a0 - na, o0 - no)]), z, z + .6))

    # The footbridge, climbing a little to the roofed lookout.
    look = [s.of(q) for q in ([14.8949661, 55.2239777], [14.8950384, 55.2240296], [14.8950996, 55.2240018], [14.8950273, 55.2239499])]
    ca, co = sum(q[0] for q in look) / 4, sum(q[1] for q in look) / 4
    line = [(48.2, 14.8), s.of([14.8948987, 55.2239187]), s.of([14.894919, 55.2239268]), (ca, co)]
    seg = []
    for q0, q1 in zip(line, line[1:]):
        n = 3 if math.hypot(q1[0] - q0[0], q1[1] - q0[1]) > 12 else 1
        seg += [(tuple(q0[j] + (q1[j] - q0[j]) * k / n for j in (0, 1)), tuple(q0[j] + (q1[j] - q0[j]) * (k + 1) / n for j in (0, 1))) for k in range(n)]
    for k, ((a0, o0), (a1, o1)) in enumerate(seg):
        d = math.hypot(a1 - a0, o1 - o0)
        na, no = -(o1 - o0) / d, (a1 - a0) / d
        z = round(2.4 + k * .45, 2)
        p.append(part(ring([(a0 + na, o0 + no), (a1 + na, o1 + no), (a1 - na, o1 - no), (a0 - na, o0 - no)]), z, z + 1.2))
        p.append(part(s.circle(a1, o1, .15, 8), 0, z))
    for a, o in look:
        a, o = ca + (a - ca) * .7, co + (o - co) * .7
        p.append(part(s.circle(a, o, .15, 8), 0, 7.2))
    p.append(part(ring(look), 7.2, 8.1, .8, 'gabled'))

    outline = ring([(-59.3, 1.7), (-50, 1.7), (-50, -.4), (-33.5, -.4), (-33.5, -6), (-31.6, -7.9), (-31.6, -10.7), (-29.6, -12.7), (-24, -12.7), (-24, -15), (-17.5, -15),
                    (-17.5, -11.7), (-3.7, -11.7), (-3.7, -10.3), (13.3, -10.5), (16, -10.9), (18.3, -8.6), (18.3, -6.1), (41.7, -.4), (39.3, 9), (49, 11.8), (47.2, 18.1), (28.2, 12.3),
                    (19, 9.6), (18.6, 17.8), (2, 16.7), (2.2, 10), (-5.5, 10), (-5.5, 7.1), (-11.5, 7.1), (-11.5, 15.4), (-25, 15.4), (-25, 9), (-33.4, 9), (-33.4, 11.9), (-59.3, 11.9)])
    # From the forecourt: the tower with its lantern, the glass gable, the door and the white wing.
    mark = ['.###.......',
            '#####......',
            '.###.......',
            '.###.......',
            '.###..#....',
            '.###.###...',
            '.##########',
            '.###.##.###',
            '.###.##.###']
    return {'o': [outline], 'p': p, 'v': 350, 'g': mark}
