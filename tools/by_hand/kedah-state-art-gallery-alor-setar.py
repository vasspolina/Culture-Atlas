"""Kedah State Art Gallery (Balai Seni Negeri), Alor Setar, the former High Court: one long white storey under a tiled roof,
crossed by three gabled wings, each with an arched portico to the front; a columned veranda between them and round the
east end; three domed ventilators on the ridge.

Size, place and plan are OpenStreetMap's outline (66 x 28 m), its porticos, wings and corners included. The roofs' plan is
read on Esri's satellite pictures of 2022 to 2026. No height is published: they are scaled on a photograph of the front
from the middle portico's mapped width of 8.7 m (parapet 7.2 m, gables 9.8, main ridge 11, ventilators 13.8); the veranda's
column spacing comes from the same photograph. The two outer wings are given the middle one's section. The roofs of the
low rear corners are estimates.
`along` runs 111 degrees, with the front, to the east-south-east; `out` runs 201 degrees, away from the front.
"""


def draw(h):
    s = h.site(111.1, 6.118778, 100.365556)
    p = []

    def add(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    WINGS = (-19.1, 3.35, 25.2)
    # The raised floor, the rooms, the long roof with a gable at each end.
    add(-30, 36.2, -10.8, 5.9, 0, 1)
    add(-30, 32.6, -7.4, 5.9, 1, 7)
    add(-30, 33, -7.9, 6.1, 7, 11, 4, 'gabled')
    # The veranda: flat roof with a cornice, columns.
    add(-30, 36.2, -10.8, -7.4, 6, 7.2)
    add(32.6, 36.2, -7.4, 5.9, 6, 7.2)
    add(29.4, 36.4, 1.5, 6.1, 6, 7.2)
    for a in (-29.5, -26.5, -11.1, -7.6, -4.1, 10.8, 14.3, 17.8, 32.7, 35.8):
        add(a - .35, a + .35, -10.7, -10, 1, 6)
    for o in (-7.4, -4.2, -.9, 2.3, 5.5):
        add(35.4, 36.1, o - .35, o + .35, 1, 6)
    for c in WINGS:
        # A crossing wing: walls, cornice, roof ending in a gable at both ends.
        add(c - 4.35, c + 4.35, -7.4, 11.3, 0, 7)
        add(c - 4.35, c + 4.35, -15.8, -7.4, 4.5, 7)
        add(c - 4.7, c + 4.7, -16.1, 11.6, 6.8, 7.2)
        add(c - 4.35, c + 4.35, -15.8, 11.3, 7.2, 9.8, 2.6, 'gabled')
        for q in (-1, 1):
            for a in (1.9, 3.95):
                add(c + q * a - .4, c + q * a + .4, -15.8, -14.9, 0, 4.5)
            add(c + q * 3.95 - .4, c + q * 3.95 + .4, -11.6, -10.8, 0, 4.5)
            for o in (-15.6, 11.1):
                add(c + q * 4.2 - .3, c + q * 4.2 + .3, o - .3, o + .3, 7.2, 8.9)
        # The ventilator over the crossing.
        p.append(h.part(s.circle(c, -.9, 1.05, 12), 9.8, 12.4))
        p.append(h.part(s.circle(c, -.9, 1.2, 12), 12.4, 13.8, 1.4, 'dome'))
    # The low rooms beside the wings at the back, and the steps of the middle door.
    add(16, 20.9, 5.9, 11.5, 0, 6.6)
    add(-14.8, -11.5, 5.9, 11.1, 0, 6.6)
    add(-30.2, -23.4, 5.9, 11, 0, 7.8, 1.4, 'hipped')
    add(1.6, 5.1, 11.3, 13.2, 0, .8)
    outline = [(-30, -10.8), (-23.7, -10.8), (-23.7, -15.6), (-14.5, -15.6), (-14.5, -10.7), (-1, -10.7), (-1, -16), (7.7, -16), (7.7, -11), (20.8, -11),
               (20.8, -15.9), (29.6, -15.9), (29.6, -10.8), (36.2, -10.8), (36.2, 6), (29.4, 6), (29.4, 11.7), (16, 11.7), (16, 6.2), (8, 6.2), (8, 11.4),
               (-1.4, 11.4), (-1.4, 5.9), (-11.5, 5.9), (-11.5, 11.1), (-30.2, 11.1)]
    # The middle portico: the gable, three arches; the veranda's columns on both sides.
    mark = ['.....#.....',
            '...#####...',
            '##.#...#.##',
            '###########',
            '###########',
            '#.#######.#',
            '#.##...##.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###.#.#.###']
    return {'o': [s.ring(outline)], 'p': p, 'v': 201, 'g': mark}
