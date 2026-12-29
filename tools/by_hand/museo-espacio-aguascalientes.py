"""Museo Espacio, Aguascalientes: two brick railway workshops in line under saw-tooth roofs, with a new concrete porch.

Once the joinery and pattern shop of the railway works; opened as a museum in 2016. The outline is OpenStreetMap's (160 m
by 39 m). The teeth (six in the north hall, four in the south one, 15 m each) are read off Esri's aerial picture, the
shape of a tooth from a photograph from the south-west: a gentle rise to the south, a steep glazed step that faces north,
and a long slope down again. The same photograph shows the concrete porch and the steel screen in front of the brick.
No height is published: the valleys (8 m), ridges (11 m) and porch (7.6 m) follow from people under the porch in the
photograph, good to about 1.5 m. The screen is seen along the west side; its exact length is an estimate.

`along` runs up the halls, bearing 344; `out` runs east-north-east. Zero is the south-west corner.
"""


def draw(h):
    s = h.site(344, 21.891444 - 110.3 / 111320, -102.28124 + 11.0 / 103290)
    p = []

    def hall(a0, a1, o0, o1, n):
        t = (a1 - a0) / n
        for i in range(n):
            a = a0 + i * t
            p.append([[s.box(a, a + 0.69 * t, o0, o1)], 0, 11.0, 3.0, 'skillion', 164, 0])
            p.append([[s.box(a + 0.69 * t, a + t, o0, o1)], 0, 9.1, 1.1, 'skillion', 344, 0])

    hall(0, 62.2, 0, 40.2, 4)
    hall(69.2, 160.3, 0.8, 39.9, 6)
    # The low link between the halls.
    p.append(h.part(s.box(62.2, 69.2, 13, 39), 0, 4.0))
    # The porch: a concrete frame, open in front.
    p.append(h.part(s.box(13.5, 28.5, -9.5, 0), 6.6, 7.6))
    p.append(h.part(s.box(13.5, 14.3, -9.5, 0), 2.0, 6.6))
    p.append(h.part(s.box(27.7, 28.5, -9.5, 0), 0, 6.6))
    # The steel screen before the west wall.
    for a0, a1, o in ((0, 13.5, 0), (28.5, 62.2, 0), (69.2, 160.3, 0.8)):
        p.append(h.part(s.box(a0, a1, o - 1.0, o - 0.4), 2.2, 7.8))
    o = [s.ring([(0, 0), (62.2, 0), (62.2, 13), (69.2, 13), (69.2, 0.8), (160.3, 0.8), (160.3, 39.9), (0, 40.2)])]
    mark = ['..#....#...',
            '.###..###..',
            '####.#####.',
            '###########',
            '###########',
            '#.#######.#',
            '#.#.....#.#',
            '#.#.....#.#',
            '###.....###']
    # Seen from the south-west, with the porch in front.
    return {'o': o, 'p': p, 'v': 50, 'g': mark}
