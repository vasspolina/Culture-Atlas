"""Chapelle des Cordeliers, Sarrebourg: the choir that is left of a Franciscan church, one tall vessel with buttresses, a many-sided
east end and a steep tiled roof, and a lower annex along its north side. The church was pulled down in 1970 and the choir, of 1269,
kept (memotransfront.uni-saarland.de); its open west end holds Chagall's window.

Measured: the plan, OpenStreetMap's outline, which agrees with IGN's aerial; every height, from IGN's LiDAR HD surface: walls 15.6 m,
ridge 20, annex 8.4 rising to 11, the piece of old wall at the south-west corner 14 falling to 10.
Seen: the east end with the annex (the tourist office's site) and an old photograph of the buttresses (Ministry of Culture). The west
front was not seen in a photograph.
Estimated: the height of the buttresses (12.5 m; the surface model gives 10 to 14). The small dormers are left out.

`along` runs from the west front to the east end (bearing 103), `out` runs from the annex to the garden on the south.
"""


def draw(h):
    B = 103
    s = h.site(B, 48.735249, 7.05322)
    b, r, part = s.box, s.ring, h.part

    def slope(pts, eave, ridge, down):
        q = part(r(pts), eave, ridge, ridge - eave, 'skillion')
        q[5] = down % 360
        return q

    V, T, R, X = 15.6, 20, -0.9, 4.5      # wall, ridge, line of the ridge, its east end
    W = -14.7
    p = [part(r([(W, -5.7), (6.8, -5.7), (10, -2.3), (10, 0.8), (6.9, 3.9), (W, 3.9)]), 0, V),
         slope([(W, R), (X, R), (6.9, 3.9), (W, 3.9)], V, T, B + 90),
         slope([(W, -5.7), (6.8, -5.7), (X, R), (W, R)], V, T, B - 90),
         slope([(6.9, 3.9), (X, R), (10, 0.8)], V, T, B + 45),
         slope([(10, 0.8), (X, R), (10, -2.3)], V, T, B),
         slope([(10, -2.3), (X, R), (6.8, -5.7)], V, T, B - 43),
         # annex
         part(b(W, 2.8, -10, -5.7), 0, 8.2),
         slope([(W, -10), (2.8, -10), (2.8, -5.7), (W, -5.7)], 8.2, 11.2, B - 90),
         # piece of the old wall
         part(b(-14.6, -13.7, 3.9, 8.1), 0, 10),
         slope([(-14.6, 3.9), (-13.7, 3.9), (-13.7, 8.1), (-14.6, 8.1)], 10, 14, B + 90)]
    # buttresses: south side, west front, east end
    H = 12.5
    p += [part(b(a, a + 0.9, 3.9, 5.4), 0, H) for a in (-8.3, -2.9, 2.6)]
    p += [part(b(-16.1, W, o, o + 1.1), 0, H) for o in (-6.2, 3.3)]
    p += [part(b(2.9, 3.9, -7.2, -5.7), 0, H)]
    p += [part(r(q), 0, H) for q in ([(6.9, 3.9), (7.8, 3.5), (8.5, 4.7), (7.7, 5.2)],
                                    [(9.4, 1.5), (10, 0.7), (11.1, 1.6), (10.6, 2.3)],
                                    [(9.6, -3), (10, -2.2), (11.3, -2.8), (11, -3.6)],
                                    [(6.8, -5.7), (7.7, -5.4), (8.2, -6.7), (7.3, -7.1)])]
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '..##.#.##..',
            '.###.#.###.',
            '.###.#.###.',
            '.###.#.###.',
            '.###.#.####',
            '.#########.',
            '.#########.']
    o = r([(W, -10), (2.8, -10), (2.8, -5.7), (6.8, -5.7), (10, -2.3), (10, 0.8), (6.9, 3.9), (-13.7, 3.9), (-13.7, 8.1), (-14.6, 8.1)])
    # The east end, with the buttressed south side.
    return {'o': [o], 'p': p, 'v': 310, 'g': mark}
