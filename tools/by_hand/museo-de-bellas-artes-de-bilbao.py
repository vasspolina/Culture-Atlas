"""Museo de Bellas Artes de Bilbao, Museo plaza 2, on the edge of the Doña Casilda Iturrizar park.

Three buildings and a roof over them: the brick and stone building of 1945 (Fernando Urcola and Gonzalo Cárdenas), an L of
a long north range, its entrance on Museo plaza facing Euskadi plaza, and a gallery wing running south along the park; the
glass and steel building of 1970 (Álvaro Líbano and Ricardo Beascoa) to the south-east; the link and service block of 2001
(Luis María Uriarte) between them; and Agravitas (Foster + Partners with Luis María Uriarte, opened October 2026), a steel
volume carried on V-shaped columns over a glazed atrium in the old court between the 1945 and 1970 buildings,
cantilevering over the 1945 wing toward the park.

Sources: OpenStreetMap's footprint (way 28211432, drawn after the extension: its west bulge with rounded corners is the
cantilever's outline); Foster + Partners' ground and gallery plans, north-south section and east elevation (ArchDaily);
photographs of the finished building on Metalocus (from Museo plaza, from the east garden and from the park). Published
(Metalocus project data): the new volume about 46 m by 68 m, 24 m overall, the atrium 11 m high, the top gallery 6 m high
and about 45 m by 30 m, a main span of 55 m, terraces 6.5 m wide on the west and north and 1.5 m on the east and south.
Estimated from the section and elevation at about 6.5 px/m: the 1945 walls about 9.5 m with low tile roofs to about
12 m, the 1970 building 12.5 m, the levels inside the new volume. Plan positions are scaled from Foster's ground plan,
fitted to the OpenStreetMap footprint (they agree to a metre or two).

`along` runs north-north-east (bearing 17) up the long axis, from the 1970 building's south end (along = -58) to the 1945
range's entrance front on Museo plaza (along = 63); `out` runs east-south-east, from the park (out = -41 at the
cantilever's edge) to the garden and the houses on the east (out = 32).
"""


def draw(h):
    s = h.site(17)
    part = h.part

    def rounded(a0, a1, o0, o1, r, n=5):
        import math
        pts = []
        for ca, co, d0 in ((a1 - r, o1 - r, 0), (a0 + r, o1 - r, 90), (a0 + r, o0 + r, 180), (a1 - r, o0 + r, 270)):
            for i in range(n + 1):
                t = math.radians(d0 + 90 * i / n)
                pts.append((ca + r * math.cos(t), co + r * math.sin(t)))
        return s.ring(pts)

    p = []
    # 1945: the north range along Museo plaza under one low hipped tile roof, as the photographs from the plaza show it.
    p.append(part(s.box(44.0, 63.3, -26.0, 32.0), 0, 12.0, 2.5, 'hipped'))
    # The stone entrance bay in the middle of the plaza front.
    p.append(part(s.box(63.3, 64.8, -1.5, 9.0), 0, 10.2))
    # 1945: the gallery wing running south along the park, its tile roof under the new volume's cantilever.
    p.append(part(s.box(4.0, 44.0, -25.0, -6.0), 0, 11.0, 2.0, 'hipped'))
    # The glazed front on the park side, between the wing and the western V columns.
    p.append(part(s.box(4.0, 42.0, -33.0, -25.0), 0, 10.0))
    # 1970: the long glass and steel block on the east, two tall storeys.
    p.append(part(s.box(-58.2, -1.0, 10.5, 32.2), 0, 12.5))
    # 2001: the link and service block between the 1970 building and the 1945 wing.
    p.append(part(s.box(-22.0, -1.0, -26.0, 10.5), 0, 12.5))
    # Agravitas. The glazed atrium in the old court, 11 m to its ceiling, open to the garden on the east.
    p.append(part(s.box(1.0, 44.0, -6.0, 25.0), 0, 11.5))
    # The lower deck: the thick rounded slab over the atrium, the wing and the cantilever toward the park.
    p.append(part(rounded(-1.0, 46.0, -41.0, 26.0, 5.0), 11.5, 14.5))
    # The glazed terrace level, set back under the upper slab.
    p.append(part(rounded(1.0, 44.0, -38.5, 24.0, 4.0), 14.5, 17.5))
    # The upper slab, as wide as the deck: the floor of the sculpture terraces.
    p.append(part(rounded(-1.0, 46.0, -41.0, 26.0, 5.0), 17.5, 18.4))
    # The top gallery, column-free, ribbed, its corners rounded; set back 6.5 m from the north and west edges.
    p.append(part(rounded(3.0, 39.5, -34.5, 24.5, 4.0), 18.4, 24.0))

    # The ground the building covers, as OpenStreetMap outlines it (with the cantilever's bulge on the park side).
    o = [[-2.9381794, 43.266071], [-2.9374973, 43.2659211], [-2.9375648, 43.2657597], [-2.9376411, 43.2657774],
         [-2.9377904, 43.2653999], [-2.9377206, 43.2653823], [-2.9378613, 43.2650401], [-2.9379284, 43.2648767],
         [-2.9381773, 43.2649289], [-2.9380396, 43.2652385], [-2.9384861, 43.2653435], [-2.9384086, 43.2655203],
         [-2.9383807, 43.2655519], [-2.9384354, 43.2655494], [-2.9385206, 43.265566], [-2.9385316, 43.2655995],
         [-2.938394, 43.2659205], [-2.9383545, 43.2659319], [-2.938249, 43.2659051], [-2.9381794, 43.266071]]
    # Its mark: the new volume from the garden, the top gallery over two slabs on two V columns.
    mark = ['..#######..',
            '..#######..',
            '###########',
            '.#.......#.',
            '###########',
            '.#...#...#.',
            '..#.#.#.#..',
            '...#...#...',
            '###########']
    # Seen from Museo plaza and the north-east, as in the photographs: the 1945 front with the new volume rising behind.
    return {'o': [o], 'p': p, 'v': 205, 'g': mark}
