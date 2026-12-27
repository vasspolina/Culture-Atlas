"""Museo y Centro Cultural Presidente Pedro Aguirre Cerda, Pocuro, Calle Larga, Chile.

An old adobe farmhouse: one long tiled house with a corridor on posts, and round its yard a single-storey range that
follows the bend of the road, entered through a red gatehouse with a gable and an arched door.
Measured: the roofs and their ridges, from the Esri satellite picture (places are given below in tile pixels, 0.12 m each,
from the tile's middle); OpenStreetMap maps only the plot. Seen in photographs (Flickr): the gate and the street side from
the northeast, the yard, the corridor of the house. Estimated from the doors and people in them: every height.
Where the gate stands along the street is read from the photographs and the paved forecourt, to within a few metres.
`along` runs east, `out` runs south.
"""


def draw(h):
    s = h.site(90, -32.8693, -70.6160)
    q = lambda *pts: s.ring([((x - 500) * 0.12, (y - 500) * 0.12) for x, y in pts])
    p = []

    def slope(ring, base, top, roof, down):          # one side of a tiled roof, falling towards `down`
        p.append([[ring], base, top, roof, 'skillion', down, 0])

    outer = [(238, 618), (335, 328), (512, 320), (715, 378), (822, 552), (750, 772)]
    ridge = [(287, 632), (374, 380), (508, 373), (680, 421), (775, 561), (717, 756)]
    inner = [(335, 648), (408, 432), (505, 427), (645, 463), (728, 570), (684, 740)]
    down = [289, 357, 16, 58, 108]                   # the compass bearing each outer slope falls to
    for i, d in enumerate(down):
        slope(q(outer[i], outer[i + 1], ridge[i + 1], ridge[i]), 0, 5.6, 2.2, d)
        slope(q(ridge[i], ridge[i + 1], inner[i + 1], inner[i]), 0, 5.6, 2.4, (d + 180) % 360)
    # The gatehouse: a gable towards the street, over the range's roof.
    slope(q((602, 334), (630, 342), (612, 402), (584, 394)), 0, 6.9, 1.2, 286)
    slope(q((630, 342), (658, 350), (640, 410), (612, 402)), 0, 6.9, 1.2, 106)
    # The house in the yard: thick walls, and the roof carried out over a corridor on posts along its north side.
    p.append(h.part(q((478, 480), (672, 550), (652, 612), (458, 548)), 0, 3.4))
    slope(q((484, 458), (682, 530), (668, 573), (470, 503)), 3.2, 6.0, 2.6, 20)
    slope(q((470, 503), (668, 573), (652, 615), (456, 549)), 3.2, 6.0, 2.4, 200)
    for i in range(9):
        x, y = 487 + i * 23.8, 461 + i * 8.7
        p.append(h.part(q((x, y), (x + 3, y + 1), (x + 2, y + 4), (x - 1, y + 3)), 0, 3.3))
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '###########',
            '###########',
            '##.#...#.##',
            '####...####',
            '####...####']
    o = q(*outer, *reversed(inner))
    house = q((484, 458), (682, 530), (652, 615), (456, 549))
    return {'o': [o, house], 'p': p, 'v': 215, 'g': mark}
