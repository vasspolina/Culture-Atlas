"""Feuerbachhaus, Allerheiligenstrasse 9, Speyer: the one-storey house where the painter Anselm Feuerbach was born, now
his museum with a wine room run in the same house by the Feuerbachhaus association.

Measured: Rhineland-Palatinate's open LoD2 building model (DERPLP110000heRC) for walls, eaves (4.5 m), ridges (8.8 m on the street
wing, 7.6 m on the garden wing) and the clipped gables of the street wing; OpenStreetMap way 405110164 agrees with the outline. Photographs seen: visitspeyer.de,
rheinpfalz.de, online-destination.de (the street front, both gable ends and the garden court). Estimated: the size and
place of the dormers, from the photographs. Left out: chimneys, shutters, the hanging sign, the garden wall and the
garage beside it.

Frame: h.site(120.5, 49.3146, 8.43567): `along` runs east-south-east down Allerheiligenstrasse, `out` runs away from the
street into the garden, in metres from the record's pin (the house lies behind and to the left of it).
"""


def draw(h):
    s = h.site(120.5, 49.3146, 8.43567)
    P = [h.part(s.ring([(-23.7, -8.5), (-9.9, -8.5), (-9.9, .6), (-23.7, .4)]), 0, 8.8, 4.3, 'half-hipped'),
         h.part(s.ring([(-22.9, -3.6), (-17.1, -3.6), (-20.6, 12.9), (-26.4, 12.3)]), 0, 7.6, 3.1, 'gabled'),
         # dormers: one to the street, one small and one wide to the garden
         h.part(s.box(-17.7, -16.2, -7.3, -4.6), 4.6, 7.4, .7, 'gabled'),
         h.part(s.box(-15.6, -14.4, -3.6, -.8), 4.6, 7.0, .6, 'gabled')]
    q = h.part(s.ring([(-21.4, 3.6), (-19.6, 3.6), (-20.5, 7.8), (-22.3, 7.8)]), 4.6, 7.3, .5, 'skillion')
    q[5] = 108.2
    P.append(q)
    return {
        'o': [s.ring([(-23.7, -8.5), (-9.9, -8.5), (-9.9, .6), (-18, .6), (-20.6, 12.9), (-26.4, 12.3), (-23.7, .2)])],
        'p': P,
        'v': 185,
        'g': ['..#######..',
              '.#########.',
              '.####.####.',
              '####.#.####',
              '###########',
              '#.........#',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '#...#.....#',
              '###########'],
    }
