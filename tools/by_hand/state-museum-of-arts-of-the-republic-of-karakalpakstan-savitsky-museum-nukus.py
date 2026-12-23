"""State Museum of Arts of the Republic of Karakalpakstan (Savitsky Museum), Nukus: the main building on Rzaev Street
(now Jipek Joli 5/2).

First block opened 2003; the second and third blocks were designed by a Tashkent team under S. M. Sutyagin
(UzShaharSozlik) from 2012 and completed about 2014 to 2017 (Advantour 2012, Archnet). The building is a row of three
near-square blocks, about 43 m a side, running north-west to south-east across the park, joined corner to corner by
short links. Each block is a stepped cube in pale stone with bands of blue tile: low corners, a higher cross-shaped
body, a higher core, and a glass pyramid skylight on top; the entrance front faces south over a stepped terrace.

Sources: OpenStreetMap (way 884013231, named, with building parts: the outline at 9 m, the cross-shaped bodies of the
west and east blocks at 12 m, the three pyramid skylights 12 to 15 m and the 1.5 m terraces), and photographs on
Wikimedia Commons ("Nukus museum.jpg", from the south-west; "017 - Igorio Savickio meno muziejus Nukuse.jpg", from the
park to the south). Published: three storeys, three blocks. Estimated from the photographs: corners 9 m, cross bodies
13 m, cores 15.5 m (about 20 m square), pyramids rising 3 m above the cores; the middle block's cross is drawn like its
neighbours', as OSM gives it no shape. The OSM outline is kept as it is.

Rings are in metres east (e) and north (n) of the middle block's south corner area (42.46544, 59.61306); the cores and
the middle cross use frames turned to the blocks' edges (bearing 79): `along` runs east-north-east, `out` south-south-east.
"""

C = (42.46544, 59.61306)

OUTLINE = [(-82.5, 52.4), (-80.4, 41.9), (-76.7, 23.0), (-74.4, 11.4), (-62.9, 13.6), (-54.2, 15.4), (-44.3, 17.3),
           (-32.2, 19.7), (-32.8, 23.2), (-29.4, 23.9), (-25.8, 24.6), (-17.4, -18.4), (24.1, -10.3), (24.8, -13.5),
           (25.3, -16.4), (23.8, -16.6), (25.8, -26.6), (27.5, -35.6), (29.4, -45.2), (31.7, -57.3), (43.2, -55.0),
           (51.1, -53.5), (52.1, -58.4), (54.7, -57.9), (53.7, -52.8), (61.6, -51.3), (73.9, -48.9), (71.4, -37.0),
           (69.6, -27.7), (67.8, -18.3), (65.7, -8.5), (53.6, -10.9), (35.9, -14.3), (28.0, -15.9), (27.4, -13.0),
           (26.8, -9.8), (22.2, 13.8), (17.7, 36.7), (-4.4, 32.4), (-26.5, 28.1), (-30.0, 27.4), (-33.5, 26.7),
           (-34.4, 31.3), (-38.1, 49.7), (-40.2, 60.6), (-52.8, 58.2), (-61.6, 56.5), (-70.4, 54.7)]
WEST = [(-75.5, 48.5), (-74.5, 43.1), (-80.4, 41.9), (-76.7, 23.0), (-71.1, 24.1), (-69.8, 17.5), (-63.8, 18.7),
        (-62.9, 13.6), (-54.2, 15.4), (-44.3, 17.3), (-45.5, 23.3), (-38.9, 24.6), (-40.0, 30.3), (-34.4, 31.3),
        (-38.0, 49.7), (-44.2, 48.5), (-45.3, 54.3), (-51.8, 53.0), (-52.8, 58.2), (-61.6, 56.5), (-70.4, 54.7),
        (-69.4, 49.7)]
EAST = [(30.7, -20.0), (31.8, -25.4), (25.8, -26.6), (27.5, -35.6), (29.4, -45.2), (34.9, -44.1), (36.2, -50.7),
        (42.1, -49.6), (43.2, -55.0), (51.1, -53.5), (52.1, -58.4), (54.7, -57.9), (53.7, -52.8), (61.6, -51.3),
        (60.3, -44.9), (66.9, -43.6), (65.8, -38.0), (71.4, -37.0), (69.6, -27.7), (67.8, -18.3), (62.0, -19.4),
        (60.9, -13.6), (54.4, -14.9), (53.6, -10.9), (35.9, -14.3), (36.8, -18.8)]
STEPS_W = [(-41.9, 68.9), (-83.6, 60.7), (-89.1, 59.6), (-87.5, 51.7), (-77.2, -0.9), (-69.7, 0.6), (-52.1, 4.1),
           (-29.1, 8.6), (-27.9, 8.8), (-30.1, 20.1), (-32.2, 19.7), (-44.3, 17.3), (-54.2, 15.4), (-62.9, 13.6),
           (-74.4, 11.4), (-76.7, 23.0), (-80.4, 41.9), (-82.5, 52.4), (-70.4, 54.7), (-61.6, 56.5), (-52.8, 58.2),
           (-40.3, 60.7)]
STEPS_E = [(29.4, -45.2), (27.5, -35.6), (25.8, -26.6), (23.8, -16.6), (17.4, -17.9), (21.1, -36.9), (26.2, -63.5),
           (52.1, -58.4), (51.1, -53.5), (43.2, -55.0), (31.7, -57.3)]

# Block centres (lat, lon) and the pyramid skylights' centres, from the OSM parts.
CENTRES = [(42.465763, 59.612354), (42.465521, 59.61306), (42.465126, 59.613645)]
PYRAMIDS = [(42.465723, 59.61236), (42.465471, 59.613054), (42.46509, 59.613626)]


def draw(h):
    s = h.site(0, *C)          # along = north, out = east
    part = h.part

    def en(pts):
        return s.ring([(n, e) for e, n in pts])

    p = [part(en(OUTLINE), 0, 9.0),
         part(en(STEPS_W), 0, 1.5),
         part(en(STEPS_E), 0, 1.5),
         part(en(WEST), 9.0, 13.0),
         part(en(EAST), 9.0, 13.0)]
    # The middle block's cross-shaped body, like its neighbours': 6 m corners cut from a 43 by 45 m square.
    m = h.site(79, *CENTRES[1])
    a, o, c = 21.0, 22.0, 6.0
    p.append(part(m.ring([(-a + c, -o), (a - c, -o), (a - c, -o + c), (a, -o + c), (a, o - c), (a - c, o - c),
                          (a - c, o), (-a + c, o), (-a + c, o - c), (-a, o - c), (-a, -o + c), (-a + c, -o + c)]),
                  9.0, 13.0))
    for (la, lo), (pla, plo) in zip(CENTRES, PYRAMIDS):
        k = h.site(79, la, lo)
        p.append(part(k.box(-10, 10, -10, 10), 13.0, 15.5))
        q = h.site(79, pla, plo)
        p.append(part(q.box(-3.2, 3.2, -3.2, 3.2), 15.5, 18.5, 3.0, 'pyramidal'))
    return {
        'o': [en(OUTLINE)],
        'p': p,
        'v': 10,
        'g': ['.....#.....',
              '....###....',
              '..#######..',
              '..#######..',
              '##########.',
              '###.....###',
              '###.....###',
              '###.....###',
              '###########',
              '###########'],
    }
