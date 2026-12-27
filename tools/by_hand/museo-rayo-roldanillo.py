"""Museo Rayo, Calle 8 #8-53, Roldanillo (designed by Leopoldo Gout, 1972; opened 20 January 1981).

Eight octagonal concrete modules with walls that lean inwards, low glazed galleries between three pairs of them, round a
garden and a brick path. From the Colombian film commission's photographs of the entrance, the garden and the path, two
visitors' photographs, and Esri's aerial picture, which gives the place and the width of every module (roofs about 9 m
across, white, one with a round opening). OpenStreetMap maps one flat outline; it is kept as the ground. No height is
published: about 7 m to the top of the walls is an estimate from the entrance door and the known width of a face. The walls'
lean (about 1.2 m over their height) is read from the photographs. The long low hall to the north is drawn from the aerial
and the mapped outline only, its height a guess. `along` runs east and `out` runs south, in metres from the pin.
"""
import math


def draw(h):
    s = h.site(90)
    part = h.part
    turn = math.radians(8.5)     # the street grid's turn from east, clockwise

    def ring(pts):               # points given as (east, north)
        return s.ring([(e, -n) for e, n in pts])

    def octagon(e, n, apothem):
        r = apothem / math.cos(math.pi / 8)
        return ring([(e + r * math.cos(math.pi / 8 + i * math.pi / 4 - turn), n + r * math.sin(math.pi / 8 + i * math.pi / 4 - turn)) for i in range(8)])

    # Centres at the ground: the aerial's roof centres, moved back by the picture's lean.
    m = {'nw': (-28.8, 9.3), 'a': (-4.8, 5.1), 'b': (8.7, 3.5), 'east': (32.7, 0.0), 'door': (-18.7, -4.8),
         'd': (-32.1, -14.4), 'f': (-34.0, -27.6), 'g': (-22.0, -29.1)}
    p = []
    for k, (e, n) in m.items():
        for i in range(4):
            p.append(part(octagon(e, n, 5.7 - 0.33 * i), 1.75 * i, 1.75 * (i + 1)))
        p.append(part(octagon(e, n, 4.3), 7.0, 7.7, 0.7, 'cone'))
    p.append(part(octagon(*m['g'], 1.1), 7.0, 7.9))      # the round opening in one roof
    # The glazed galleries: from the entrance module to its two neighbours, and between the two on the path.
    for q, r in (('door', 'a'), ('door', 'd'), ('a', 'b')):
        (x0, y0), (x1, y1) = m[q], m[r]
        d = math.hypot(x1 - x0, y1 - y0)
        nx, ny = -(y1 - y0) / d * 1.7, (x1 - x0) / d * 1.7
        p.append(part(ring([(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)]), 0, 3.1))
    # The long hall to the north: a tiled end and a white roof.
    p.append(part(ring([(2.4, 12), (11, 11), (12.6, 22.5), (3.6, 23.4)]), 0, 4.2))
    p.append(part(ring([(3.6, 23.4), (12.6, 22.5), (15.6, 43), (5.6, 43.6)]), 0, 4.0))
    o = ring([(-34.5, 21.4), (-6.5, 17.2), (-2.3, 45.2), (13.3, 42.9), (8.9, 13.6), (38.9, 9.2), (35.1, -15.9), (-13.7, -9.2),
              (-20.4, -45.1), (-43.3, -40.5)])
    # Its mark: one leaning module with its door, and a gallery on each side.
    mark = ['...#####...',
            '...#####...',
            '..#######..',
            '..#######..',
            '..#######..',
            '..#######..',
            '####...####',
            '#.##...##.#',
            '####...####']
    # Seen over the garden and the path, all eight modules in sight: the camera looks west-north-west.
    return {'o': [o], 'p': p, 'v': 300, 'g': mark}
