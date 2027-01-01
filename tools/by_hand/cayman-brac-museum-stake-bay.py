"""Cayman Brac Museum, 279 Stake Bay Road, Stake Bay, Cayman Brac: the island's old government administration
building on the coast road, a museum since 1983 (District Administration).

A long timber building of one storey under a hipped sheet roof, with a verandah on posts along the road, and at its
east end a two-storey block with an outside stair and an upper balcony under its own hipped roof; white boards with
blue trim. Sources: OpenStreetMap ways 1025321032 (the long range, 18.7 m by 11.8 m) and 1025321031 (the two-storey
end, 7.7 m by 11.8 m), both used as mapped; Esri aerial imagery, which shows the one long roof with the break at the
east end; and photographs from the road (explorecayman.com/cayman-brac-museum, tripadvisor.com Cayman Brac Museum,
caymancompass.com of 18 Jun 2013; alamy.com for the board CAYMAN BRAC MUSEUM on the wall).

Published: none of the dimensions. From the mapped outlines: the plans. Read from the photographs by counting
storeys against the doors and the verandah posts (about 2.5 m): the long range's eaves 2.8 m and ridge about 5 m, the
two-storey end's eaves 5.5 m and ridge about 7.1 m. The back of the building is not in any photograph.

`along` runs east and `out` south from the record's pin, which is on the building; the road front is the
south-east side.
"""


def draw(h):
    s = h.site(90)
    low = s.ring([(-12.8, -1.1), (3.7, -10.1), (9.3, 0.3), (-7.1, 9.3)])
    high = s.ring([(9.3, 0.3), (3.7, -10.1), (10.5, -13.8), (16.1, -3.4)])
    p = [h.part(low, 0, 5.0, 2.2, 'hipped'),
         h.part(high, 0, 7.1, 1.6, 'hipped')]
    g = [
        '...........',
        '...........',
        '.......###.',
        '......#####',
        '......#####',
        '..####.#.#.',
        '.##########',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': [low, high], 'p': p, 'v': 331, 'g': g}
