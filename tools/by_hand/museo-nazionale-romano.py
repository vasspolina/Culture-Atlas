"""Museo Nazionale Romano, Terme di Diocleziano, Rome (the baths, AD 298 to 306; the charterhouse of Santa Maria degli
Angeli built into them from 1561, with the great cloister long given to Michelangelo; museum since 1889).

The museum has four seats; this is the one the record's pin stands on. The others (Palazzo Massimo, Palazzo Altemps and the
Crypta Balbi) are separate buildings elsewhere and are not drawn. Left out too: the basilica of Santa Maria degli Angeli,
which stands between the halls and is not the museum's, the Aula Ottagona across the street, the monks' cells on the
north-west side of the great cloister and the garden ruins, except the exedra wall on the east.
Plan: OpenStreetMap's outlines (relation 7345868, ways 112664186, 112664184 and 112662764), which fit the straight-down
aerial (Esri World Imagery). Heights are estimated: the halls, 17 to 24 m, from people and doors in photographs on
Wikimedia Commons ("2016 Baths of Diocletian (Rome) 01.jpg" for the two-gabled front, "Terme di diocleziano, veduta 01.JPG"
from a roof across the square, "Rom, die Bäder des Diocletian.JPG" for the broken vault of the entrance); the cloisters and
the museum wing by their storeys. `along` runs north-east from the piazza, `out` south-east towards the station square.
"""


