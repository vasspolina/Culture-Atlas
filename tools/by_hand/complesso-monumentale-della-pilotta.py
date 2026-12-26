"""Palazzo della Pilotta, Parma (begun about 1580 for Ottavio and Ranuccio Farnese, built mostly 1602 to 1622, never
finished; the Teatro Farnese inside it by Giovan Battista Aleotti, 1618; bombed in 1944 and partly rebuilt).

Plan: OpenStreetMap's outline of the palace (relation 5425923) with its courts and the separate ranges it maps, which fit
the straight-down aerial (Esri World Imagery); ridges and roof edges are from that aerial. Heights: OpenStreetMap gives
29 to 30 m for the three ranges round the Cortile del Guazzatoio and 23 m for the lower one behind the west range
(its 27 m for the link by the piazza is cut to 25, as the photographs show it lower than the gable beside it); the rest is
matched to those from photographs on Wikimedia Commons (from the piazza, from the river side and in the Guazzatoio court).
The big roof over the Teatro Farnese and the Galleria Nazionale, and the lower
ranges by the river, are estimates. The Accademia's art school is drawn, as part of the same palace; the houses south of
it are not. `along` runs up the river side, bearing 29; `out` runs from the river to the Piazza della Pace.
"""


def draw(h):
    s = h.site(29, 44.8050, 10.3262)
    p = []
    ring = s.ring

    def block(pts, base, top, roof=0, shape='', holes=()):
        p.append([[ring(pts)] + [ring(q) for q in holes], base, top, roof, shape, None, 0])

    # The Cortile del Guazzatoio: north, west and east ranges, with the buttresses on the piazza side.
    north = [(131.5, 46.8), (131.6, 45.7), (139.8, -24.8), (141.1, -35.3), (128.1, -36.8), (125.0, -37.1), (123.8, -26.5),
             (116.0, 41.7), (115.6, 45.0)]
    block(north, 0, 30.0, 4.0, 'hipped')
    west = [(123.8, -26.5), (41.2, -33.3), (21.1, -35.0), (20.9, -46.6), (95.9, -40.1), (125.0, -37.1)]
    block(west, 0, 29.0, 3.0, 'gabled')
    block([(128.7, -43.2), (25.2, -52.4), (23.2, -52.6), (22.7, -46.4), (95.9, -40.1), (128.1, -36.8)], 0, 21.5)
    east = [(53.2, 50.1), (83.1, 54.0), (108.4, 57.1), (110.2, 41.7), (88.8, 42.0), (53.5, 41.7)]
    block(east, 0, 29.0, 3.0, 'gabled')
    block([(110.2, 41.7), (116.0, 41.7), (115.6, 45.0), (109.8, 44.7)], 0, 27.0)
    for a in (53.4, 60.3, 67.3, 74.2, 82.0):
        o = 50.2 + (a - 53.4) * 0.132
        block([(a - 0.9, o - 0.4), (a + 0.9, o - 0.2), (a + 0.6, o + 2.5), (a - 1.0, o + 2.3)], 0, 25.0)
    # The bridge range that goes on from it towards the town.
    block([(113.2, 82.0), (102.7, 80.7), (104.9, 63.3), (105.8, 56.7), (116.1, 57.6)], 0, 16.0, 2.0, 'gabled')
    # The narrow link along the piazza that closes the court to the south.
    block([(53.5, 41.7), (25.5, 40.6), (24.1, 40.6), (24.1, 43.5), (53.2, 44.5)], 0, 25.0, 1.0, 'gabled')

    # The great hall of the palace: Teatro Farnese and Galleria Nazionale under one roof, 38 m across.
    hall = [(13.3, -28.4), (24.3, -27.7), (25.0, 7.1), (11.9, 9.4), (-46.7, 10.6), (-58.1, 10.8), (-58.7, -26.8), (-48.6, -26.9)]
    block(hall, 0, 26.0)
    block([(12.5, -28.0), (12.5, 9.2), (-57.5, 10.4), (-58.0, -26.0)], 26.0, 34.0, 8.0, 'hipped')
    block([(41.6, -27.0), (41.8, 7.0), (13.0, 7.2), (13.0, -28.0)], 0, 29.0, 3.0, 'gabled')
    # Its wing to the piazza, between the two courts, with the arcaded front of the unfinished ranges.
    block([(25.0, 7.1), (25.5, 41.9), (12.4, 42.2), (11.9, 9.4)], 0, 29.0, 3.5, 'gabled')
    block([(39.5, 7.1), (39.5, 41.2), (36.0, 41.1), (36.0, 7.1)], 0, 22.0)
    # The passage with the glass lights along its river side.
    block([(21.0, -28.0), (-58.7, -26.5), (-58.9, -38.5), (-6.5, -39.2), (21.0, -38.0)], 0, 19.0)
    block([(24.6, -66.0), (25.2, -52.4), (20.9, -46.6), (21.0, -38.0), (-6.5, -39.2), (-7.4, -65.3)], 0, 17.0, 3.0, 'hipped')

    # The south court (Cortile di San Pietro Martire side): the Biblioteca Palatina range and the Bodoniano's arm.
    block([(-46.7, 10.6), (-45.6, 68.0), (-57.3, 68.0), (-58.1, 10.8)], 0, 29.0, 3.5, 'gabled')
    block([(-45.6, 68.9), (-9.7, 67.8), (-9.4, 78.2), (-56.5, 79.4), (-57.3, 68.0), (-45.6, 68.0)], 0, 29.0, 3.5, 'gabled')
    block([(-58.1, 11.9), (-57.4, 51.2), (-82.4, 51.4), (-82.6, 20.5), (-82.7, 8.5), (-69.4, 8.2), (-69.4, 12.1)], 0, 13.0)
    block([(-66.5, 13.0), (-66.0, 38.7), (-82.0, 39.0), (-82.4, 13.0)], 13.0, 17.0, 3.5, 'gabled')
    # The archaeological museum, west of it, and the ranges round the small court by the river.
    block([(-58.7, -16.0), (-58.1, 10.8), (-69.4, 12.1), (-83.1, 8.5), (-83.3, -3.0), (-84.0, -40.0), (-66.3, -40.0),
           (-66.2, -26.2), (-58.7, -26.2)], 0, 17.0, 3.0, 'hipped')
    small = [(-56.7, -51.9), (-56.1, -38.5), (-40.7, -38.8), (-41.1, -52.4)]
    block([(-65.4, -28.5), (-66.5, -47.7), (-65.0, -60.0), (-45.7, -62.8), (-32.1, -61.9), (-30.1, -38.9), (-30.1, -27.4),
           (-58.7, -26.8)], 0, 16.0, holes=[small])
    block([(-31.0, -56.0), (-30.6, -39.5), (-40.0, -39.0), (-40.6, -53.0), (-57.0, -52.5), (-65.0, -59.5), (-45.7, -62.5),
           (-32.5, -61.6)], 16.0, 17.5)
    block([(-65.5, -47.7), (-82.6, -47.5), (-92.4, -47.2), (-92.4, -44.5), (-112.0, -44.1), (-112.2, -52.2), (-91.9, -58.2),
           (-84.9, -59.4), (-65.0, -60.0)], 0, 13.0, 2.5, 'gabled')
    block([(-83.2, 3.3), (-110.5, 3.1), (-110.6, -2.6), (-83.3, -3.0)], 0, 9.0, 2.0, 'gabled')

    outer = [(-6.5, -39.2), (-7.4, -65.3), (24.6, -66.0), (25.2, -52.4), (128.7, -43.2), (128.1, -36.8), (141.1, -35.3),
             (139.8, -24.8), (131.5, 46.8), (117.4, 45.2), (113.2, 82.0), (102.7, 80.7), (104.9, 63.3), (99.7, 62.7),
             (100.2, 56.0), (52.6, 50.0), (53.2, 44.5), (24.1, 43.5), (24.1, 41.9), (12.4, 42.2), (11.9, 9.4), (-46.7, 10.6),
             (-45.6, 68.9), (-9.7, 67.8), (-9.4, 78.2), (-56.5, 79.4), (-57.4, 51.2), (-82.4, 51.4), (-83.2, 3.3),
             (-110.5, 3.1), (-110.6, -2.6), (-83.3, -3.0), (-84.0, -40.0), (-82.6, -47.5), (-92.4, -47.2), (-92.4, -44.5),
             (-112.0, -44.1), (-112.2, -52.2), (-91.9, -58.2), (-65.0, -60.0), (-45.7, -62.8), (-32.1, -61.9), (-30.1, -38.9)]
    guazzatoio = [(41.2, -33.3), (123.8, -26.5), (116.0, 41.7), (41.9, 41.3), (41.6, 7.1)]
    # Its mark: the bare brick mass, open on one side, with its tall arches.
    mark = ['...######..',
            '..########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the Piazza della Pace, looking into the open court.
    return {'o': [ring(outer), ring(guazzatoio), ring(small)], 'p': p, 'v': 300, 'g': mark}
