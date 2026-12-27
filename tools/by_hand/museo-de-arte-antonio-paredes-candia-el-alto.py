"""Museo de Arte Antonio Paredes Candia, Ciudad Satelite, El Alto. The museum opened on 29 May 2002 (Spanish Wikipedia). It is
built round what has the form of a water tower: a brick shaft between concrete columns under a wide concrete bowl with a round
painted drum on it. At its foot are a white faceted block with the name, over the entrance, and low wings along both streets.

Sources: OpenStreetMap ways 389268305 (the plot) and 727307641 (the round top); Esri aerial view (roofs, the drum 12.4 m
across); a photograph on perspectivatemporal.org from the street corner, the top cut off; one on Wikimedia Commons looking up at
the bowl and drum.

Measured: the drum's width, and the outline of the wings to about a metre, both from the aerial view. Estimated, against the doors
and gate in the street photograph: the block 8.3 m, the wings 6 to 6.8 m, the underside of the bowl 16 m. The drum's top,
22 m, is judged from the upward view and may be two metres out. The back was seen only from above. That it was a water tower
is read from its form; no source found says so.

The map puts the round top 6 m north of where the aerial view has it; the aerial view, which agrees with the mapped corners
of the plot, is followed.

Frame: h.site(90) at the point below: `along` runs east, `out` runs south, in metres.
"""
import math


def draw(h):
    s = h.site(90, -16.51968, -68.151386)
    part = h.part
    A, O = 3.0, 3.6           # the middle of the tower

    def octagon(r, turn=22.5):
        return s.ring([(A + r * math.cos(math.radians(turn + 45 * i)), O + r * math.sin(math.radians(turn + 45 * i))) for i in range(8)])
    p = [
        part(octagon(4.2), 0, 11.4),
        part(octagon(4.0), 11.4, 12.2),                       # a band of windows
        part(octagon(4.2), 12.2, 16.2),
    ]
    for i in range(8):                                        # the columns
        t = math.radians(22.5 + 45 * i)
        p.append(part(s.circle(A + 4.3 * math.cos(t), O + 4.3 * math.sin(t), .4, 8), 0, 16.6))
    for k, r in enumerate((4.9, 5.5, 6.0, 6.35)):             # the bowl
        p.append(part(s.circle(A, O, r), 16.2 + .6 * k, 16.8 + .6 * k))
    p += [
        part(s.circle(A, O, 5.8), 18.6, 21.6),                # the drum
        [[s.circle(A, O, 6.0)], 21.6, 22.2, .5, 'cone', None, 0],
        # the block with the name, over the entrance
        part(s.ring([(-1.6, -1), (-1.6, -9), (3, -11.6), (7.8, -9.4), (7.8, -1)]), 3.6, 8.3),
        part(s.ring([(-.8, -1), (-.8, -7), (3, -9), (7, -7.2), (7, -1)]), 0, 3.6),
        part(s.ring([(-1.8, -1), (-1.8, -9.1), (3, -11.9), (8, -9.6), (8, -1)]), 6.6, 6.9),
        # the wings
        part(s.ring([(-1.6, -8), (-6, -8.4), (-9, 4), (-16.6, 10.5), (-16.6, 16), (-11.6, 17.4), (1, 15), (1, 0), (-1.6, 0)]), 0, 6.2),
        part(s.ring([(7.8, -8), (10, -8.6), (11.6, -1), (15, 5), (15.2, 13), (1, 16.3), (1, 0), (7.8, 0)]), 0, 6.6),
    ]
    o = [s.ring([(-1.6, -9), (3, -11.6), (7.8, -9.4), (10, -8.6), (11.6, -1), (15, 5), (15.2, 13), (1, 16.3), (-11.6, 17.4), (-16.6, 16),
                 (-16.6, 10.5), (-9, 4), (-6, -8.4), (-1.6, -8)])]
    # Its mark: the drum on its bowl, the shaft, the wings at its foot.
    mark = ['..#######..',
            '..#..#..#..',
            '.#########.',
            '..#######..',
            '...#####...',
            '....#.#....',
            '....#.#....',
            '....###....',
            '...#####...',
            '#####.#####',
            '#####.#####']
    # From the street corner to the north, where the entrance is.
    return {'o': o, 'p': p, 'v': 190, 'g': mark}
