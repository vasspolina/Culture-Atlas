"""Hammana Artist House, Hammana, Mount Lebanon: a large rock-faced stone house of three storeys under a red tiled hipped
roof, a two-tier columned porch with carved balustrades on its garden side, and a lower wing with a glazed bay.

A small old house, enlarged with added floors for the residency that opened in 2017 (its founder's account, press).
Sources: the Esri satellite view (plan; OpenStreetMap maps no building here) and one photograph of the west, garden side
(Agenda Culturel's BAM guide), which matches the roof, porch, gable and dormers from above.
Measured from the satellite view, to about 1 m: the plan. Estimated: heights, scaled from the porch's width in the
photograph (eaves 12.1 m, ridge 15.6 m, wing 8.1 m to the eaves). The street side is seen only from above; its ground is
probably higher than the garden's, and its dormers are given the height of the garden one.
`along` runs north, `out` runs east, both from the pin.
"""


def draw(h):
    s = h.site(0)
    b = lambda e0, e1, n0, n1: s.box(n0, n1, e0, e1)
    p = [
        h.part(b(-2.9, 9.3, -17.4, 1.5), 0, 15.6, 3.5, 'hipped'),     # south body
        h.part(b(-2.9, 7.2, -3.0, 6.3), 0, 15.0, 2.9, 'hipped'),      # north body
        h.part(b(-5.4, 6.2, 6.3, 12.0), 0, 10.4, 2.3, 'hipped'),      # lower north wing
        h.part(b(-8.1, -5.4, 8.6, 12.0), 0, 9.3, 1.2, 'hipped'),      # its glazed bay
        h.part(b(-2.9, 1.2, -2.3, 0.5), 12.1, 15.2, 2.6, 'gabled'),   # pointed gable over the porch
        h.part(b(-2.6, 0.2, -10.2, -8.4), 12.1, 14.3),                # garden dormer
        h.part(b(-0.6, 1.6, -13.2, -11.6), 12.1, 14.3),
        # porch: three decks with balustrades, on columns
        h.part(b(-6.7, -2.9, -4.2, 2.4), 2.2, 3.7),
        h.part(b(-6.7, -2.9, -4.2, 2.4), 6.9, 8.3),
        h.part(b(-6.7, -2.9, -4.2, 2.4), 11.6, 13.2),
        h.part(b(-4.0, -2.9, -11.6, -7.8), 7.0, 8.2),                 # small balcony beside it
    ]
    for n in (-4.1, 1.8):
        for e in (-6.6, -3.4):
            p.append(h.part(b(e, e + 0.5, n, n + 0.5), 0, 11.6))
    for e, n in ((7.0, -1.7), (7.0, -5.3), (7.2, -10.1)):             # street dormers
        p.append(h.part(b(e, e + 1.8, n - 0.9, n + 0.9), 12.1, 14.0))
    p.append(h.part(b(4.6, 6.2, 1.8, 3.6), 12.1, 14.0))
    p.append(h.part(b(4.8, 6.6, -16.6, -14.4), 12.1, 14.0))           # south dormer
    o = s.ring([(-17.4, -2.9), (-17.4, 9.3), (1.5, 9.3), (1.5, 7.2), (6.3, 7.2), (6.3, 6.2), (12.0, 6.2), (12.0, -8.1),
                (8.6, -8.1), (8.6, -5.4), (6.3, -5.4), (6.3, -2.9), (2.4, -2.9), (2.4, -6.7), (-4.2, -6.7), (-4.2, -2.9)])
    return {'o': [o], 'p': p, 'v': 90, 'g': [
        '....#......',
        '...###.###.',
        '..#########',
        '..#########',
        '.#.#.#.#.#.',
        '#..#####.##',
        '####.#.####',
        '#..#####.##',
        '####.#.####',
        '#.##.#.##.#',
    ]}
