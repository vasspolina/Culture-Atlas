"""Musee d'art et d'histoire de Meudon, 11 rue des Pierres: the house of Armande Bejart, one of the oldest in Meudon,
16th century, museum since 1943 (museum's and ministry's pages; listed as PA00088121).

Known from its garden: three ranges round a court that opens south, a square slate-roofed tower at the end of each side
range, a carriage passage through the middle range from the street. Towards the street: the plain long front with its
archway and a taller corner house on the left.

Measured: roof heights and slopes from IGN's LiDAR HD, as absolute heights less one level, the street at the archway
(118.5 m); the court lies within half a metre of it. The street falls two metres towards the east end, so the corner
house stands that much taller there than drawn. Outline from OpenStreetMap, moved up to 1.5 m north where the survey and
IGN's aerial both show the street wall. Scaled from photographs: the east tower, whose slates the survey misses (eaves
11.2, top 13.5 m, against the measured eaves beside it), the west tower's eaves, the passage (2.6 m wide, 2.9 m high).
Estimated: widths of the three dormers of the west range.
Left out: garden walls and steps, chimneys, the neighbour's greenhouse behind the west range, sculptures.

Frame: h.site(356) at 48.8061, 2.23472: `along` runs north from the garden to the street, `out` east.
"""


def draw(h):
    s = h.site(356, 48.8061, 2.23472)
    P, r, x = h.part, s.ring, s.box

    def sl(edge, line, low, high, base=0):      # a block under one sloping roof, `low` at the edge, `high` at the line
        q = s.slope(edge, line, low, high)
        q[1] = base
        if line[0] == line[1]:
            q[0] = [r([*edge, line[0]])]
        return q

    def at(p, q, o):                            # the point of the line p-q at `out` o
        return (p[0] + (q[0] - p[0]) * (o - p[1]) / (q[1] - p[1]), o)
    south, ridge, north = [(26.9, 4.3), (25.4, 26.7)], [(31.6, 4.3), (30.6, 26.7)], [(35.9, 4.3), (34.6, 26.7)]
    bays = []
    for a, b, base in ((4.3, 18.2, 0), (18.2, 20.8, 2.9), (20.8, 26.7, 0)):
        mid = [at(*ridge, a), at(*ridge, b)]
        bays += [sl([at(*south, a), at(*south, b)], mid, 7.1, 10.9, base), sl([at(*north, a), at(*north, b)], mid, 7.5, 10.9, base)]
    top = [(23.6, 29.8), (32.4, 29.8)]
    p = [
        *bays,
        # west range and its tower, three dormers on the court
        sl([(17.5, 1.7), (28.5, 3.5)], [(17.1, 4.5), (28.5, 6.2)], 7.6, 11),
        sl([(16.7, 6.6), (28.2, 8.6)], [(17.1, 4.5), (28.5, 6.2)], 8.3, 11),
        *[P(r([(a, o - 1.7), (a + 1.3, o - 1.5), (a + 1.1, o), (a - .2, o - .2)]), 7.5, 10.4, .8, 'gabled') for a, o in ((19, 7), (22, 7.5), (25, 8))],
        P(r([(13.1, .7), (17.6, 1.4), (16.8, 6.7), (12.3, 5.9)]), 0, 14.6, 2.9, 'pyramidal'),
        # east range and its tower
        sl([(12.4, 27.9), (23.6, 27.3)], [(12.4, 30.3), (23.6, 30.1)], 6.9, 9.3),
        sl([(12.6, 33.4), (23.6, 33)], [(12.4, 30.3), (23.6, 30.1)], 6.8, 9.3),
        P(r([(7.9, 28.5), (12.9, 28.2), (13.2, 33.4), (7.5, 33.7)]), 0, 13.5, 2.3, 'pyramidal'),
        # corner house: ridge towards the street, hipped there; a wing and a low lean-to on its far side
        sl([(23.6, 26.7), (34.8, 26.7)], top, 9, 10.6),
        sl([(23.8, 33.1), (35.2, 33.4)], top, 8.3, 10.6),
        sl([(34.8, 26.7), (35.2, 33.4)], [top[1], top[1]], 8.7, 10.6),
        P(x(26.3, 29.5, 30.5, 35), 0, 10.3, 1.3, 'gabled'),
        sl([(29.6, 33.4), (29.6, 38)], [(33.2, 33.4), (33, 37)], 6.6, 8.2),
    ]
    outer = [(13.1, .7), (28.5, 3.5), (28.5, 4.3), (35.9, 4.3), (34.6, 26.7), (35.2, 33.4), (33.2, 33.4), (33, 37), (29.6, 38), (29.5, 35), (26.3, 35), (26.3, 33),
             (7.5, 33.7), (7.9, 28.5), (23.6, 27.3), (25.4, 26.7), (26.7, 8.3), (12.3, 5.9)]
    # the two towers either side of the court, the passage in the middle
    return {'o': [r(outer)], 'p': p, 'v': 356, 'g': [
        '.#.......#.',
        '###.....###',
        '###.....###',
        '#.#.....#.#',
        '###########',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#####.#####',
        '#####.#####']}
