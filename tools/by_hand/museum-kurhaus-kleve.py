"""Museum Kurhaus Kleve: the old spa of Kleve on the Tiergartenstrasse, three buildings in one line under the hill: the bath hotel (south-east),
the arcaded pump hall in the middle and the Kurhaus with its iron porch (north-west).
The bath was begun in 1845; Karl Friedrich Schubert added the hall and the hotel from 1872 (KuLaDig).

Measured: North Rhine-Westphalia's open surface model (0.5 m), terrain model, 20 cm aerial and LoD2 building model (DENW30AL00005qY3).
Heights are above the pavement, 16.4 m above the sea: hotel eaves 15.2 m and ridge 17.6; Kurhaus eaves 9.6 and ridge 10.8, its middle
gable 12.8; hall terrace 7, glass rotunda 9.8, gallery along the hill 6.3, hall behind the Kurhaus 9.7.
Photographs seen: the fronts of the Kurhaus, the hall and the hotel, and aerials from the north, north-west and east (Bing image
search thumbnails).
Estimated: the porch's posts and depth of its roof (4.5 m), the hall's front steps and terrace, and its middle pediment.
Left out: balconies of the hotel, the lift head on its roof, roof lights, balustrades' detail.

Frame: h.site(125.7, 51.795627, 6.12538): `along` runs south-east with the street, `out` south-west to the hill; the fronts are on
the `-out` side.
"""


def draw(h):
    s = h.site(125.7, 51.795627, 6.12538)
    P = [
        # Kurhaus
        h.part(s.box(-50.1, -40.1, -6.2, 15.5), 0, 10.8, 1.2, 'hipped'),      # west wing, running back
        h.part(s.box(-40.1, -39.1, -6.2, 3.7), 0, 9.8),
        h.part(s.box(-39.1, -30.8, -7.9, 5.2), 0, 12.8, 1.2, 'gabled'),       # middle, gable to the street
        h.part(s.box(-30.8, -19.7, -6.4, 3.5), 0, 10.8, 1.2, 'gabled'),       # east wing
        h.part(s.box(-29.5, -21.3, 3.5, 16), 0, 9.7),                         # hall behind it, with its glazed roof
        h.part(s.box(-28, -23, 6, 14.7), 9.7, 10.7, 1, 'hipped'),
        h.part(s.box(-42, -28, -10.8, -6.2), 4.2, 4.5),                       # iron porch
        h.part(s.box(-46.3, -23.6, -7.4, -6.2), 4.2, 4.5),
        # pump hall
        h.part(s.box(-19.7, 16.2, -6.3, 10.3), 0, 7),
        h.part(s.box(-19.7, 16.2, -6.3, -5.7), 7, 7.7),                       # parapet to the street
        h.part(s.box(-5.4, 2, -7.3, -5.7), 0, 9.3, 1.1, 'gabled'),            # middle bay
        h.part(s.box(-19.7, -5.4, -8.3, -6.3), 0, 1.2),                       # raised walk in front
        h.part(s.box(2, 16.2, -8.3, -6.3), 0, 1.2),
        h.part(s.box(-4.4, 1, -8.2, -7.3), 0, 1.2),                           # steps
        h.part(s.box(-4.9, 1.5, -9.1, -8.2), 0, .8),
        h.part(s.box(-5.4, 2, -10, -9.1), 0, .4),
        h.part(s.arc(-1.8, .9, 0.01, 5.2, 180, 360, 16), 7, 10, 1.1, 'cone'),  # glass rotunda
        h.part(s.box(-11.7, 15.4, .9, 3.1), 7, 9.8),                          # glazed passage
        h.part(s.box(-12.5, 9, 4.2, 8.2), 7, 7.5),                            # long roof light
        h.part(s.box(-21.3, 29.7, 10.3, 15.6), 0, 6.3),                       # gallery along the hill
        # bath hotel
        h.part(s.box(16.2, 48.3, -7.3, 7.3), 0, 17.6, 2.4, 'hipped'),
        h.part(s.box(37, 48.3, -7.3, 10.9), 0, 17.7, 2.5, 'hipped'),          # east wing, running back
        h.part(s.box(27, 37.3, -7.9, 3), 0, 17.7, 2.5, 'gabled'),             # middle, gable to the street
        h.part(s.box(16.5, 27.4, 7.3, 11.2), 0, 14.3),
    ]
    for i in range(6):                                                        # posts of the porch
        a = -41.7 + 2.68 * i
        P.append(h.part(s.box(a - .12, a + .12, -10.7, -10.46), 0, 4.2))
    for q in P:                                                               # the hall's pediment faces the street
        if q[2] == 9.3:
            q[6] = 1
    o = s.ring([(-50.1, -6.2), (-39.1, -6.2), (-39.1, -7.9), (-30.8, -7.9), (-30.8, -6.4), (-19.7, -6.4), (-19.7, -8.3), (16.2, -8.3),
                (16.2, -7.3), (27, -7.3), (27, -7.9), (37.3, -7.9), (37.3, -7.3), (48.3, -7.3), (48.3, 10.9), (37, 10.9), (37, 7.3),
                (29.7, 7.3), (29.7, 15.6), (-21.3, 15.6), (-21.3, 16), (-29.5, 16), (-29.5, 5.2), (-40.1, 5.2), (-40.1, 15.5),
                (-50.1, 15.5)])
    return {
        'o': [o],
        'p': P,
        'v': 230,
        'g': ['##.........',
              '###........',
              '###........',
              '#.#...#...#',
              '###..######',
              '#.##.######',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#'],
    }
