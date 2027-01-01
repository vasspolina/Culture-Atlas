"""Museum of Indian Arts and Culture, Santa Fe: the state museum on Milner Plaza, Museum Hill, opened in 1987: low
stuccoed blocks in the Pueblo Revival manner, a taller block carrying the museum's name beside a porch on posts over
the carved entrance doors, and flat-roofed exhibition halls behind.

The plan is OpenStreetMap's outline (the way named for the museum), divided into its blocks on the Esri aerial
picture. No heights are published and the laser scans could not be read here. The front is read from photographs
taken on the plaza with the name on the wall (Alamy, Yelp, the venue's own listing), scaled by the entrance doors and
the porch's clear height (3 m): the name block 6.6 m, the porch roof 4.2 m, the entrance block behind it 4.6 m. The
west hall (6.5 m) is read from its end wall with the three figures in the same views; the halls behind (6 m) are
estimates, bounded by the plaza views, in which nothing rises above the name block.
`along` runs east (bearing 90), `out` runs south; the front faces south-west over the plaza.
"""


def draw(h):
    s = h.site(90, 35.66505, -105.92480)
    part = h.part
    hall = [(-37.0, 0.5), (-15.1, -39.3), (-12.1, -37.7), (-11.3, -39.3), (-0.1, -33.2), (-22.5, 8.3), (-26.0, 6.4)]
    rear = [(-0.1, -33.2), (-1.9, -34.2), (-2.7, -32.6), (-0.1, -31.2), (2.7, -36.4), (4.3, -35.6), (16.6, -28.9), (13.8, -23.8), (24.7, -17.9),
            (33.9, -12.9), (28.8, -3.5), (27.1, -4.4), (25.7, -1.8), (23.3, 3.0), (19.7, 1.0), (17.5, 4.9), (15.1, 5.6), (14.2, 5.1), (9.2, 14.0),
            (5.0, 11.6), (4.5, 12.0), (-10.4, 12.0), (-22.5, 8.3)]
    name = [(-29.8, 13.5), (-26.0, 6.4), (-10.4, 12.0), (-11.7, 15.0), (-21.4, 19.5), (-24.8, 21.6)]
    entry = [(-21.4, 19.5), (-11.7, 15.0), (-10.4, 12.0), (4.5, 12.0), (2.3, 15.6), (8.3, 25.1), (-9.8, 36.5), (-12.9, 31.5), (-13.6, 32.0)]
    porch = [(-23.9, 21.0), (-16.1, 33.6), (-13.6, 32.0), (-21.4, 19.5)]
    p = [
        part(s.ring(hall), 0, 6.5),
        part(s.ring(rear), 0, 6.0),
        part(s.ring(name), 0, 6.6),
        part(s.ring(entry), 0, 4.6),
        # The porch: a roof on posts along the front.
        part(s.ring(porch), 3.0, 4.2),
    ]
    for k in range(5):
        a, o = -23.6 + (7.8 * k / 4) * 0.94, 21.3 + (12.6 * k / 4) * 0.94
        p.append(part(s.box(a - 0.2, a + 0.2, o - 0.2, o + 0.2), 0, 3.0))
    outline = s.ring([(-37.0, 0.5), (-25.3, -21.1), (-27.7, -22.4), (-20.1, -36.7), (-17.3, -35.2), (-15.1, -39.3), (-12.1, -37.7), (-11.3, -39.3),
                      (-1.9, -34.2), (-2.7, -32.6), (-0.1, -31.2), (2.7, -36.4), (4.3, -35.6), (16.6, -28.9), (13.8, -23.8), (24.7, -17.9),
                      (33.9, -12.9), (28.8, -3.5), (27.1, -4.4), (25.7, -1.8), (23.3, 3.0), (19.7, 1.0), (17.5, 4.9), (15.1, 5.6), (14.2, 5.1),
                      (9.2, 14.0), (5.0, 11.6), (2.3, 15.6), (8.3, 25.1), (-9.8, 36.5), (-12.9, 31.5), (-16.1, 33.6), (-23.9, 21.0), (-24.8, 21.6),
                      (-29.8, 13.5), (-26.0, 6.4)])
    # The tall name block on the left, the porch on posts and the low wing to its right.
    mark = ['...........',
            '...........',
            '...........',
            '####.......',
            '####.......',
            '####.......',
            '###########',
            '####.......',
            '####.#.#.#.',
            '####.#.#.#.',
            '####.#.#.#.']
    return {'o': [outline], 'p': p, 'v': 49, 'g': mark}