def draw(h):
    s = h.site(45, 41.9031, 12.4983)
    p = []
    ring = s.ring

    def block(pts, base, top, roof=0, shape='', holes=()):
        p.append([[ring(pts)] + [ring(q) for q in holes], base, top, roof, shape, None, 0])

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The first great hall: two gabled bays to the piazza, a roof on each.
    hall = [(-68.4, -12.0), (-64.7, -54.5), (-47.9, -53.0), (-49.7, -27.3), (-48.4, -10.3)]
    block(hall, 0, 17.0)
    block([(-68.2, -12.2), (-66.6, -32.6), (-49.4, -31.2), (-48.8, -10.5)], 17.0, 21.0, 4.0, 'pyramidal')
    block([(-66.5, -33.2), (-64.8, -54.2), (-48.0, -52.8), (-49.3, -31.8)], 17.0, 21.0, 4.0, 'pyramidal')
    # The taller hall behind it, with the big arched window on the garden.
    block([(-48.6, -10.2), (-47.6, -27.2), (-29.4, -25.5), (-21.3, -23.5), (-21.3, -7.9)], 0, 23.5, 4.0, 'hipped')
    # The third hall, and the broken niches beside the old pool.
    block([(-27.4, -48.1), (-29.4, -25.5), (-14.3, -23.6), (-13.0, -30.8), (-11.6, -46.7)], 0, 19.0, 3.5, 'hipped')
    block([(-21.3, -23.5), (-21.3, -7.9), (-14.3, -7.3), (-4.7, -9.3), (-5.6, -23.0)], 0, 17.0, 3.0, 'hipped')
    block([(-23.7, -47.8), (-22.1, -66.7), (-10.0, -65.6), (-10.5, -62.4), (-12.0, -58.9), (-11.3, -55.5), (-5.2, -51.6),
           (-5.7, -46.2)], 0, 14.0)

    # The entrance: a deep niche under one high arch, a round room on either side, the square hall behind.
    box(-7.0, 9.0, 4.5, 7.5, 0, 17.0)
    box(-7.5, 8.5, 22.5, 26.0, 0, 18.5)
    for i, (o0, o1, z) in enumerate(((7.5, 9.8, 13.0), (9.8, 12.4, 15.5), (12.4, 17.6, 17.2), (17.6, 20.2, 15.5), (20.2, 22.5, 13.0))):
        box(-3.0, 1.5, o0, o1, z, 19.5 if i == 2 else 18.5)
    p.append(h.part(s.circle(3.5, -2.0, 7.4, 24), 0, 16.0, 3.0, 'cone'))
    p.append(h.part(s.circle(3.0, 31.0, 7.6, 24), 0, 16.0, 3.0, 'cone'))
    block([(9.8, 5.0), (8.2, 25.0), (10.5, 32.0), (37.6, 34.0), (40.2, 3.5), (10.0, 1.0)], 0, 20.0, 4.0, 'hipped')
    # The long range to the garden, on the station side.
    block([(-20.1, 31.3), (-21.2, 43.1), (-24.4, 44.9), (36.2, 50.1), (37.6, 34.0), (-8.3, 32.3)], 0, 13.5, 3.0, 'gabled')
    # The narrow range from there to the great cloister.
    block([(30.3, -6.3), (32.0, -25.5), (43.0, -28.0), (41.6, -12.2), (40.2, 3.5), (29.8, 2.5)], 0, 12.0, 2.0, 'gabled')

    # The small cloister, two storeys round its court.
    small = [(38.0, -58.7), (36.0, -31.9), (7.7, -34.0), (9.7, -60.8)]
    block([(1.3, -28.1), (4.8, -67.6), (46.0, -64.2), (43.5, -25.0)], 0, 10.0, holes=[small])
    for q in ([(1.6, -28.3), (5.0, -67.4), (9.7, -60.8), (7.7, -34.0)], [(1.6, -28.3), (7.7, -34.0), (36.0, -31.9), (43.0, -25.2)],
              [(5.0, -67.4), (45.6, -64.0), (38.0, -58.7), (9.7, -60.8)]):
        block(q, 10.0, 12.0, 2.0, 'hipped')

    # The great cloister, called Michelangelo's: four long ranges, about 83 m of court each way.
    court = [(55.4, -130.4), (49.6, -47.5), (132.3, -41.7), (138.2, -124.5)]
    block([(45.8, -140.5), (43.2, -42.0), (137.5, -34.0), (146.3, -133.0)], 0, 9.5, holes=[court])
    for q in ([(46.0, -140.2), (44.6, -41.6), (49.6, -47.5), (55.4, -130.4)], [(44.6, -41.6), (137.3, -34.3), (132.3, -41.7), (49.6, -47.5)],
              [(137.3, -34.3), (146.0, -132.8), (138.2, -124.5), (132.3, -41.7)], [(146.0, -132.8), (46.0, -140.2), (55.4, -130.4), (138.2, -124.5)]):
        block(q, 9.5, 11.8, 2.3, 'hipped')
    # The lower range along its south-west side.
    block([(28.5, -65.5), (30.6, -89.9), (34.5, -89.6), (35.3, -99.3), (36.8, -102.7), (38.2, -118.5), (45.0, -117.9),
           (45.0, -64.0)], 0, 8.0)

    # The museum wing between the great cloister and the garden, glazed on top, and the hall at its end.
    block([(44.2, -42.0), (110.4, -36.2), (109.2, -23.2), (96.9, -24.2), (95.5, -7.5), (67.4, -10.0), (41.6, -12.2)], 0, 13.0)
    block([(47.0, -34.0), (104.0, -29.0), (103.4, -23.0), (46.5, -28.0)], 13.0, 15.5, 2.5, 'gabled')
    block([(43.0, -22.0), (95.8, -17.4), (95.0, -8.0), (42.0, -12.6)], 13.0, 15.5, 2.5, 'gabled')
    block([(109.2, -23.2), (106.7, 5.7), (94.4, 4.6), (96.9, -24.2)], 0, 12.0, 2.5, 'gabled')
    # The ruined exedra on the garden's east side: a curved wall, open to the sky.
    outer = [(103.8, 6.6), (107.8, 10.9), (110.3, 15.1), (112.2, 21.7), (112.2, 29.7), (109.9, 34.9), (106.0, 41.0), (100.5, 46.4)]
    inner = [(98.8, 43.8), (103.9, 38.8), (107.4, 33.4), (109.3, 28.8), (109.3, 22.4), (107.6, 16.4), (105.4, 12.8), (102.0, 9.2)]
    block(outer + inner, 0, 9.0)

    o = [ring([(-68.4, -12.0), (-64.7, -54.5), (-47.9, -53.0), (-49.7, -27.3), (-29.4, -25.5), (-27.4, -48.1), (-23.7, -47.8),
               (-22.1, -66.7), (-10.0, -65.6), (-12.0, -58.9), (-5.2, -51.6), (-5.7, -46.2), (-11.6, -46.7), (-13.0, -30.8),
               (-5.0, -30.1), (-5.6, -23.0), (-4.7, -9.3), (30.3, -6.3), (32.0, -25.5), (1.3, -28.1), (4.8, -67.6), (28.5, -65.5),
               (30.6, -89.9), (35.3, -99.3), (38.2, -118.5), (45.0, -117.9), (45.8, -140.5), (146.3, -133.0), (137.5, -34.0),
               (110.4, -36.2), (106.7, 5.7), (94.4, 4.6), (95.5, -7.5), (41.6, -12.2), (36.2, 50.1), (-24.4, 44.9), (-20.1, 31.3),
               (-8.3, 32.3), (-7.5, 23.0), (8.2, 24.4), (9.8, 6.0), (-7.0, 4.8), (-4.9, -6.4), (-21.3, -7.9)]),
         ring(court), ring(small)]
    # Its mark: the broken brick front with the arch over its entrance and the arched windows beside it.
    mark = ['....###....',
            '..#######..',
            '.###...###.',
            '###.....###',
            '###.....###',
            '#.#.....#.#',
            '###.....###',
            '#.#.....#.#',
            '#.#.....#.#']
    # Seen from the station square, over the garden to the halls.
    return {'o': o, 'p': p, 'v': 350, 'g': mark}
