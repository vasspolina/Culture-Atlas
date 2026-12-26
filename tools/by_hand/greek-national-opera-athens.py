"""Greek National Opera, in the Stavros Niarchos Foundation Cultural Center, Kallithea, Athens (Renzo Piano Building
Workshop with Betaplan, 2016).

The opera is the south-western of the center's two buildings and carries the great flat canopy; the National Library,
across the Agora to the north-east, is another institution's building and is left out, as are the park and the car park.

Sources: OpenStreetMap way 376880079 (which draws the opera and the library in one outline; the opera's part is used); the
architect's plan at the Agora level, the section through the canopy's edge and the photographs on rpbw.com (from the canal,
from the park, from the Agora); an Esri World Imagery view from above. Published: the canopy is 100 x 100 m; on the section
its middle line is at +41.25, its top at +44.50, and the terrace under it at +32.00. The columns stand 12.6 m in from the edge.
Estimated: how far the building stands inside the canopy, the fall of its roof towards the Agora (to about 24 m, from the
canal photograph), the plinth and the side wing (about 20 m), the glazed room on the roof, the mast (about 28 m above the
canopy). The plan has the levels from the Agora; the canal photograph agrees with that within a metre or two.
`along` runs up the canal to the north-east (bearing 45.2); `out` runs towards the canal.
"""


def draw(h):
    s = h.site(45.2, 37.94, 23.6915)
    part = h.part
    p = []

    def fall(a0, a1, o0, o1, base, top, low):      # a roof that comes down towards the Agora
        p.append([[s.box(a0, a1, o0, o1)], base, top, top - low, 'skillion', 45.2, 0])

    # The main block, its roof coming down from 32 m to 24 m; the service end behind it; the slanted wing on the road side.
    fall(-76, 10, -30, 62, 0, 32.0, 24.0)
    p.append(part(s.box(-80, 6, -38, -30), 0, 22.0))
    p.append(part(s.ring([(-76, -30), (-76, 68), (-90, 68), (-95, -30)]), 0, 20.0))
    # The canal front: the plinth, and the wall that comes down beside the outside stair.
    p.append(part(s.box(-76, -52, 62, 68), 0, 20.0))
    p.append([[s.box(-52, -14, 62, 68)], 0, 19.0, 18.0, 'skillion', 45.2, 0])
    # The lift tower on the Agora, up to the terrace.
    p.append(part(s.box(10, 14.5, 26, 32), 0, 34.0))
    # The glazed room (the Lighthouse) under the canopy.
    p.append(part(s.box(-52, -10, 2, 40), 26.0, 37.5))
    # The canopy's columns: a square of 75 m, and an inner row each side.
    c0, c1, q0, q1 = -82.0, 18.0, -28.0, 72.0
    a = [c0 + 12.6 + i * 74.8 / 6 for i in range(7)]
    o = [q0 + 12.6 + i * 74.8 / 6 for i in range(7)]
    spots = [(x, y) for x in a for y in o if x in (a[0], a[-1]) or y in (o[0], o[-1])]
    spots += [(a[2], o[1]), (a[4], o[1]), (a[2], o[5]), (a[4], o[5])]
    for x, y in spots:
        p.append(part(s.circle(x, y, 0.55, 8), 21.0, 40.0))
    # The canopy: a thin edge, a shallow belly below it and a shallow rise above it.
    def sheet(inset, z0, z1):
        p.append(part(s.box(c0 + inset, c1 - inset, q0 + inset, q1 - inset), z0, z1))
    sheet(12, 40.0, 40.6)
    sheet(5, 40.6, 41.0)
    sheet(0, 41.0, 41.6)
    sheet(4, 41.6, 42.4)
    sheet(12, 42.4, 43.4)
    sheet(24, 43.4, 44.1)
    sheet(36, 44.1, 44.5)
    p.append(part(s.circle(-32, 22, 0.5, 8), 44.5, 72.0))
    outline = s.ring([(-90, 68.5), (12.8, 68.5), (15.0, -30), (6, -30), (6, -38), (-80, -38), (-80, -30), (-95, -30)])
    mark = ['.....#.....',
            '.....#.....',
            '.....#.....',
            '###########',
            '..#..#..#..',
            '..#.###.#..',
            '#######....',
            '##########.',
            '##.#.#.#.#.',
            '##.#.#.#.#.',
            '##########.']
    # Seen across the canal, as in the best-known photographs, turned a little so that the canopy shows its depth.
    return {'o': [outline], 'p': p, 'v': 325, 'g': mark}
