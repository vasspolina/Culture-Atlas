"""The Wolfsonian-FIU, 1001 Washington Avenue, Miami Beach: a former storage house, all closed white walls, with a narrower tower standing on
its roof in steps, on the corner of 10th Street.

Plan and heights: measured on the open USGS / NOAA laser survey of 2019, which agrees with the aerial and with OpenStreetMap's outline
(way 449002308) within half a metre; the wall scaled from a photograph square to the front comes to 20.0. Metres above the pavement of
Washington Avenue: parapet 20.1, roof 19.0, the four corner boxes 21.6 and 22.5, side blocks of the tower 27.1, tower 29.4, its two rear
blocks 31.6, the shafts on them 33.7. The narrow yard open to the ground at the back is measured too.
Photographs: art-facts.com, 10best.com, artburstmiami.com, miamibeachvisitorcenter.com.
Left out: the terracotta door surround and friezes, panels and pilasters, windows, flags, tabs on the parapet, small roof machinery, and the low
buildings beside it on the north.

`along` runs south-south-west down Washington Avenue, `out` to the avenue; 0, 0 is 25.780915, -80.132463.
"""


def draw(h):
    s = h.site(191.4, 25.780915, -80.132463)
    B = lambda a0, a1, o0, o1, b, t: h.part(s.box(a0, a1, o0, o1), b, t)
    a0, a1, o0, o1 = -15.2, 15.5, -14.9, 14.9
    yard = [(2.7, o0), (2.7, -9.2), (-2.5, -9.2), (-2.5, o0)]
    body = [(a0, o0), (a0, o1), (a1, o1), (a1, o0)] + yard
    w = 0.5
    p = [h.part(s.ring(body), 0, 19.0),
         B(a0, a1, o1 - w, o1, 19, 20.1), B(a0, a0 + w, o0, o1 - w, 19, 20.1), B(a1 - w, a1, o0, o1 - w, 19, 20.1),
         B(a0 + w, -9.6, o0, o0 + w, 19, 20.1), B(9.9, a1 - w, o0, o0 + w, 19, 20.1),
         # The tower, with its parapet on three sides, and the two blocks behind it either side of the yard.
         B(-9.6, 9.9, -8.0, 9.7, 19, 28.6), B(-2.5, 2.7, -9.2, -8.0, 19, 29.4),
         B(-9.6, 9.9, 9.2, 9.7, 28.6, 29.4), B(-9.6, -9.1, -7.8, 9.2, 28.6, 29.4), B(9.4, 9.9, -7.8, 9.2, 28.6, 29.4),
         B(-9.6, -2.5, o0, -7.8, 19, 31.6), B(2.7, 9.9, o0, -7.8, 19, 31.6),
         B(-7.4, -4.6, -12.8, -9.9, 31.6, 33.7), B(4.9, 7.7, -12.8, -9.9, 31.6, 33.7)]
    for lo, hi in ((-7.8, -2.4), (3.4, 9.1)):      # the side blocks, two on each flank
        p += [B(-13.6, -9.6, lo, hi, 19, 27.1), B(9.9, 13.9, lo, hi, 19, 27.1)]
    for a in (-13.5, 10.6):                          # the boxes at the four corners of the roof
        p += [B(a, a + 3.1, 10.3, 13.3, 19, 22.5), B(a, a + 3.1, -12.6, -9.2, 19, 21.6)]
    return {'o': [s.ring(body)], 'p': p, 'v': 78,
            'g': ['..#######..',
                  '..##...##..',
                  '.#########.',
                  '.#########.',
                  '###########',
                  '#.........#',
                  '###########',
                  '#...###...#',
                  '#...#.#...#',
                  '#...#.#...#']}
