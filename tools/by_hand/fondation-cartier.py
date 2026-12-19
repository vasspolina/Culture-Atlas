"""Fondation Cartier pour l'art contemporain, 2 place du Palais-Royal, Paris (Grand Hotel du Louvre, 1852 to 1855,
later the Grands Magasins du Louvre and from 1978 the Louvre des Antiquaires; refitted by Jean Nouvel, opened 25 October
2025).

The foundation left Nouvel's glass building on the boulevard Raspail in 2025 for the lower floors (basement, ground
floor, entresol) of this Second Empire block, which fills the whole island between the place du Palais-Royal, the rue
Saint-Honore, the rue de Marengo and the rue de Rivoli, opposite the Louvre. The offices above are not the foundation's,
but from the street the building is the block, so the block is drawn. The record's pin (48.864, 2.337) lies in the
Palais-Royal, about 230 m north-west of the building; the file matched to it was the Palais-Royal, and is not used.

Sources: the OpenStreetMap building (way 53825316, Wikidata Q20504538) for the outline, and its building parts for the
four inner courts; the museum node of the foundation (2 place du Palais-Royal) inside it; the photograph of the place du
Palais-Royal front on Wikimedia Commons (Louvre des antiquaires, 28 May 2017): an arcade of two storeys (ground floor and
entresol), three storeys of stone with balconies, and a curved zinc mansard with dormers, its ends rounded. Published:
the block's streets, the 1852 to 1855 date, the 150 m of glazed shopfronts. Estimated from the photograph by counting
storeys: arcade 8 m, cornice 19.5 m, mansard top 23.5 m; the arcade depth (4 m on the Rivoli side, 4 to 5 m on the
place) from the gap between the building and its parts in OpenStreetMap; the glass roofs over the courts at 9 m, and
the cross wings between the courts at full height, are guesses.

`along` runs east-south-east down the rue de Rivoli from the corner with the place du Palais-Royal (0) to the rue de
Marengo (152); `out` runs square to it, its negative side north-north-east, so the block lies between out = 0 (the
Rivoli front) and out = -47 to -57 (the rue Saint-Honore). The place du Palais-Royal front is the west end, along = 0 to
-4.6.
"""

OUTLINE = [(152.5, -0.3), (0.0, 0.0), (-0.4, -3.9), (-2.3, -22.9), (-4.6, -46.7), (0.1, -47.0), (86.9, -53.6),
           (108.3, -55.2), (138.0, -57.5), (145.9, -51.1), (146.6, -45.4), (148.8, -28.5), (152.0, -3.7)]
# The block behind the arcades (OpenStreetMap's building part), and its four courts.
CORE = [(3.7, -4.0), (2.2, -22.0), (0.1, -47.0), (86.9, -53.6), (108.3, -55.2), (138.0, -57.5), (145.9, -51.1),
        (146.6, -45.4), (148.8, -28.5), (152.0, -3.7)]
COURTS = [[(10.4, -32.1), (10.8, -10.5), (29.9, -10.9), (29.4, -32.5)],
          [(44.6, -32.5), (44.8, -13.0), (64.3, -13.0), (64.2, -34.4)],
          [(79.8, -34.5), (79.7, -12.6), (99.6, -12.7), (99.6, -36.6)],
          [(115.3, -37.5), (115.4, -12.8), (134.0, -12.8), (130.8, -39.1)]]
ARCADE, CORNICE, TOP = 8.0, 19.5, 23.5


def draw(h):
    s = h.site(116.3, 48.862209, 2.3371472)
    part = h.part
    p = []
    # The block to the cornice, with its four courts open above their glass roofs.
    p.append([[s.ring(CORE)] + [s.ring(c) for c in COURTS], 0, CORNICE, 0, '', None, 0])
    for c in COURTS:
        p.append(part(s.ring(c), 0, 9.0))
    # The arcades: on the rue de Rivoli and on the place du Palais-Royal the floors above stand over an open walk.
    p.append(part(s.ring([(0.0, 0.0), (152.5, -0.3), (152.0, -3.7), (3.7, -4.0)]), ARCADE, CORNICE))
    p.append(part(s.ring([(0.0, 0.0), (3.7, -4.0), (0.1, -47.0), (-4.6, -46.7)]), ARCADE, CORNICE))

    # The mansard, a curved zinc roof over each wing.
    def roof(pts):
        p.append(part(s.ring(pts), CORNICE, TOP, TOP - CORNICE, 'mansard'))
    roof([(0.0, 0.0), (152.5, -0.3), (151.1, -11.0), (-1.1, -11.0)])                       # rue de Rivoli
    roof([(-4.6, -46.7), (138.0, -57.5), (145.9, -51.1), (146.9, -42.0), (-3.3, -33.5)])   # rue Saint-Honore
    roof([(-1.0, -9.0), (10.6, -9.0), (10.4, -35.0), (-3.6, -35.0)])                       # place du Palais-Royal
    roof([(133.5, -9.0), (151.4, -9.0), (147.2, -41.0), (131.0, -41.0)])                   # rue de Marengo
    for a0, a1 in ((29.9, 44.7), (64.2, 79.8), (99.6, 115.4)):                             # between the courts
        roof([(a0, -9.0), (a1, -9.0), (a1, -38.0), (a0, -37.0)])

    # Its mark: the place du Palais-Royal front, mansard with dormers, three storeys of stone, the arcade.
    mark = ['.#.#.#.#.#.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the corner of the rue de Rivoli and the place du Palais-Royal, looking north-east past the long front.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 60, 'g': mark}
