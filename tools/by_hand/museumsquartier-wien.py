"""MuseumsQuartier Wien: the former imperial stables (Hofstallungen, Johann Bernhard Fischer von Erlach and Joseph
Emanuel Fischer von Erlach, finished 1725; culture quarter by Ortner & Ortner, opened 2001), Museumsplatz 1, Vienna.

The record is the whole quarter. The three museums in its main court have their own spaces and drawings
(leopold-museum.py, mumok.py, kunsthalle-wien.py, which includes the winter riding hall), so this file draws only the
old stables round them: the 355 m front on Museumsplatz, the wings of the two side courts, the oval rear wing behind
the Kunsthalle and the curved corner wing to Mariahilfer Strasse. The pin stands in the main court, about 10 m behind
the centre block.

Measured: the plan, from OpenStreetMap (relation 1937535 and its parts 1044740453 and 1044740454) laid over the City
of Vienna's 2025 aerial photograph; the wings follow the red roofs in that photograph, not OpenStreetMap's single
outline, which also takes in terraces and the small houses on Breite Gasse (left out). Heights: 28 m for the centre
block, 21 m for the sections beside it and 18 m for the front are OpenStreetMap's; scaling a Wikimedia Commons
photograph of the front (2025) by the block's 41 m width gives 27.5, 21.7 and 17.6 m, so they are kept. The eaves
(21, 15 and 13 m), the balustrade and the shallow pediments over the pavilions are read off the same photograph.
Estimated from the aerial views: the side courts at the front's height, the rear wing at 13 m, the corner wing at 20 m.
`along` runs along the Museumsplatz front from its north corner south-east; `out` runs square to it, south-west into
the courts.
"""
import math


