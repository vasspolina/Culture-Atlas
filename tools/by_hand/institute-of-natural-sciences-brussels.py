"""Institute of Natural Sciences, Brussels: the old convent in Leopold Park, the Janlet wing (Emile Janlet, 1898 to 1906)
with the dinosaur hall, and the De Vestel tower on the rue Vautier.

Measured: plan and heights, from OpenStreetMap's outlines and the 1 m surface model of Flanders and Brussels (DHMV II).
Heights stand on the lawn of Leopold Park, 67 m above sea level; the rue Vautier side lies about 4 m higher and the
south yards up to 9 m lower. Tower 50.5 and 51.5 m, its stepped ends 40.5 and 24 m, convent 22 m, Janlet wing 21 m, south
block 13 m. Estimated from the aerial photograph on the institute's history page: the eaves of the convent and the
Janlet wing, and the slope of their roofs. The low yards on the south-east, below the lawn, are left out.
`along` runs east-north-east with the Janlet wing, `out` runs south-south-east; the origin is 50.8366, 4.3772.
"""


def draw(h):
    s = h.site(64, 50.8366, 4.3772)
    p = []

    def b(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    def r(pts, base, top, roof=0, shape=''):
        p.append(h.part(s.ring(pts), base, top, roof, shape))
    # The convent: the long range on the park with its terrace, and the wing back to the street with its two pavilions.
    b(14.5, 26.3, -106, -17.8, 0, 22, 6, 'gabled')
    r([(14, -113.5), (19.5, -115.3), (26.3, -115), (26.3, -106), (14.5, -106)], 0, 22, 6, 'hipped')
    b(24.8, 27.3, -73, -60, 0, 17.5)
    b(26.3, 32, -111, -22.5, 0, 4.5)
    r([(-8, -103), (14, -108.7), (14.5, -92.9), (-4, -88)], 0, 22, 6, 'gabled')
    r([(-17.6, -105), (-9.2, -107.2), (-2.4, -86.7), (-11.3, -84.4)], 0, 22, 6, 'hipped')
    # The Janlet wing: the tall nave on the park, its end pavilion, and the lower nave behind it.
    r([(6.3, -17.7), (91, -17.9), (91, -1.2), (6.2, -1.3)], 0, 21, 5, 'gabled')
    b(91, 100.1, -18.8, 0.3, 0, 18.5)
    b(92.5, 98.6, -17.3, -1.2, 18.5, 20.3, 1.8, 'hipped')
    b(6.5, 14.2, -21.7, -17.7, 0, 17)
    b(6.2, 91.3, -1.2, 14.8, 0, 11, 3, 'gabled')
    # The stair hall through it, the sheds, and the south block.
    b(17.3, 20.7, -1.2, 14.8, 0, 17.3)
    b(18.5, 24.7, 14.8, 31, 0, 17.8)
    b(4.5, 18.5, 14.8, 31, 0, 8)
    b(24.7, 42.3, 14.8, 31, 0, 7.5)
    b(54.1, 67, 14.8, 31, 0, 6.5)
    b(3.6, 67, 31, 44.6, 0, 13.4)
    b(42, 67.5, 44.6, 56.8, 0, 13.4)
    b(67, 77.3, 35.8, 45.5, 0, 13)
    # The tower: the bent slab, lower at both ends, and the step to the street corner.
    r([(-47.2, -56), (-44.5, -60.5), (-38, -53.5), (-29.2, -49), (-29.3, -45.8), (-10, -6.5), (-7.5, -3), (-8.5, 6), (-4, 9.5), (-3.6, 16.6),
       (-10.6, 16.4), (-13.8, 13.5)], 0, 50.5)
    r([(-44.5, -60.5), (-36, -70.6), (-22.1, -59.8), (-28.4, -51), (-29.2, -49), (-38, -53.5)], 0, 40.5)
    r([(-7.5, -3), (-5, -2.1), (6.2, -2), (6.2, 16.4), (-3.6, 16.4), (-4, 9.5), (-8.5, 6)], 0, 40.5)
    r([(-35.5, -70.2), (-34, -72.2), (-35.3, -73.2), (-29, -81.4), (-14.5, -70.1), (-22.5, -60)], 0, 24.2)
    # Five roof lights on the slab.
    for i in range(5):
        a, o = -36.2 + 4.05 * i, -34 + 7.9 * i
        r([(a - 1.6, o - 3.4), (a + 2, o - 5.2), (a + 5.2, o + 1.2), (a + 1.6, o + 3)], 50.5, 51.6)
    # The block in front of the slab: a low base on the street, the shaft, and the set-back top floor.
    r([(-66.6, -25.6), (-61.3, -28.2), (-42, 11.4), (-47.3, 13.7)], 0, 13)
    r([(-61.7, -29.3), (-43.5, -38.2), (-38, -26), (-28.5, -12), (-30.8, -10.4), (-24.7, 2.3), (-42, 11.2)], 0, 48.4)
    r([(-55.8, -26), (-45, -31.5), (-31, -2), (-41.5, 3.7)], 48.4, 51.5)
    o = [s.ring([(-17.6, -105), (-9.2, -107.2), (-8, -103), (14, -108.7), (14, -113.5), (19.5, -115.3), (26.3, -115), (26.3, -111), (32, -111), (32, -22.5),
                 (26.3, -22.5), (26.3, -17.9), (91, -17.9), (91, -18.8), (100.1, -18.8), (100.1, 0.3), (91.3, 0.3), (91.3, 14.8), (67, 14.8), (67, 35.8),
                 (77.3, 35.8), (77.3, 45.5), (67.5, 45.5), (67.5, 56.8), (46.9, 56.8), (42, 50), (42, 44.6), (3.6, 44.6), (3.6, 31), (4.5, 16.4), (-10.6, 16.6), (-13.8, 13.5),
                 (-26.7, -12.6), (-30.8, -10.4), (-24.7, 2.3), (-42, 11.4), (-47.3, 13.7), (-66.6, -25.6), (-61.7, -29.3), (-40, -39.6), (-47.2, -56), (-44.5, -60.5),
                 (-29, -81.4), (-14.5, -70.1), (-29.2, -49), (-29.3, -45.8), (-10, -6.5), (-5, -2.1), (6.2, -2), (6.5, -21.7), (14.5, -21.6), (14.5, -92.9), (-2.4, -86.7), (-11.3, -84.4)])]
    # Its mark: the tower, stepped at its ends, over the long wings in the park.
    mark = ['...#####...',
            '...#####...',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the park, over the lawn, as the institute's aerial photograph shows it.
    return {'o': o, 'p': p, 'v': 235, 'g': mark}
