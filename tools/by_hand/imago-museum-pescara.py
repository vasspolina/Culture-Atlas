"""Imago Museum, Pescara: the former seat of the Banco di Napoli, a pale stone block of three tall storeys on Corso
Vittorio Emanuele II, with a flat roof behind a deep cornice.

Plan and height: the region's building survey (Regione Abruzzo, 1:5,000, stereo survey of 2001 to 2005): 17.5 by 30.8 m,
17.4 m to the top of the walls, 24.7 m for the block of flats that adjoins it to the south-east and is left out. The
region's aerials of 2018 and 2022 lean opposite ways and put the walls where the survey does; OpenStreetMap's outline
follows a leaning roof and is 2 m too far south-west and 5 m short at the far end. From the aerials: the flat roof behind
the cornice and the slightly raised strip at the south-east end. Photographs seen: the front, both street corners and
the north-west end (Pescara city, Artribune, Abruzzo tourism, Il Giornale dell'Arte). Estimated: how far the corner
bays and the cornice stand out (0.3 to 0.7 m), and how deep the roof lies behind the cornice (0.7 m).
`along` runs north-east, away from the Corso; `out` runs south-east, along it.
"""


def draw(h):
    s = h.site(48.5, 42.47003, 14.20644)
    part = h.part
    a0, a1, o0, o1 = -7, 10.5, -13.1, 17.7
    walls = s.box(a0, a1, o0, o1)
    cornice = [s.ring([(a0 - .6, o0 - .6), (a1 + .6, o0 - .6), (a1 + .6, o1), (a0 - .6, o1)]), s.box(a0 + .9, a1 - .9, o0 + .9, o1 - .1)]
    p = [part(walls, 0, 16.7),
         # the corner bays, a little proud of the long fronts
         part(s.box(a0 - .3, a1 + .3, o0, o0 + 5.2), 0, 16.7),
         part(s.box(a0 - .3, a1 + .3, o1 - 4.6, o1), 0, 16.7),
         [cornice, 16.7, 17.4, 0, '', None, 0],
         # the raised strip of roof at the far end
         part(s.box(a0 + .9, a1 - .9, 11.3, o1 - .1), 16.7, 17.2)]
    mark = ['###########',
            '###########',
            '#.........#',
            '#.#.#.#.#.#',
            '#.........#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.........#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the west corner, across the Corso.
    return {'o': [walls], 'p': p, 'v': 72, 'g': mark}
