"""Museo Poldi Pezzoli, Via Manzoni 12, Milan: the family's palace, a 17th-century house enlarged by Francesco Soave and
Simone Cantoni, refitted by Giuseppe Balzaretto from 1846, bombed in 1943 and rebuilt under Ferdinando Reggiori (1951).

Plan: OpenStreetMap's two outlines: the long range on Via Manzoni (66 m) turning into Via Morone, and the block behind
the court. The range on the court's garden side is mapped as one with the houses on Via Morone; the part of it that
closes the court is drawn, because the Lombardy heritage record (LMD80-00454) describes the palace as standing round a
central court with the garden behind; where it ends toward Via Morone is a guess. That record gives the street front
three floors and a mezzanine. The roofs are from the straight-down aerial (Esri World Imagery).

No published height was found. The street front's eaves, about 16 m, are estimated from "Il palazzo che ospita il
Museo Poldi-Pezzoli in via Manzoni, Milano.jpg" (Wikimedia Commons), against people at its foot; the heights behind
the front were seen only from above and are guesses. `along` runs with Via Manzoni, bearing 31 (north-north-east);
`out` runs away from the street, to the garden. The front stands at out = -22.7.
"""


def draw(h):
    s = h.site(31.1, 45.46858, 9.19165)
    part = h.part
    p = [
        # The range on Via Manzoni, and its turn into Via Morone.
        part(s.box(-34.8, 31.5, -22.7, -9.4), 0, 16.0),
        part(s.ring([(-37.2, -11.5), (-34.8, -11.5), (-34.8, -9.8), (-24.8, -9.8), (-25.0, 11.3), (-31.9, 11.4), (-38.0, 13.5),
                     (-38.4, 3.9)]), 0, 16.0),
        # Its deep cornice on brackets, and the course over the shops.
        part(s.box(-35.0, 31.7, -23.7, -22.7), 15.0, 16.4),
        part(s.box(-34.8, 31.5, -22.95, -22.7), 6.6, 7.0),
        # The doorway with the balcony over it.
        part(s.box(-14.6, -10.4, -23.7, -22.7), 6.4, 7.6),
        # Tiled roofs.
        part(s.box(-35.0, 31.5, -23.6, -9.0), 16.4, 20.6, 4.2, 'hipped'),
        part(s.box(-37.4, -24.8, -16.0, 11.4), 16.0, 20.0, 4.0, 'hipped'),
        # Toward the court behind the north half.
        part(s.ring([(-10.4, -9.4), (31.2, -9.8), (25.6, -9.7), (24.9, -2.9), (16.1, -4.0), (10.1, -5.4), (5.3, -6.7), (0.6, -8.2)]), 0, 14.0),
        # The low way with a terrace between the two courts.
        part(s.ring([(-15.5, -9.6), (-10.4, -9.3), (-11.1, 5.8), (-16.6, 5.4)]), 0, 5.0),
        # The block behind the court, and its arm along the garden.
        part(s.ring([(5.3, -6.7), (10.1, -5.4), (16.1, -4.0), (17.9, -3.7), (17.0, 4.7), (22.0, 11.9), (20.9, 17.8), (2.5, 15.4)]), 0, 13.5),
        part(s.ring([(4.4, -6.0), (18.0, -4.4), (17.6, 6.4), (3.4, 4.8)]), 13.5, 16.8, 3.3, 'hipped'),
        part(s.ring([(3.6, 2.2), (21.6, 4.3), (20.9, 17.8), (2.5, 15.4)]), 13.5, 17.0, 3.5, 'hipped'),
        part(s.ring([(17.0, 4.7), (37.2, 7.4), (36.8, 13.1), (22.0, 11.9)]), 0, 8.0),
        # The range that closes the court on the garden side.
        part(s.ring([(-11.1, 5.8), (-0.9, 7.1), (2.0, 7.8), (0.3, 20.0), (-12.3, 18.4)]), 0, 13.0),
        part(s.ring([(-11.1, 5.8), (2.0, 7.6), (0.3, 20.0), (-12.3, 18.4)]), 13.0, 16.4, 3.4, 'hipped'),
    ]
    o = [s.ring([(-34.8, -22.7), (31.5, -22.7), (31.2, -9.8), (25.6, -9.7), (24.9, -2.9), (17.9, -3.7), (17.0, 4.7), (37.2, 7.4),
                 (36.8, 13.1), (22.0, 11.9), (20.9, 17.8), (2.5, 15.4), (1.0, 15.2), (0.3, 20.0), (-12.3, 18.4), (-11.1, 5.8),
                 (-16.6, 5.4), (-15.5, -9.9), (-24.7, -9.7), (-25.0, 11.3), (-31.9, 11.4), (-38.0, 13.5), (-38.4, 3.9),
                 (-37.2, -11.5), (-34.8, -11.5)]),
         s.ring([(-10.4, -9.3), (0.6, -8.2), (5.3, -6.7), (3.5, 7.9), (2.0, 7.8), (-0.9, 7.1), (-11.0, 5.8)])]
    # Its mark: the long front, a row of windows on each floor, and the doorway.
    mark = ['###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # From across Via Manzoni, a little from the Scala side.
    return {'o': o, 'p': p, 'v': 105, 'g': mark}
