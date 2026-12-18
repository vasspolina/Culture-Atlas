"""Museo Soumaya, Plaza Carso, Boulevard Miguel de Cervantes Saavedra (Fernando Romero / FR-EE, 2011; engineering Ove Arup).

From the photograph from the plaza (Wikimedia Commons, "Museo Soumaya, Ciudad de México, México, 2015-07-18, DD 12.JPG"),
the aerial view during construction ("Ext_06Museo_Soumaya_FREE_Fernando_Romero_EnterprisE_photo_by_Adam_Wiseman.jpg")
and the Wikipedia articles (English and Spanish): one asymmetric body clad in 16,000 hexagonal aluminium tiles, 46 m high
(published), six floors on 28 curved steel columns. It flares out at the ground, pinches to a waist about a third of the
way up, then widens again to a large flat white roof, a rounded parallelogram turned against the base, that overhangs
the plaza. OpenStreetMap draws it as eight stacked floor outlines (way 158035385 and its parts); the outlines are good,
but the topmost part runs from the ground to 46 m and so hides the waist. Here the same outlines are kept as sections
at estimated heights (ground 0, waist about 15 m, roof edge about 41 m: estimated from the photographs) and the body is
built from thin slabs, each blended between the two sections it lies between, with the roof's low crown on top.
The ground outline is OpenStreetMap's. `along` runs east and `out` runs south (bearing 90), in metres from the pin.
"""
import math


def draw(h):
    s = h.site(90)
    part = h.part
    # OpenStreetMap's floor outlines, by the height it gives each, in metres (along, out) about one middle.
    rings = {q[2]: [s.of(p) for p in q[0][0][:-1]] for q in h.mapped['p']}
    ca, co = -1.0, -1.0
    n = 72

    def polar(ring):
        """The ring as its distance from the middle at n even bearings (the outlines are star-shaped about it)."""
        out = []
        for i in range(n):
            t = 2 * math.pi * i / n
            dx, dy = math.cos(t), math.sin(t)
            best = 0.0
            for j in range(len(ring)):
                (x1, y1), (x2, y2) = ring[j], ring[(j + 1) % len(ring)]
                x1, y1, x2, y2 = x1 - ca, y1 - co, x2 - ca, y2 - co
                ex, ey = x2 - x1, y2 - y1
                den = dx * ey - dy * ex
                if abs(den) < 1e-9:
                    continue
                r = (x1 * ey - y1 * ex) / den
                u = (x1 * dy - y1 * dx) / den
                if r > 0 and -1e-9 <= u <= 1 + 1e-9:
                    best = max(best, r)
            out.append(best)
        return out

    # Sections: the height each outline is set at (estimated from the photographs).
    sections = [(0.0, polar(rings[8.5])), (4.0, polar(rings[12.5])), (9.0, polar(rings[16.0])),
                (13.0, polar(rings[20.0])), (17.0, polar(rings[25.5])), (24.0, polar(rings[30.0])),
                (31.0, polar(rings[35.0])), (41.0, polar(rings[46.0]))]

    def at(z):
        for (z0, r0), (z1, r1) in zip(sections, sections[1:]):
            if z0 <= z <= z1:
                f = (z - z0) / (z1 - z0)
                if z0 == 31.0:
                    f = f ** 1.6        # the flare to the roof quickens at the top
                return [a + (b - a) * f for a, b in zip(r0, r1)]
        return sections[-1][1]

    def slab(radii, grow=0.0):
        return s.ring([(ca + (r + grow) * math.cos(2 * math.pi * i / n), co + (r + grow) * math.sin(2 * math.pi * i / n))
                       for i, r in enumerate(radii)])

    p = []
    # The body: slabs, thinner where the curve turns fastest (the foot and the top flare).
    levels = [0, 1.2, 2.5, 4.0, 6.0, 9.0, 13.0, 17.0, 21.0, 24.0, 27.5, 31.0, 34.0, 36.5, 38.5, 40.0, 41.0]
    for z0, z1 in zip(levels, levels[1:]):
        p.append(part(slab(at((z0 + z1) / 2)), z0, z1))
    # The roof: the edge band and the low white crown, to 46 m.
    p.append(part(slab(sections[-1][1], -0.5), 41.0, 46.0, 3.5, 'dome'))
    o = h.mapped['o']
    # Its mark: the flared foot, the waist and the overhanging roof, as seen from the plaza.
    mark = ['....####...',
            '..#######..',
            '.#########.',
            '###########',
            '.#########.',
            '..#######..',
            '...#####...',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########']
    # Seen from the plaza to the north-east, as in the photograph: the camera looks south-west.
    return {'o': o, 'p': p, 'v': 225, 'g': mark}
