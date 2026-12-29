"""Toyo Ito Museum of Architecture, Imabari, by Toyo Ito: the Steel Hut on its slope and the Silver Hut below it.

The Steel Hut is made of steel-clad polyhedra with edges 3 m long. Its floors and roofs are taken from the plans and the
section printed in Bauwelt 47/2011, scaled by that edge: every level is 2.45 m, the tower four levels (9.8 m), the
entrance block three, the low rooms with the terrace on top two. The Silver Hut, a rebuilding of Ito's own house, follows the plan in the
same article: columns 3.6 m apart under barrel vaults. Its heights are estimated from the museum's photographs (small vaults 3.9 m, large
vault 5.9 m, store 5.2 m). Both are placed by the aerial picture of Japan's mapping agency and OpenStreetMap's outlines.
The site slopes: the ground is drawn flat, for the Steel Hut at the level of the tower's foot, so its road-side rooms
stand on a base one level high that the hill hides; the base is simplified.
Steel Hut: `along` runs north-east (57 degrees), `out` south-east from the tower to the entrance. Silver Hut: `along`
runs east-south-east (105 degrees), towards the road, `out` runs south.
"""


def hull(pts):
    pts = sorted(set((round(x, 3), round(y, 3)) for x, y in pts))

    def half(q):
        r = []
        for c in q:
            while len(r) > 1 and (r[-1][0] - r[-2][0]) * (c[1] - r[-2][1]) - (r[-1][1] - r[-2][1]) * (c[0] - r[-2][0]) <= 0:
                r.pop()
            r.append(c)
        return r[:-1]
    return half(pts) + half(pts[::-1])


def draw(h):
    s = h.site(57, 34.2138865, 132.9503912)
    L = 2.45

    def m(pts):
        """Points of the printed roof plan (80 units to 3 m) in metres from the middle of the entrance block."""
        return [((x - 1254) / 26.7, (y - 594) / 26.7) for x, y in pts]

    def hexagon(x, y):
        return [(x - 80, y), (x - 40, y - 69), (x + 40, y - 69), (x + 80, y), (x + 40, y + 69), (x - 40, y + 69)]

    def solid(low, high, base, n=3):
        """A polyhedron between a floor and a ceiling one level above it, cut in n slices."""
        a, b, q = m(low), m(high), []
        for i in range(n):
            t = (i + 0.5) / n
            q.append(h.part(s.ring(hull([(x * (1 - t) + u * t, y * (1 - t) + v * t) for x, y in a for u, v in b])), round(base + L * i / n, 2), round(base + L * (i + 1) / n, 2)))
        return q

    foot = [(1173, 223), (1334, 223), (1374, 293), (1294, 433), (1214, 433), (1133, 293)]
    waist = [(1214, 478), (1294, 478), (1374, 618), (1334, 687), (1173, 687), (1133, 618)]
    crown = [(1173, 502), (1334, 502), (1374, 571), (1294, 711), (1214, 711), (1133, 571)]
    p = []
    # The tower: widest at the foot, a triangle at the neck, opening again to a six-sided roof.
    p += solid(foot, hexagon(1254, 316), 0)
    p += solid(hexagon(1254, 316), [(1174, 270), (1334, 270), (1254, 409)], L)
    p += solid([(1174, 270), (1334, 270), (1254, 409)], [(1214, 293), (1294, 293), (1254, 362)], 2 * L)
    p += solid([(1214, 293), (1294, 293), (1254, 362)], hexagon(1254, 316), 3 * L)
    # The low rooms under the terrace.
    p += solid(hexagon(1374, 386), [(1334, 270), (1414, 270), (1494, 409), (1254, 409)], L)
    p += solid(hexagon(1254, 455) + hexagon(1374, 525), [(1254, 409), (1494, 409), (1374, 618), (1214, 478)], L)
    p += solid(hexagon(1374, 664), [(1374, 618), (1334, 687), (1414, 687)], L)
    # The entrance block, wider at the waist.
    p += solid(hexagon(1254, 594), waist, L)
    p += solid(waist, crown, 2 * L)
    # The base under the road-side rooms.
    p.append(h.part(s.ring(m([(1214, 390), (1334, 317), (1414, 317), (1454, 386), (1454, 525), (1414, 720), (1334, 720), (1294, 655), (1214, 655), (1180, 594), (1180, 455)])), 0, L))

    b = h.site(105, 34.213437, 132.950407)

    def at(x0, x1, y0, y1):
        """A piece of the printed plan (143 units to a bay of 3.6 m) in metres."""
        return ((477 - y1) / 39.7 + 1.2, (477 - y0) / 39.7 + 1.2, (x0 - 208) / 39.7 - 9.3, (x1 - 208) / 39.7 - 9.3)

    def vault(x0, x1, y0, y1, spring, top, base=0, across=0):
        q = h.part(b.box(*at(x0, x1, y0, y1)), base, top, round(top - spring, 2), 'round')
        q[6] = across
        return q

    p += [
        # Towards the road: the open bays under one wide and two small vaults, and the long closed room.
        vault(732, 938, 257, 411, 2.4, 4.4, 2.3, 1),
        vault(589, 732, 257, 411, 2.4, 3.9, 2.3),
        vault(446, 589, 257, 411, 2.4, 3.9, 2.3),
        vault(303, 446, 257, 543, 2.4, 3.9),
        # Towards the sea: the great vault over the court, the kitchen and the store.
        vault(446, 732, 407, 697, 2.9, 5.9, 2.7),
        vault(732, 881, 543, 697, 2.6, 4.1),
        vault(208, 446, 543, 697, 2.9, 5.2, 0, 1),
    ]
    for x, y in ((452, 263), (589, 263), (732, 263), (932, 263), (932, 405), (452, 405), (589, 405), (732, 405), (732, 543), (589, 690), (726, 690)):
        p.append(h.part(b.box(*at(x - 6, x + 6, y - 6, y + 6)), 0, 2.8 if y > 400 else 2.4))
    o1 = s.ring(m([(1173, 223), (1334, 223), (1414, 270), (1494, 409), (1454, 480), (1454, 664), (1414, 734), (1334, 734), (1294, 711), (1214, 711), (1173, 687),
                   (1133, 618), (1133, 571), (1174, 455), (1200, 410), (1133, 293)]))
    q = [(303, 257), (938, 257), (938, 411), (732, 411), (732, 543), (881, 543), (881, 697), (208, 697), (208, 543), (303, 543)]
    o2 = b.ring([((477 - y) / 39.7 + 1.2, (x - 208) / 39.7 - 9.3) for x, y in q])
    mark = ['####.......',
            '####.......',
            '.##...####.',
            '.##...#####',
            '.###.######',
            '###########',
            '#####.####.',
            '####...##..']
    return {'o': [o1, o2], 'p': p, 'v': 57, 'g': mark}
