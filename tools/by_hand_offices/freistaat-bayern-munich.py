"""Bayerische Staatskanzlei, Franz-Josef-Strauß-Ring 1, Munich: the domed middle of the Bavarian Army Museum (Ludwig von
Mellinger, 1905) between two glass wings (Diethard Siegert and Reto Gansser, 1993).

The plan is OpenStreetMap's outline (way 124911353), 190 m long; its middle 30 by 34 m, its wings 27 m deep.
Published: 52 m high (structurae.net). Photographs: Wikimedia Commons, "Bayerische Staatskanzlei", from the Hofgarten: a flight of
steps, six columns before the wall, a cornice, an attic storey, a square stage with a gable to each side under a round drum, the
dome, a lantern; an aerial photograph for the wings: a rounded glass hall along the garden, offices behind, a stone frame at each end.
Estimated: every height below the top, from the photographs' proportions; the depth of the halls; the storeys of the offices behind.
`along` runs north-northeast with the building, `out` east-southeast; the Hofgarten is on the `out` < 0 side.
"""


def draw(h):
    s, part, p = h.site(19, 48.14233, 11.582719), h.part, []
    # The wings.
    for a0, a1, e0, e1, f in ((15.2, 86.9, 86.9, 97.6, -12.0), (-81.1, -15.5, -91.9, -81.1, -10.8)):
        p.append(part(s.box(a0, a1, f, 15), 0, 4.6))
        p.append(part(s.box(a0, a1, f + 0.8, 3.5), 4.6, 21.6, 6.5, 'round'))
        for z in range(4):
            p.append(part(s.box(a0, a1, 3.5, 15), round(4.6 + 3.5 * z, 1), round(8.1 + 3.5 * z, 1)))
        p.append(part(s.box(a0, a1, 3.5, 11.5), 18.6, 20.6))
        # The stone frame at the end: two walls and a lintel, open between them.
        p.append(part(s.box(e0, e1, f - 1.8, 16.4), 0, 4.6))
        p.append(part(s.box(e0 + 1.2, e1 - 1.2, f - 0.4, 15), 4.6, 17.6))
        p.append(part(s.box(e0, e1, f - 1.8, f + 0.6), 4.6, 17.6))
        p.append(part(s.box(e0, e1, 14, 16.4), 4.6, 17.6))
        p.append([[s.box(e0, e1, f - 1.8, 16.4), s.box(e0 + 1.6, e1 - 1.6, f + 0.6, 14)], 17.6, 19.4, 0, '', None, 0])
    # The steps and the plinth.
    for i in range(4):
        p.append(part(s.box(-13.5, 13.5, -26 + 2.1 * i, -16), round(1.1 * i, 1), round(1.1 * (i + 1), 1)))
    p.append(part(s.box(-15.4, 15.4, -17, 17), 0, 4.6))
    # The middle: the wall behind the columns, in two storeys.
    p += [part(s.box(-15, 15, -13.6, 16.6), 4.6, 13), part(s.box(-15, 15, -13.6, 16.6), 13, 21.6)]
    for a in (-13.4, -8.4, -3.0, 3.0, 8.4, 13.4):
        p.append(part(s.circle(a, -15.4, 0.85, 14), 4.6, 21.6))
    p += [part(s.box(-15.4, 15.4, -16.9, 17), 21.6, 23), part(s.box(-16.4, 16.4, -17.9, 18), 23, 24.2)]
    p.append(part(s.box(-14.6, 14.6, -15.6, 16.2), 24.2, 29.6))
    p.append(part(s.box(-15.2, 15.2, -16.2, 16.8), 29.6, 30.6))
    # The square stage, a low gable to each side, and the drum.
    p.append(part(s.box(-10.6, 10.6, -10.6, 10.6), 30.6, 33.8))
    p.append(part(s.box(-11, 11, -4.6, 4.6), 30.6, 36.8, 3, 'gabled'))
    p.append(part(s.box(-4.6, 4.6, -11, 11), 30.6, 36.8, 3, 'gabled'))
    p.append(part(s.circle(0, 0, 10.0, 40), 33.8, 36.2))
    p.append(part(s.circle(0, 0, 9.2, 40), 36.2, 45.8, 9.6, 'dome'))
    p += [part(s.circle(0, 0, 2.6, 16), 45.2, 46.2), part(s.circle(0, 0, 1.9, 16), 46.2, 49), part(s.circle(0, 0, 2.2, 16), 49, 49.5),
          part(s.circle(0, 0, 1.8, 16), 49.5, 52, 2.5, 'dome')]
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#####...',
            '..#######..',
            '###########',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': h.mapped['o'] if h.mapped else [s.box(-92, 97.8, -14, 16)], 'p': p, 'v': 88, 'g': mark}
