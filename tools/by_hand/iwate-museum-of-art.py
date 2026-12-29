"""Iwate Museum of Art, Morioka, by Nihon Sekkei (opened 2001): a long building bent like a bow along the edge of a park.

Parallel curved bands run its whole length: on the park side a wall that hangs over a recessed colonnade, then the roof of the
grand gallery, then a strip of glass that stands above everything and lights it. The entrance is on the north, under a curved
canopy on columns below a blank curved wall. The galleries are plain blocks behind the curve.
Plan: OpenStreetMap and the aerial of Japan's mapping agency; the PLATEAU city model (Morioka, 2024) gives the same outline and the
height, 14.6 m, taken here for the top of the glass. The other heights are estimated from photographs (Japan National Tourism
Organization, Wikimedia Commons, iwatetabi.jp) with the canopy at 3.6 to 5.2 m, and from the shadows on the aerial: curved walls
10.8 and 11.8 m, galleries 9.3 and 12 m, the blocks by the entrance 6 to 8 m. The west side was seen only from above. Left out: the
round skylights, the skylight rows on the galleries, and the walled service yard on the west.
`along` runs east from the pin, `out` runs south.
"""


def draw(h):
    s = h.site(90, 39.6935, 141.12488889)
    # The curves, north to south: outer edge on the park, back of the colonnade, edge of the gallery roof, glass, entrance wall.
    A = [(31.1, -13.9), (25.9, -7.5), (21.7, -1.7), (17.1, 6.5), (14.6, 16.7), (12.5, 25.8), (11.4, 36.2), (10.7, 47.2), (9.2, 74), (7.7, 101.2)]
    A2 = [(28.6, -16.1), (23.3, -9.5), (18.8, -3.3), (14, 5.5), (11.5, 16), (9.3, 25.4), (8.2, 36), (7.5, 47), (6, 74), (4.5, 101.1)]
    B = [(23.8, -20.3), (19.2, -12.5), (14, -2.8), (8.6, 8), (5, 20.5), (2.7, 32), (1.4, 45), (.8, 58), (0, 78), (-1, 100.9)]
    C = [(19.2, -24.4), (13.2, -17), (7, -7.5), (1.8, 4.5), (-1.8, 19), (-3.9, 32), (-5.2, 45), (-5.9, 58), (-6.8, 78), (-7.8, 100.7)]
    D = [(17.2, -26.3), (11, -18.7), (4.8, -8.9), (-.5, 3.4), (-4.2, 18.5), (-6.3, 31.7), (-7.6, 45), (-8.3, 58), (-9.2, 78), (-10.2, 100.6)]
    N = [(20.3, -44.7), (12, -38.4), (6.5, -30), (-1.7, -18), (-7, -9), (-11.4, -.5), (-14.6, 10), (-16.6, 20), (-17, 26)]
    p = []

    def band(one, two, base, top):
        """A curved band between two lines that both run north to south."""
        p.append(h.part(s.ring(one + two[::-1]), base, top))

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # The park side, over its colonnade.
    band(A, B, 3.8, 10.8)
    band(A2, B, 0, 3.8)
    for (a, o), (c, q) in zip(A, A[1:]):
        for f in ((.3, .8) if q - o < 20 else (.15, .4, .65, .9)):
            x, y = a + (c - a) * f - .9, o + (q - o) * f
            box(x - .4, x + .4, y - .4, y + .4, 3.8)
    # The gallery roof and the strip of glass.
    band(B, C, 0, 11.8)
    band(C, D, 0, 14.6)
    # The entrance wall, with its square north-east end, and the canopy on columns.
    p.append(h.part(s.ring([(20.3, -44.7), (26.8, -35.7), (17.2, -26.3)] + D[1:5] + [(-5.4, 26)] + N[::-1][:-1]), 0, 11.8))
    edge = [(12.8, -45.4), (3.1, -36.9), (-.8, -31.4), (-3.8, -27.2), (-11.1, -15.1)]
    p.append(h.part(s.ring(edge + [(-3.6, -15.1), (-1.7, -18), (6.5, -30), (12, -38.4), (16.4, -41.6)]), 3.6, 5.2))
    for a, o in ((11.8, -43.2), (7.6, -39.5), (3.6, -35.8), (.6, -31.7), (-2.4, -27.4), (-5.4, -22.5), (-8.4, -17.5)):
        box(a - .4, a + .4, o - .4, o + .4, 3.6)
    # The galleries.
    p.append(h.part(s.ring([(-52, -14.4), (-11.1, -15.1), (-3.6, -15.1), (-7, -9), (-11.4, -.5), (-14.6, 10), (-16.6, 20), (-17, 26), (-54, 26)]), 0, 9.3))
    p.append(h.part(s.ring([(-54, 26), (-5.4, 26), (-6.3, 31.7), (-7.6, 45), (-8.3, 58), (-9.2, 78), (-10.2, 101), (-21.6, 100.5), (-21.2, 92), (-57, 91), (-55.5, 52)]), 0, 12))
    # Lower rooms along the west and south, and the two blocks beside the entrance.
    p.append(h.part(s.ring([(-65.8, 19.6), (-54, 20), (-55.5, 52), (-57, 91), (-21.2, 92), (-21.6, 100), (-70.2, 98)]), 0, 5))
    box(-58, -52, -14, 20, 5)
    box(-50, -25.5, -28, -14.6, 8)
    box(-43.4, -25, -43, -28, 6)
    o = s.ring(A[:1] + [(17.2, -26.3), (26.8, -35.7), (20.3, -44.7), (16.4, -41.6)] + edge + [(-26.1, -16.7), (-24.5, -42.2), (-42.8, -43.3), (-44, -28), (-50, -28),
               (-50.9, -14), (-58, -14), (-58, 19.8), (-65.8, 19.6), (-70.2, 98), (7.7, 101.2)] + A[::-1][1:-1])
    # From the entrance: the strip of glass above the long wall, the canopy on its columns, the low block at the right.
    mark = ['...###.....',
            '...#######.',
            '###########',
            '###########',
            '###########',
            '...........',
            '###########',
            '.#.#.#.####',
            '.#.#.#.####']
    return {'o': [o], 'p': p, 'v': 200, 'g': mark}
