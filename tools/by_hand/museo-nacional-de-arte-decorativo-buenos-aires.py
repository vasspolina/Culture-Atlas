"""Museo Nacional de Arte Decorativo, Buenos Aires: the Errazuriz Alvear palace on Avenida del Libertador, a French stone block
with a columned and pedimented front, a slate mansard behind its balustrade and a glass roof over the great hall.

By Rene Sergent, begun about 1911 and finished in 1918 (Wikipedia). Position: OpenStreetMap's outline; the hall's roof, the
light wells, the slate dome at the east end and the round bay below it are read off the Esri satellite view. Shapes are from
photographs on Wikimedia Commons of the avenue front (two) and the garden fronts (two). No height is published: they are
measured on a straight-on photograph of the avenue front against its mapped width of 40 m, from the pavement (cornice 15.8 m,
balustrade 17.4, tip of the pediment 19.4), and are good to about a metre. The terrace and raised garden are not drawn. The
height of the round bay is a guess. The lower wing to the west is another institution's (Academia Nacional de Bellas Artes)
and is left out. `along` runs with the avenue to the east-south-east, `out` away from it.
"""


def draw(h):
    s = h.site(109.4, -34.5827, -58.4009)
    p = []

    def flat(a0, a1, o0, o1, base, top):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    body = [(-39.5, -16.3), (0.8, -16.3), (2.6, -14.4), (2.6, 1.9), (1.7, 14.0), (-8.6, 14.0), (-8.6, 10.6), (-27.0, 10.6), (-27.0, 13.4), (-39.7, 13.4)]
    p.append(h.part(s.ring(body), 0, 15.0))
    # The cornice, and the balustrade on it.
    flat(-40.0, 2.4, -16.8, 10.6, 15.0, 15.8)
    for a0, a1, o0, o1 in ((-39.6, 1.6, -16.4, -15.9), (-39.6, -39.1, -15.9, 13.4), (1.6, 2.1, -15.0, -8.4), (-39.1, -27.0, 12.9, 13.4)):
        flat(a0, a1, o0, o1, 15.8, 17.3)
    # The slate mansard on the four sides, and the flat roof within.
    p.append(h.part(s.box(-37.8, 0.2, -14.6, -6.8), 15.8, 18.9, 3.1, 'mansard'))
    p.append(h.part(s.box(-37.8, -29.0, -6.8, 12.0), 15.8, 18.9, 3.1, 'mansard'))
    p.append(h.part(s.box(-8.0, 0.6, -6.8, 13.0), 15.0, 18.6, 3.6, 'mansard'))
    # The great hall's roof with its glass.
    flat(-26.3, -12.6, -6.6, 6.4, 15.0, 18.6)
    p.append(h.part(s.box(-24.0, -13.0, -4.4, 4.6), 18.6, 20.6, 2.0, 'hipped'))
    # The middle of the avenue front: four columns, the pediment, the groups of figures at its sides.
    for i in range(4):
        a = -24.6 + i * 4.0
        p.append(h.part(s.circle(a, -17.0, 0.65, 12), 3.8, 14.4))
    flat(-26.0, -11.2, -18.0, -16.0, 0, 3.8)
    flat(-26.0, -11.2, -17.9, -15.4, 14.4, 16.2)
    for i in range(6):
        flat(-25.7 + i * 1.12, -11.5 - i * 1.12, -17.9, -14.6, 16.2 + i * 0.53, 16.2 + (i + 1) * 0.53)
    for a in (-27.6, -9.6):
        flat(a - 1.3, a + 1.3, -16.6, -15.0, 15.8, 19.3)
    # The east end: the block under the slate dome with its finial, and the round bay.
    flat(2.6, 9.3, -8.4, 2.1, 0, 15.8)
    p.append(h.part(s.box(2.2, 9.6, -8.6, 2.3), 15.8, 20.2, 4.4, 'dome'))
    flat(5.6, 6.2, -3.5, -2.9, 20.0, 21.4)
    p.append(h.part(s.ring([(9.3, 2.2), (11.0, 2.2), (13.0, 1.6), (14.6, 0.0), (15.1, -1.7), (14.6, -3.4), (13.0, -5.0), (11.0, -5.6), (9.3, -5.6)]), 0, 7.5))
    outline = body[:3] + [(2.6, -8.4), (9.3, -8.4), (9.3, -5.6), (11.0, -5.6), (13.0, -5.0), (14.6, -3.4), (15.1, -1.7), (14.6, 0.0), (13.0, 1.6), (11.0, 2.2), (2.6, 2.1)] + body[4:]
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###########']
    # Seen from across the avenue.
    return {'o': [s.ring(outline)], 'p': p, 'v': 199, 'g': mark}
