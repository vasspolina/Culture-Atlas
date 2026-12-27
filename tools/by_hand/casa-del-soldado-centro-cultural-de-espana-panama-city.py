"""Casa del Soldado, Centro Cultural de España, on the Paseo Esteban Huertas, Casco Antiguo, Panama City.

A white house beside the arbour walk on the old sea wall: two storeys, with a balustraded roof terrace at the south end,
a flat roof at the north end, and between them a third-storey room under a flat, wide-eaved roof. A low wall with a
curved top screens the stair head on the terrace.

Seen in two photographs from the walk, looking north-west at the south end, one of the entrance side at night, and from
above. The north and west sides were seen only from above. Plan measured on Esri World Imagery (0.06 m a pixel) and set by
the neighbouring buildings; OpenStreetMap's outline has the same size and shape but lies about 4 m further north than
its neighbours do. Heights are estimates, none is published: scaled by the balustrade (taken as 1 m) and measured from
the walk (terrace 8.2 m, room 12 m). The low part on the west side is a guess.

Points are pixels of an enlarged crop of that aerial picture (x east, y south, 0.021 m each); `P` turns them to metres
(along north, out east).
"""


def draw(h):
    s = h.site(0)
    p = []

    def P(x, y):
        return (9.8 - y * 0.021, -9.3 + x * 0.021)

    def quad(pts, base, top, roof=0, shape=''):
        p.append(h.part(s.ring([P(*q) for q in pts]), base, top, roof, shape))

    def wall(x0, y0, x1, y1, base, top, t=11):
        """A thin wall along a line, t pixels to its inner (right-hand) side."""
        dx, dy = x1 - x0, y1 - y0
        n = (dx * dx + dy * dy) ** 0.5
        nx, ny = -dy / n * t, dx / n * t
        quad([(x0, y0), (x1, y1), (x1 + nx, y1 + ny), (x0 + nx, y0 + ny)], base, top)

    body = [(180, 360), (375, 210), (865, 950), (430, 1215), (345, 930), (430, 880), (520, 935), (330, 680), (262, 670)]
    quad(body, 0, 7.8)
    quad([(262, 670), (330, 680), (520, 935), (430, 880), (345, 930)], 0, 3.6)
    # The cornice under the south terrace and its balustrade: rail, and piers with gaps between.
    quad([(338, 926), (430, 872), (520, 930), (752, 786), (876, 952), (426, 1226)], 7.8, 8.2)
    for x0, y0, x1, y1 in ((752, 790, 865, 950), (865, 950, 430, 1215), (430, 1215, 345, 930)):
        wall(x0, y0, x1, y1, 8.95, 9.2)
        k = 4 if x0 == 752 else 9 if x0 == 865 else 5
        for i in range(k):
            f0, f1 = (i + 0.0) / k, (i + 0.45) / k
            wall(x0 + (x1 - x0) * f0, y0 + (y1 - y0) * f0, x0 + (x1 - x0) * f1, y0 + (y1 - y0) * f1, 8.2, 8.95)
    # The flat roof at the north end, inside a low parapet.
    wall(180, 360, 375, 210, 7.8, 8.6)
    wall(375, 210, 500, 400, 7.8, 8.6)
    wall(262, 670, 180, 360, 7.8, 8.6)
    # The third-storey room and its wide flat roof.
    quad([(285, 565), (480, 452), (715, 790), (522, 905), (300, 640)], 7.8, 11.4)
    quad([(246, 535), (482, 402), (762, 790), (520, 940), (262, 655)], 11.4, 11.9)
    # The curved wall at the stair head, stepping down towards the room.
    quad([(365, 915), (412, 888), (424, 908), (377, 935)], 8.2, 10.6)
    quad([(412, 888), (440, 885), (470, 905), (424, 912)], 8.2, 10.3)
    quad([(440, 885), (510, 928), (500, 946), (430, 903)], 8.2, 9.7)
    # Its mark: the south end from the walk, the room over the terrace.
    mark = ['....#######',
            '.....#####.',
            '.##..#.##..',
            '.###.#.##..',
            '#.#.#.#.##.',
            '##########.',
            '#..##..###.',
            '##########.',
            '#..##..###.',
            '##########.']
    # From the open end of the walk: the camera looks north-north-west.
    return {'o': [s.ring([P(*q) for q in body[:5]])], 'p': p, 'v': 338, 'g': mark}