def draw(h):
    s = h.site(143.75, 48.204819, 16.3577062)
    p = []

    def wing(ring, top, roof, shape='gabled'):
        p.append(h.part(ring, 0, top, roof, shape))

    # The long front, either side of the centre.
    wing(s.box(0, 132.7, 0.3, 12.6), 18, 5)
    wing(s.box(221.8, 354.9, 1.2, 13.2), 18, 5)
    # Its four pedimented pavilions, just proud of the wall.
    for a, o in ((25, 0), (121, 0), (233.5, 0.9), (335, 0.9)):
        for half, top in ((10.5, 13.6), (7.5, 14.6), (4.5, 15.6), (1.5, 16.6)):
            p.append(h.part(s.box(a - half, a + half, o - 0.5, o + 3), 0 if half == 10.5 else top - 1, top))
    # The sections beside the centre block.
    wing(s.box(132.7, 156.4, -2.1, 16.1), 21, 6, 'hipped')
    wing(s.box(197.8, 221.8, -1.9, 16.9), 21, 6, 'hipped')
    # The centre block: walls, three-bay projections front and back, attic balustrade, hipped roof behind it.
    p.append(h.part(s.box(156.4, 197.8, -4.2, 18.9), 0, 21))
    p.append(h.part(s.box(169.9, 184.2, -5.4, -4.2), 0, 21.6))
    p.append(h.part(s.box(170.6, 184.6, 18.9, 19.6), 0, 21.6))
    p.append(h.part(s.box(156.4, 197.8, -4.2, -3.4), 21, 23))
    p.append(h.part(s.box(170.5, 183.6, -4.9, -3.4), 21, 24))
    p.append(h.part(s.box(159.5, 194.7, -2.4, 18.0), 21, 28, 7, 'hipped'))
    # The north court.
    wing(s.box(0.1, 12.5, 12.6, 62.8), 18, 5)
    p.append(h.part(s.box(-4.7, 0.1, 23.4, 38.4), 0, 14))
    wing(s.box(48.1, 62.6, 12.6, 88.2), 18, 5)
    wing(s.box(12.0, 48.1, 62.6, 74.3), 18, 5)
    wing(s.box(-4.6, 9.2, 62.8, 90.5), 18, 5)
    wing(s.ring([(9.1, 84.7), (48.2, 98.8), (45.0, 107.5), (7.0, 93.5)]), 14, 4)
    # The south court (Fuerstenhof), its long wing running on behind the Leopold Museum.
    wing(s.box(292.3, 307.5, 13.2, 109.0), 18, 5)
    wing(s.box(343.1, 354.7, 13.2, 63.1), 18, 5)
    wing(s.box(307.5, 354.7, 63.0, 75.5), 18, 5)
    # The curved corner wing.
    for q in ([(354.9, 1.1), (379.6, 27.7), (366.9, 35.0), (354.7, 20.0)],
              [(379.6, 27.7), (388.6, 49.1), (374.0, 50.1), (366.9, 35.0)],
              [(388.6, 49.1), (393.8, 74.9), (379.8, 78.2), (374.0, 50.1)]):
        wing(s.ring(q), 20, 5)
    # The rear wing: straight ends and an oval sweep round the Kunsthalle, the tiled roof stepped to its ridge.
    wing(s.box(63.8, 125.5, 97.7, 109.7), 13, 3.5)
    wing(s.box(229.2, 279.4, 98.0, 110.0), 13, 3.5)
    for inset, lo, hi in ((0, 0, 9.5), (1.3, 9.5, 10.7), (2.6, 10.7, 11.9), (3.9, 11.9, 13)):
        r0, r1 = 25.4 + inset, 35.2 - inset
        left = [(150.9, 98 + r1), (203.8, 98 + r1)]
        p.append(h.part(s.arc(150.9, 98, r0, r1, 90, 180, 14), lo, hi))
        p.append(h.part(s.ring([(150.9, 98 + r0), (203.8, 98 + r0)] + left[::-1]), lo, hi))
        p.append(h.part(s.arc(203.8, 98, r0, r1, 0, 90, 14), lo, hi))
    # The ground the drawn wings stand on: the two court blocks with the front, and the rear wing.
    front = s.ring([(0, 0), (132.7, 0.3), (132.7, -2.1), (156.4, -2.1), (156.4, -4.2), (197.8, -4.2), (197.8, -1.9),
                    (221.8, -1.9), (221.8, 1.2), (354.9, 1.1), (379.6, 27.7), (388.6, 49.1), (393.8, 74.9),
                    (379.8, 78.2), (374, 50.1), (366.9, 35), (354.7, 20), (354.7, 75.5), (307.5, 75.5), (307.5, 109),
                    (292.3, 109), (292.3, 13.2), (221.8, 13.2), (221.8, 16.9), (197.8, 18.9), (156.4, 18.9),
                    (156.4, 16.1), (132.7, 16.1), (132.7, 12.6), (62.6, 12.6), (62.6, 88.2), (48.1, 88.2),
                    (48.1, 74.3), (9.2, 74.3), (9.1, 84.7), (48.2, 98.8), (45, 107.5), (-4.6, 90.5), (-4.6, 62.8),
                    (0.1, 62.8)])
    def sweep(r, d0, d1, a):
        return [(a + r * math.cos(math.radians(d0 + (d1 - d0) * i / 12)), 98 + r * math.sin(math.radians(d0 + (d1 - d0) * i / 12))) for i in range(13)]
    rear = s.ring([(63.8, 97.7), (125.5, 98)] + sweep(25.4, 180, 90, 150.9) + sweep(25.4, 90, 0, 203.8)
                  + [(279.4, 98), (279.4, 110), (239, 110)] + sweep(35.2, 0, 90, 203.8) + sweep(35.2, 90, 180, 150.9)
                  + [(115.7, 109.7), (63.8, 109.7)])
    # Its mark: the centre block with its hipped roof between the lower wings, the arched gate in the middle.
    mark = ['....###....',
            '...#####...',
            '..#######..',
            '..#.#.#.#..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#####.#####',
            '#.#.#.#.#.#',
            '#####.#####']
    # Seen from Museumsplatz, looking south-west at the front.
    return {'o': [front, rear], 'p': p, 'v': 234, 'g': mark}
