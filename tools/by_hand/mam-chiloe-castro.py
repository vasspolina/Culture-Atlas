"""Museo de Arte Moderno Chiloé (MAM), Parque Municipal, Castro, Chile: a group of barns in larch shingles, first put up in the
1970s for a folk fair to a design by the architect Isaac Eskenazi and restored as a museum by Eduardo Feuerhake and Edward Rojas
(the museum's grant application and press). Two steep gabled halls stand parallel, the northern one with an arm
that a low link joins to the southern one; a store finished in 2023 stands behind with the old one.

Sources: the Esri aerial, from which every position is taken; photographs on Flickr and Wikimedia Commons of the gable ends,
the long sides, the low link and the entrance porch; OpenStreetMap way 329674497, whose southern hall agrees with the aerial but
whose northern wing runs 10 m too far north-west (the aerial, which already shows the new store, has no building there).

Estimated: all heights. They come from the width of the gables on the aerial and their proportions in the photographs (eaves
4.9 m, ridges 8.7 and 9.3 m). No photograph shows the two stores: their heights are guesses. The green-roofed barn 50 m to the south, also
in shingles, is not drawn: no source seen says that it belongs to the museum.

Frame: h.site(136) at the point below: `along` runs south-east with the halls, `out` runs south-west, in metres.
"""

LAT, LON = -42.461011, -73.798689
B = 136


def draw(h):
    s = h.site(B, LAT, LON)
    p = []

    def gable(a0, a1, o0, o1, eave, top):
        p.append(h.part(s.box(a0, a1, o0, o1), 0, top, round(top - eave, 2), 'gabled'))

    # The southern hall.
    gable(-28.9, 0.7, 30.4, 40.6, 4.9, 9.3)
    # The northern hall: the taller part, the entrance part with its porch, and the arm toward the southern hall.
    gable(-17.7, 1.2, -0.2, 9.2, 4.9, 9.1)
    gable(-1, 10, 0.1, 8.8, 4.9, 8.7)
    gable(-17.7, -9, 4.5, 19.9, 4.9, 8.7)
    p.append([[s.box(1.6, 10, 8.8, 11)], 2.7, 3.5, 0.7, 'skillion', (B + 90) % 360, 0])
    for a in (1.8, 4.5, 7.2, 9.8):
        p.append(h.part(s.box(a - .12, a + .12, 10.7, 10.95), 0, 2.8))
    p.append(h.part(s.box(1.6, 10, 8.8, 11), 0, 0.4))
    # The low link between them.
    p.append([[s.box(-14.6, -7, 19.9, 30.4)], 0, 3.4, 0.5, 'skillion', B, 0])
    # The stores: the new one, the old one, the passage to the hall.
    gable(-21.4, -7.6, -17.4, -5.6, 4.6, 7.4)
    gable(-6.8, 4.2, -11, -3.9, 3.4, 5.8)
    p.append(h.part(s.box(0.8, 3.2, -3.9, -0.2), 0, 2.8))

    o = [s.box(-28.9, 0.7, 30.4, 40.6),
         s.ring([(-17.7, -0.2), (0.8, -0.2), (0.8, -3.9), (-6.8, -3.9), (-6.8, -5.6), (-21.4, -5.6), (-21.4, -17.4), (-7.6, -17.4),
                 (-7.6, -11), (4.2, -11), (4.2, -3.9), (3.2, -3.9), (3.2, -0.2), (10, 0.1), (10, 11), (1.6, 11), (1.2, 9.2), (-9, 9.2),
                 (-9, 19.9), (-7, 19.9), (-7, 30.4), (-14.6, 30.4), (-14.6, 19.9), (-17.7, 19.9)])]
    # Its mark: the shingled gable with the diamond window over the square one.
    mark = ['.....#.....',
            '....###....',
            '...##.##...',
            '..##...##..',
            '.####.####.',
            '###########',
            '###.....###',
            '###.....###',
            '###.....###',
            '###########']
    # From the drive, to the south-east: the two gable ends with the court between them.
    return {'o': o, 'p': p, 'v': 305, 'g': mark}
