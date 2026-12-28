"""Musee des impressionnismes Giverny: a low museum set into the hillside as a run of flat planted terraces with pale stone
edges, each a little higher than the one below. Three long terraces step up on the west with slots of roof light between
them; a taller central roof crosses them behind the sunken entrance court; two lower roofs step down on the east.

Architect Philippe Robert (Reichen et Robert), opened as the Musee d'Art Americain in 1992 (mdig.fr, Google Arts & Culture).
Sources: photographs (mdig.fr, the garden front and roofs from the air; givernytoursfromparis.com, the gate and
the front behind it); OpenStreetMap for the outline; IGN aerial photograph and LiDAR HD. Measured: the outline and every roof level.
The site slopes, so all heights are above one level, the entrance court (about 20.6 m above the sea): west terraces 5.3, 6.3
and 7.2 m, centre 6.7 m, east roofs 5.5 and 4.8 m. At the back the hill rises about 2 to 5 m against the walls, which the
drawing cannot show. Estimated: the thickness of the roof-light beams.
The vine-covered shelter over the cafe tables is left out.

Frame: h.site(113.7, 49.0763, 1.53128): `along` runs east-south-east down the garden front, `out` runs south-south-west
to the garden, in metres.
"""


def draw(h):
    s = h.site(113.7, 49.0763, 1.53128)
    P = h.part
    b = s.box
    r = s.ring
    p = [
        # lowest west terrace, with its roof-light slot at the back
        P(r([(-43.9, 4.6), (-16.0, 4.6), (-16.0, 5.6), (-7.4, 5.6), (-7.4, 14.0), (-43.9, 14.0)]), 0, 5.3),
        P(b(-43.9, -16.0, 2.4, 4.6), 0, 3.8),
        P(b(-43.9, -37.7, 0.0, 2.4), 0, 5.3),
        # middle west terrace
        P(r([(-37.7, -8.4), (-16.0, -8.4), (-16.0, -7.5), (-6.7, -7.5), (-6.7, 0.2), (-7.4, 0.2), (-7.4, 5.6), (-16.0, 5.6),
             (-16.0, 2.4), (-37.7, 2.4)]), 0, 6.3),
        P(b(-37.7, -16.0, -11.0, -8.4), 0, 4.4),
        P(b(-37.7, -16.0, -12.4, -11.0), 0, 6.3),
        # highest west terrace
        P(r([(-31.6, -15.8), (-29.0, -15.8), (-28.9, -21.7), (-6.9, -21.7), (-6.9, -7.5), (-16.0, -7.5), (-16.0, -11.0),
             (-31.6, -11.0)]), 0, 7.2),
        P(b(-26.9, -7.5, -24.0, -21.7), 0, 5.6),
        P(b(-26.9, -7.5, -25.4, -24.0), 0, 7.2),
        # central roof
        P(r([(-9.8, 0.3), (-9.8, -7.5), (-6.9, -7.5), (-6.9, -17.6), (8.0, -17.6), (8.0, -22.1), (19.6, -22.1), (19.6, -11.6),
             (11.0, -11.6), (11.0, 0.3)]), 0, 6.7),
        # east roofs
        P(r([(11.0, -11.6), (32.2, -11.6), (32.2, 4.4), (7.1, 4.4), (7.1, 0.3), (11.0, 0.3)]), 0, 5.5),
        P(r([(32.2, -11.9), (42.2, -11.9), (42.3, -13.5), (46.9, -13.6), (46.8, -2.8), (32.2, -2.8)]), 0, 4.8),
        # low grey roof on the garden
        P(b(21.5, 36.8, 4.4, 11.0), 0, 4.9),
        P(b(32.2, 36.8, -2.8, 4.4), 0, 4.9),
    ]
    return {
        'o': [r([(-43.9, 14.0), (-7.4, 14.0), (-7.4, 0.3), (7.1, 0.3), (7.1, 4.4), (21.5, 4.4), (21.5, 11.0), (36.8, 11.0), (36.8, -2.8),
                 (46.8, -2.8), (46.9, -13.6), (42.3, -13.5), (42.2, -11.9), (19.6, -11.9), (19.6, -22.1), (8.0, -22.1),
                 (8.0, -17.6), (-6.9, -17.6), (-6.9, -25.4), (-26.9, -25.4), (-28.9, -21.7), (-29.0, -15.8),
                 (-31.6, -15.8), (-31.6, -12.4), (-37.7, -12.4), (-37.7, 0.0), (-43.9, 0.0)])],
        'p': p,
        'v': 24,
        'g': [
            '..####.....',
            '..#######..',
            '.####...#..',
            '.########..',
            '####.#####.',
            '###########',
            '####.######',
            '####..###..',
        ],
    }
