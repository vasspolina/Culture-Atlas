"""Vorres Museum, Paiania: a walled group of low white buildings round a paved court. Flat-roofed galleries of contemporary art close
the north side in a folded line, a glazed wing the west; on the south stand a tile-roofed house with its gable to the court, a two-storey
tile-roofed house behind it, and flat galleries running back to the old village houses at the south end. (Opened in 1983: the museum.)

OpenStreetMap does not map it. Plan: read off the Hellenic Cadastre's orthophoto (2007-2009, about 20 cm), checked against Esri's aerial.
Heights: solved from five photographs taken in the court, scaled by that plan and an eye height of 1.6 m: north galleries 4.6, 5.4 and
4.8 m from west to east, glazed wing 4.5, south gallery 4.3, gabled house 3.2 at the eaves and 4.4 at the ridge; good to about 0.3 m.
Less sure, to about 1 m, because they stand further back: the two-storey house (eaves 5.8, ridge 7.0), the white cube beside it (6.7) and
the flat-topped house at the south end (6.6), read with the same cameras. Estimated: the block east of the gate wall (4.0), and the old tiled houses at the south
end, which no photograph shows whole (eaves 3.2, ridge 4.4, on the ground's level at the court).
Left out: garden and court walls, chimneys, the pools, the sculptures, the pergola at the gate.

`along` runs east, `out` south.
"""


def draw(h):
    s = h.site(90, 37.95315, 23.84725)
    P = h.part

    def flat(z, *pts):
        return P(s.ring(pts), 0, z)

    def tiled(eave, ridge, shape, falls, *pts):
        q = P(s.ring(pts), 0, ridge, round(ridge - eave, 2), shape)
        q[5] = falls
        return q
    north = [(-19.5, -35.3), (-7.3, -34), (6.5, -33), (5.7, -30), (12.2, -27.5), (13, -32.3), (18.9, -31.5), (18.4, -24.8), (15.1, -17.4),
             (2.5, -23.1), (-1.9, -26), (-7.1, -25.6), (-11.3, -28.2), (-16.6, -27.1)]
    west = [(-19.9, -11.2), (-16.4, -8), (-14.7, -5.1), (-13, 4.2), (-16.8, 5.2), (-16.1, 11.7), (-11.1, 11.9)]
    p = [flat(4.6, (-19.5, -35.3), (-7.3, -34), (-7.1, -25.6), (-11.3, -28.2), (-16.6, -27.1), (-20.8, -27.5)),
         flat(5.4, (-7.3, -34), (6.5, -33), (5.7, -30), (2.5, -23.1), (-1.9, -26), (-7.1, -25.6)),
         flat(4.8, (5.7, -30), (12.2, -27.5), (13, -32.3), (18.9, -31.5), (18.4, -24.8), (15.1, -17.4), (2.5, -23.1)),
         flat(4.0, (21.6, -31.1), (28.1, -30), (24.7, -22.9), (19.1, -24.6)),
         flat(4.5, (-20.8, -27.5), (-16.6, -27.1), (-19.9, -11.2), (-23.7, -11.9)),
         flat(4.6, (-23.7, -11.9), (-19.9, -11.2), (-16.4, -8), (-14.7, -5.1), (-13, 4.2), (-16.8, 5.2), (-21.6, 5.2), (-21.7, -.5), (-23.8, -.5), (-24.8, -8)),
         flat(3.8, (-21.6, 5.2), (-16.8, 5.2), (-16.1, 11.7), (-11.1, 11.9), (-11.3, 16.9), (-14.9, 15.5), (-16.4, 22.2), (-21.4, 9.6)),
         flat(4.3, (-4.8, -7.1), (.8, -6.1), (0, -.5), (2.1, .4), (4.6, 5.4), (-.8, 18.4), (-11.3, 16.9), (-9.9, 6.2), (-7.3, 0)),
         # the house with its gable to the court, the two-storey house, the white cube between them
         tiled(3.2, 4.4, 'gabled', 98, (2.4, -11.4), (9.6, -10.2), (9.0, -3.0), (1.4, -4.6)),
         tiled(5.8, 7.0, 'hipped', 204, (3.8, -4.7), (11.5, -1.3), (9.6, 4.0), (2.1, .4)),
         flat(6.7, (1.7, -4.7), (3.6, -4.4), (2.6, -1.7), (.9, -2.2)),
         # the south end
         flat(6.6, (-11.3, 17.1), (-5.5, 18.8), (-6.8, 22.9), (-12.9, 21.7)),
         tiled(3.2, 4.4, 'gabled', 197, (-12.9, 21.7), (-6.8, 22.9), (-8, 29.5), (-14.5, 27)),
         tiled(3.2, 4.4, 'gabled', 198, (1.7, 14.4), (15.5, 18.8), (12.6, 26), (-1.2, 21.6)),
         flat(2.8, (-1.2, 21.6), (10.4, 25.3), (8.4, 29.5), (-1.8, 26.2)),
         tiled(3.2, 4.4, 'gabled', 104, (17, 19.5), (21, 20.5), (19.6, 27.2), (15.6, 26)),
         tiled(3.2, 4.4, 'gabled', 104, (-3.4, 28), (.8, 29.4), (-1.6, 38.6), (-7, 36.8))]
    o = north + [(-19.9, -11.2)] + west[1:] + [(-9.9, 6.2), (-7.3, 0), (-4.8, -7.1), (.8, -6.1), (2.4, -11.4), (9.6, -10.2), (9.2, -2.3), (11.5, -1.3), (9.6, 4),
                                               (4.3, 4.6), (4.6, 5.4), (1.3, 14.2), (15.5, 18.8), (12.6, 26), (8.4, 29.5), (-1.8, 26.2), (-6, 23.5),
                                               (-8, 29.5), (-14.5, 27), (-12.9, 21.7), (-11.3, 16.9), (-14.9, 15.5), (-16.4, 22.2), (-21.4, 9.6), (-21.7, -.5),
                                               (-23.8, -.5), (-24.8, -8), (-23.7, -11.9), (-20.8, -27.5)]
    parts = [[(21.6, -31.1), (28.1, -30), (24.7, -22.9), (19.1, -24.6)], [(17, 19.5), (21, 20.5), (19.6, 27.2), (15.6, 26)],
             [(-3.4, 28), (.8, 29.4), (-1.6, 38.6), (-7, 36.8)]]
    return {'o': [s.ring(o)] + [s.ring(x) for x in parts], 'p': p, 'v': 160,
            'g': ['......##...',
                  '.....####..',
                  '..#..####..',
                  '.###.####..',
                  '###########',
                  '###########',
                  '##.#####.##',
                  '##.#####.##']}
