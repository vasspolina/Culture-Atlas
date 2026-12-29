"""National Archaeological Museum, Sofia: the former Buyuk (Great) Mosque, 15th century, a museum since the 1900s.

A square stone hall under nine domes, the middle row on a raised body, with a two-storey wing along the north front that
holds the entrance under a stepped, curved gable. Seen: the north front (naim.bg, ermakvagus.com, a stitched view on
Wikipedia), an old photograph of the hall before the present wings (Wikipedia, "NAIM+-1920") and the building from above
(Esri World Imagery). Measured: the outline and the nine domes' places are OpenStreetMap's (way 157740199 and its dome
parts); the front's wall height, 10 m, is OpenStreetMap's tag and agrees with the photographs. Estimated from the
photographs: the raised middle 12 m, middle domes 16.4 m, side domes 14.4 m, gable 12 m. The museum's page says two
more wings were added to the east and south when the National Bank beside it was built; they were seen only from above,
so their roofs follow the aerial and their heights (south-west 11 m, east 7 m) are guesses. The bank is left out.
`along` runs east-north-east with the north front from its west corner, `out` runs from the front to the back.
"""


def draw(h):
    s = h.site(69.3, 42.696556, 23.324272)
    part = h.part
    W, D = 34.3, 43.2
    p = [
        part(s.box(0, W, 7.4, D), 0, 10.0),                  # the hall
        part(s.box(11.2, 22.8, 7.4, D), 10.0, 12.0),         # its raised middle, front to back
        part(s.box(0, W, 0, 7.4), 0, 10.8, 0.8, 'hipped'),   # the north wing
        part(s.box(12.7, 21.5, -0.6, 7.4), 0, 11.0),         # the entrance bay, a little forward
        part(s.box(14.3, 19.9, -0.6, 1.4), 11.0, 11.6),      # its gable: a step, then the curved top
        part(s.box(16.0, 18.2, -0.6, 1.0), 11.6, 12.2, 0.6, 'round'),
        part(s.box(15.8, 18.4, -0.9, -0.6), 0, 3.6),         # the door's stone frame
    ]
    for o in (13.7, 25.1, 36.9):                             # the nine domes on their eight-sided drums
        for a, base, r in ((5.6, 10.0, 5.2), (17.0, 12.0, 5.6), (28.6, 10.0, 5.4)):
            p.append(part(s.circle(a, o, r, 8), base, base + 1.1))
            p.append(part(s.circle(a, o, r - 0.8, 24), base + 1.1, base + 4.4, 3.1, 'dome'))
    # The later wings: south-west, turned to the line of the bank, and the low one on the east side.
    p.append(part(s.ring([(-23.1, 41.8), (-11.9, 60.2), (0.8, 52.5), (-10.4, 34.1)]), 0, 11.0, 2.0, 'hipped'))
    p.append(part(s.ring([(-10.4, 34.1), (0.8, 52.5), (0.0, 43.2), (0.0, 28.4)]), 0, 9.0))
    p.append(part(s.box(W, 45.5, 13.4, 24.0), 0, 7.0, 1.6, 'gabled'))
    ground = [(0, 0), (W, 0), (W, 13.4), (45.5, 13.4), (45.5, 24.0), (W, 24.0), (W, D), (0, D), (0.8, 52.5), (-11.9, 60.2), (-23.1, 41.8), (0, 28.4)]
    # The north front: domes over a long wall with two rows of windows, the gabled entrance in the middle.
    mark = ['....###....',
            '.#.#####.#.',
            '#####.#####',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [s.ring(ground)], 'p': p, 'v': 159, 'g': mark}
