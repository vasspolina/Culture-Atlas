"""Museo Nazionale del Bargello, Florence: the Palazzo del Bargello (Palazzo del Popolo, begun 1255, attributed by
Vasari to Lapo Tedesco; top storey of the front block added 1340 to 1345 by Neri di Fioravante; wings round the
courtyard raised 1316 to 1320; restored 1859 to 1865 by Francesco Mazzei; museum since 1865).

It fills the whole block between Via del Proconsolo (west), Via Ghibellina (north), Via dell'Acqua (east) and Via della
Vigna Vecchia (south). There is no mapped file; the outline, the courtyard, the light well, the front block and the
Torre Volognana are taken from OpenStreetMap (relation 1461750, building parts 361442657 and 361442658, fetched from the
OSM API on 19 Dec 2026), which match the photographs. Sources for the massing: Wikimedia Commons photographs of the
corner on Piazza San Firenze (from the south-west, two views), of the tower with the entrance at its foot, of the
Via Ghibellina side, and of the courtyard; Italian and English Wikipedia.

Published: the tower's height, 57 m (it.wikipedia; also tagged in OSM). Estimated from the photographs: the front
block to the top of its merlons 33.5 m (walls 29.5 m, a corbelled gallery band to 31 m, merlons above), the three
lower wings round the courtyard 25 m with merlons to 27.5 m on the two street sides, the tower's corbelled belfry
parapet from 52 m. Merlons are fewer and larger than the real ones.

`along` runs north-north-east up Via del Proconsolo (bearing 11), from the south-west corner on Piazza San Firenze
(along -22.5) to the tower (along 10 to 18); `out` runs east-south-east, from the Proconsolo front (out -32) to Via
dell'Acqua (out 30 to 35). The courtyard lies between out -13.4 and 6.4; the front block is the strip west of it.
"""
import math


def draw(h):
    s = h.site(11)
    part = h.part

    def ring(pts):
        return s.ring(pts)

    # From OpenStreetMap, in (along, out).
    outer = [(-22.5, -32.0), (16.8, -32.9), (17.8, -25.3), (18.8, -11.7), (21.9, 30.1), (-13.9, 35.2),
             (-22.0, -12.8)]
    court = [(7.6, -13.2), (-11.7, -13.5), (-10.3, -3.8), (-8.8, 6.4), (9.0, 6.3)]
    well = [(10.8, 17.9), (-0.3, 17.5), (0.5, 23.6), (11.0, 22.2)]
    front = [(18.8, -11.7), (7.6, -13.2), (-11.7, -13.5), (-22.0, -12.8), (-22.5, -32.0), (10.2, -32.0),
             (11.2, -24.4), (17.8, -25.3)]
    tower = [(16.8, -32.9), (17.8, -25.3), (11.2, -24.4), (10.2, -32.0)]
    north = [(7.6, -13.2), (18.8, -11.7), (21.9, 30.1), (11.2, 31.6), (11.0, 22.2), (10.8, 17.9), (9.0, 6.3)]
    east = [(9.0, 6.3), (10.8, 17.9), (-0.3, 17.5), (0.5, 23.6), (11.0, 22.2), (11.2, 31.6), (-9.3, 34.5),
            (-8.8, 6.4)]
    south = [(-22.0, -12.8), (-11.7, -13.5), (-10.3, -3.8), (-8.8, 6.4), (-9.3, 34.5), (-13.9, 35.2)]

    def grow(pts, d):
        """The ring pushed out by about d metres from its centre (for the corbelled bands)."""
        ca = sum(a for a, o in pts) / len(pts)
        co = sum(o for a, o in pts) / len(pts)
        out = []
        for a, o in pts:
            r = math.hypot(a - ca, o - co)
            out.append((a + (a - ca) * d / r * 1.4, o + (o - co) * d / r * 1.4))
        return out

    p = []
    # The front block of 1255 on Via del Proconsolo, with its corbelled gallery band.
    p.append(part(ring(front), 0, 29.5))
    p.append(part(s.box(-23.1, 10.2, -32.6, -12.6), 29.5, 31.0))
    p.append(part(s.box(10.2, 19.4, -25.0, -11.1), 29.5, 31.0))
    # The three lower wings round the courtyard.
    p.append(part(ring(north), 0, 25.0))
    p.append(part(ring(east), 0, 25.0))
    p.append(part(ring(south), 0, 25.0))
    # The Torre Volognana at the corner of Via del Proconsolo and Via Ghibellina: shaft, corbelled parapet, merlons.
    p.append(part(ring(tower), 0, 52.0))
    p.append(part(ring(grow(tower, 0.6)), 52.0, 55.0))
    tw = grow(tower, 0.6)
    for i in range(4):
        a0, o0 = tw[i]
        a1, o1 = tw[(i + 1) % 4]
        for t in (0.0, 0.5):
            a, o = a0 + (a1 - a0) * t, o0 + (o1 - o0) * t
            # a small block at a corner and at the middle of each side, pulled a little inwards
            ca, co = sum(x for x, y in tw) / 4, sum(y for x, y in tw) / 4
            a, o = a + (ca - a) * 0.12, o + (co - o) * 0.12
            p.append(part(s.box(a - 0.6, a + 0.6, o - 0.6, o + 0.6), 55.0, 57.0))

    def merlons(p0, p1, n, base, top, inward):
        """n merlons along the edge p0 to p1, each 1.6 m long and 0.9 m deep, on the side `inward` (+1 left, -1 right)."""
        (a0, o0), (a1, o1) = p0, p1
        L = math.hypot(a1 - a0, o1 - o0)
        ua, uo = (a1 - a0) / L, (o1 - o0) / L
        na, no = -uo * inward, ua * inward
        for i in range(n):
            c = (i + 0.5) / n * L
            ca, co = a0 + ua * c, o0 + uo * c
            q = [(ca - ua * 0.8, co - uo * 0.8), (ca + ua * 0.8, co + uo * 0.8),
                 (ca + ua * 0.8 + na * 0.9, co + uo * 0.8 + no * 0.9), (ca - ua * 0.8 + na * 0.9, co - uo * 0.8 + no * 0.9)]
            p.append(part(ring(q), base, top))
    # The front block: the Proconsolo front, the Piazza San Firenze end, and the short Via Ghibellina side.
    merlons((-23.1, -32.6), (10.2, -32.6), 9, 31.0, 33.5, 1)
    merlons((-23.1, -12.6), (-23.1, -32.6), 5, 31.0, 33.5, 1)
    merlons((19.4, -25.0), (19.4, -11.1), 3, 31.0, 33.5, 1)
    # The lower wings on Via Ghibellina and on Via della Vigna Vecchia.
    merlons((18.8, -11.7), (21.9, 30.1), 9, 25.0, 27.5, 1)
    merlons((-22.0, -12.8), (-13.9, 35.2), 10, 25.0, 27.5, -1)

    mark = ['.#.#.......',
            '.###.......',
            '.#.#.......',
            '.###.......',
            '.###.#.#.#.',
            '.#########.',
            '.#########.',
            '.#########.',
            '.##.#.#.##.',
            '.#########.',
            '.#########.']
    # From Piazza San Firenze, looking north-north-east at the corner, with the tower behind on the left.
    return {'o': [ring(outer), ring(court), ring(well)], 'p': p, 'v': 35, 'g': mark}
