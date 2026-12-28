"""Chiba Prefectural Museum of Art, in Chiba Minato.

A spread of low brick wings under tiled roofs that each fall outwards from a glazed slot, turned about a great pyramid roof whose
south-west quarter is cut away over a terrace. A U of the same slopes stands apart to the north, joined by a glazed entrance
lobby, and on the south-east are the flat-roofed brick blocks of the studios and stores with a square tower between.
Architect (published): Masato Otaka. Plan: Chiba's PLATEAU city model (2024), which names the building, with the roofs read off
the aerial of the Geospatial Information Authority; the two agree to about 1 m. Measured (PLATEAU): highest point 10.9 m,
the storage blocks 10 m, the last one 5.4 m. Off photographs from the tower across the road and from the grounds: which way each
roof falls, the relative heights. Estimated: eaves 3.3 m, wings 6.8 m at their slots (the slots themselves 4.8 m), the pyramid 10 m, the tower as the 10.9 m
point, the studios 8 m, lobby and small boxes 3 to 5 m. Left out: the sheds in the south corner, the sculptures.
`along` runs south-east (bearing 140) from a point in the building, `out` runs south-west.
"""


def draw(h):
    s = h.site(140, 35.6012, 140.1011)
    p = []

    def flat(pts, top, base=0):
        p.append(h.part(s.ring(pts), base, top))

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def falls(pts, eave, top, way):
        """A roof that falls towards way: '+a', '-a', '+o' or '-o'."""
        q = h.part(s.ring(pts), 0, top, round(top - eave, 2), 'skillion')
        q[5] = {'+a': 140, '+o': 230, '-a': 320, '-o': 50}[way]
        p.append(q)

    # The pyramid: its three standing sides, the terrace in the fourth, the flat strips round it.
    falls([(-30.1, -3), (-22.5, -4), (-7, 12), (-22.5, 28), (-30.1, 21.5)], 3.6, 10, '-a')
    falls([(-22.5, -4), (9, -4), (-7, 12)], 5.6, 10, '-o')
    falls([(9, -4), (9, 28), (-7, 12)], 5.6, 10, '+a')
    flat([(-7, 12), (9, 28), (-22.5, 28)], 4.6)
    flat([(-17.2, -12.5), (18.8, -12.5), (18.8, 18.2), (22.8, 18.2), (22.8, 22), (13, 28), (9, 28), (9, -4), (-22.5, -4), (-20.5, -8)], 5)
    # The north wing and the long west wing, each two slopes and a slot.
    falls([(-52.6, -7.4), (-48.5, -11.4), (-29, -11.4), (-29, -7.4)], 5.2, 6.8, '-o')
    flat([(-52.6, -7.4), (-20, -7.4), (-22.5, -4), (-26, -3), (-52.6, -3)], 4.8)
    falls([(-52.6, -3), (-30.1, -3), (-30.1, 5), (-46.7, 5)], 3.3, 6.8, '+o')
    falls([(-88.2, 27.8), (-81, 20.1), (-63.6, 20.1), (-61.3, 22.6), (-32.6, 23.2), (-30.1, 21.5), (-22.5, 27.8)], 3.6, 6.8, '-o')
    flat([(-88.2, 27.8), (10, 27.8), (10, 33), (-88.2, 33)], 4.8)
    falls([(-88.2, 33), (-29.5, 33), (-29.5, 36), (-32, 38.4), (-82.8, 38.4)], 3.8, 6.8, '+o')
    falls([(-22, 33), (9, 33), (-1.1, 44), (-13.5, 44)], 3.3, 6.8, '+o')
    # The south wing.
    falls([(9, 33), (9, 72.3), (8.2, 72.3), (2.9, 67.6), (2.9, 48.6), (-1.1, 44)], 3.3, 6.8, '-a')
    box(9, 12.2, 33, 72.3, 4.8)
    falls([(12.2, 33), (18.7, 41), (18.7, 67.6), (13.5, 72.2), (12.2, 72.2)], 4, 6.8, '+a')
    # The south-east wing, one ridge.
    falls([(12.4, 31), (22.8, 22), (62.2, 22.4), (61.9, 31)], 4, 7, '-o')
    falls([(12.4, 31), (61.9, 31), (61.6, 42), (20, 42)], 3.3, 7, '+o')
    box(18.7, 22.6, 42, 46.4, 3)
    # The terrace room on the south-west side.
    box(-31, -19.6, 33, 56, 3.8)
    box(-37.6, -31, 40.5, 45.6, 3.2)
    # The U to the north: roofs that fall outwards from its court.
    falls([(-83.8, -82.3), (-37.3, -80.5), (-51.3, -66.6), (-83.8, -68.5)], 4, 7.6, '-o')
    falls([(-37.3, -80.5), (-37.3, -36), (-51.3, -51.6), (-51.3, -66.6)], 4, 7.6, '+a')
    falls([(-71.2, -50.5), (-51.3, -51.6), (-37.3, -36), (-71.2, -36)], 4, 7.6, '+o')
    box(-89.8, -85.8, -71, -63, 3)
    box(-85.8, -83.8, -71, -69, 3)
    box(-71.4, -65.7, -68.4, -65.4, 4.2)
    box(-67.6, -59.1, -52, -50.4, 4.2)
    box(-79.1, -71.2, -40.8, -36.2, 3.4)
    box(-69.7, -57.1, -36, -32.4, 5.2)
    # The entrance lobby and its passages.
    flat([(-28.8, -28.5), (-21, -28.5), (-18.9, -26.4), (-18.9, -20.5), (-17.2, -20.5), (-17.2, -14.6), (-20.9, -11), (-28.8, -11), (-29.8, -17.3), (-29.9, -25.3)], 4)
    flat([(-37.2, -37.9), (-28.1, -28.6), (-29.9, -25.3), (-38.9, -35.8)], 3.4)
    flat([(-12.5, -36.3), (-10.4, -34.7), (-18.9, -26.4), (-21, -28.5)], 3.4)
    # The studios, the tower, the stores.
    box(-12.7, 3.8, -50.5, -34.2, 8)
    box(5.4, 21.8, -50.3, -33.8, 8)
    box(3.8, 5.4, -48, -35.8, 7)
    box(5.2, 22, -32.4, -16, 8)
    box(13.4, 21.4, -14, -1.4, 10.9)
    box(23.3, 39.6, -32, -15.6, 8)
    box(23.3, 40.4, -15.6, 2.5, 10)
    box(40.4, 57.4, -13.8, 5, 8.6)
    box(40.8, 57.4, 5, 20.7, 5.4)
    o1 = [(-83.8, -82.3), (-37.3, -80.5), (-37.2, -37.9), (-28.1, -28.6), (-21, -28.5), (-12.5, -36.3), (-12.7, -50.5), (21.8, -50.3), (22, -32), (39.6, -32), (39.6, -15), (57.4, -13.8), (57.4, 20.7),
          (62.2, 22.4), (61.6, 42), (22.6, 42), (22.6, 46.4), (18.7, 46.4), (18.7, 67.6), (13.5, 72.2), (8.2, 72.3), (2.9, 67.6), (2.9, 48.6), (-1.1, 44), (-13.5, 44), (-19.6, 41), (-19.6, 56), (-31, 56),
          (-31, 45.6), (-37.6, 45.6), (-37.6, 40.5), (-32, 38.4), (-82.8, 38.4), (-88.2, 33), (-88.2, 27.8), (-81, 20.1), (-63.6, 20.1), (-61.3, 22.6), (-32.6, 23.2), (-30.1, 21.5), (-30.1, 5),
          (-46.7, 5), (-52.6, -3), (-52.6, -7.4), (-48.5, -11.4), (-28.8, -11), (-29.9, -25.3), (-38.9, -35.8), (-57.1, -36), (-57.1, -32.4), (-69.7, -32.4), (-69.7, -36.2), (-79.1, -36.2), (-79.1, -40.8),
          (-71.2, -40.8), (-71.2, -50.5), (-51.3, -51.6), (-51.3, -66.6), (-83.8, -68.5), (-85.8, -69), (-85.8, -63), (-89.8, -63), (-89.8, -71)]
    # From the lawn: two brick gables that rise to a slot between them, the pyramid behind.
    mark = ['........#..',
            '.......###.',
            '......#####',
            '#..#.######',
            '##.##.#####',
            '##.###.####',
            '##.########',
            '##.########',
            '##.########']
    return {'o': [s.ring(o1)], 'p': p, 'v': 75, 'g': mark}
