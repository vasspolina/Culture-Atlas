"""Casa de la Cultura Ecuatoriana, Quito, the "Edificio de los Espejos": a great egg-shaped ring of mirror glass on columns.

Inside the ring stand the Agora under its white dome and the box of the Teatro Nacional.
Measured: the outline of the ring, of the theatre and of the dome is OpenStreetMap's and agrees with the Esri satellite view.
Photographs on Wikimedia Commons show the glass front from the east, the concrete front from the north-east, and the dome and
the theatre from a distance. No height was found: they are scaled from a person at the foot of the front (ring 19 m, its open
ground storey 5 m, theatre 27 m), and the dome (28.5 m) is judged against the theatre behind it. The number of columns and
of roof pyramids is reduced. The Museo Nacional del Ecuador (MuNa) is in this same building. The older white palace and the
Teatro Prometeo to the west are other buildings and are left out. `along` runs north, `out` east.
"""
import math

RING = [(55.9, -55.6), (47.1, -59.0), (31.6, -60.8), (10.6, -61.1), (-3.9, -59.6), (-20.5, -56.2), (-35.9, -50.8), (-53.2, -41.9), (-66.6, -31.1),
        (-76.8, -20.9), (-85.8, -8.4), (-89.9, 2.3), (-90.7, 13.9), (-88.9, 27.3), (-83.2, 39.4), (-71.5, 51.3), (-53.3, 59.7), (-40.6, 61.2),
        (-16.4, 61.2), (3.9, 59.7), (18.0, 54.8), (38.5, 45.1), (56.2, 34.2), (68.3, 23.8), (77.0, 14.2), (80.9, 6.4), (83.4, -3.2),
        (84.9, -13.8), (83.9, -21.9), (80.1, -32.0), (75.2, -41.0), (66.8, -48.4)]
THEATRE = [(9.1, -17.0), (20.9, 19.4), (34.7, 14.7), (65.2, 18.7), (68.6, -2.5), (65.6, -14.5), (62.5, -22.4), (58.2, -30.8), (50.3, -42.2), (43.8, -48.7), (22.1, -23.7)]


def draw(h):
    s = h.site(0)
    p = []
    ca, co = -3.0, 0.0
    inner = lambda f: [(ca + (a - ca) * f, co + (o - co) * f) for a, o in RING]

    def add(ring, base, top, roof=0, shape='', *holes):
        p.append([[ring, *holes], base, top, roof, shape, None, 0])

    # The ring: open below, glass above, a parapet round the roof.
    add(s.ring(inner(0.89)), 0, 5.2)
    add(s.ring(RING), 5.2, 18.2)
    add(s.ring(RING), 18.2, 19.0, 0, '', s.ring(inner(0.98)))
    for a, o in inner(0.965)[::2]:
        add(s.box(a - 0.7, a + 0.7, o - 0.7, o + 0.7), 0, 5.2)
    # The theatre, with the high corner of its stage house.
    add(s.ring(THEATRE), 18.2, 27.0)
    add(s.ring([(52.0, 17.0), (65.2, 18.7), (66.6, 10.0), (64.8, 10.0)]), 27.0, 29.0)
    # The dome of the Agora.
    dome = s.ring([(-27.5 + 33 * math.sin(math.radians(t)), 8 + 39 * math.cos(math.radians(t))) for t in range(0, 360, 10)])
    add(dome, 17.0, 28.5, 10.0, 'dome')
    # The small pyramids on the roof, thick on the south and east.
    for t in range(-60, 216, 12):
        x = math.radians(t)
        # the point of the ring in this direction, drawn in
        a, o = min(RING, key=lambda q: abs(math.atan2(math.sin(math.atan2(-(q[0] + 10), q[1]) - x), math.cos(math.atan2(-(q[0] + 10), q[1]) - x))))
        a, o = ca + (a - ca) * 0.9, co + (o - co) * 0.9
        if ((a + 27.5) / 36) ** 2 + ((o - 8) / 42) ** 2 > 1:
            add(s.box(a - 2.6, a + 2.6, o - 2.6, o + 2.6), 18.2, 20.4, 2.2, 'pyramidal')
    # Its mark: the dome and the theatre over the curved band of glass on its columns.
    mark = ['........##.',
            '...###..###',
            '..#####.###',
            '.######.###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '.#..#.#..#.',
            '.#..#.#..#.']
    # Seen from the park to the east: the mirror front, the theatre at the right.
    return {'o': [s.ring(RING)], 'p': p, 'v': 262, 'g': mark}
