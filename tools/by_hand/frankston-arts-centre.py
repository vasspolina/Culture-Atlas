"""Frankston Arts Centre (1995), by Daryl Jackson: a fly tower over a foyer with a curved canopy, and Cube37 beside it (pgav.org.au, Wikipedia).

The plan is measured on satellite pictures of several dates over OpenStreetMap's outline. From photographs of the front on Davey Street, one of
Cube37 (Wikimedia Commons) and an air view from the new forecourt (Public Galleries Association of Victoria, December 2025). Wikipedia
gives 22 m to the grid floor of the fly tower; its 25 m top is estimated from that. The other heights are estimates against the doors in the
photographs: foyer 11 m, canopy 7 m, west wing 8 m, Cube37 8 m and its glass box 6 m. The low rooms on the north and east are seen only from
above and their heights are guesses. The library behind and the shops beside Cube37 are other buildings.
`along` runs 119 degrees, with Davey Street; `out` runs to the street.
"""
import math


def draw(h):
    s = h.site(119, -38.14615, 145.12335)
    edge = [(-44, 28.2), (-37, 26.6), (-31, 26.4), (-25, 28.2), (-17, 29.8), (-11, 29.8), (-5, 29), (0, 27.4), (5, 25)]
    bow = [(9.5 + 12 * math.cos(math.radians(d)), 16.5 + 4 * math.sin(math.radians(d))) for d in range(0, 181, 15)]
    back = [(11.2 + 12.8 * math.cos(math.radians(d)), -13.5 - 3.5 * math.sin(math.radians(d))) for d in range(180, -1, -15)]
    p = [
        # The fly tower, its back wall bowed, and the auditorium in front of it.
        h.part(s.ring([(24, -.3), (-1.6, -.3)] + back), 0, 25),
        h.part(s.ring([(-2.5, -.3), (21.5, -.3)] + bow), 11, 13.2),
        # The foyer: a long upper wall over the glass, set back beneath it.
        h.part(s.ring([(-20, -17), (-1.6, -17), (-1.6, -.3), (24.8, -.3), (24.8, 24.8), (6, 24.8), (6, 22), (-20, 22)]), 0, 11),
        h.part(s.box(-20, 6, 22, 24.8), 6.9, 11),
        # The west wing and the canopy along both.
        h.part(s.ring([(-45.5, -6), (-20, -6), (-20, 24.5), (-31, 24.5), (-43.8, 27.5), (-45.8, 8)]), 0, 8),
        h.part(s.ring(edge + [(5, 22), (-20, 22), (-20, 24.5), (-31, 24.5), (-43.8, 27.5)]), 6.2, 6.9),
        # Stage and service rooms on the east and north, and the low wing on the north-west.
        h.part(s.ring([(-9, -28), (25.5, -28), (25.5, -24), (29.5, -24), (29.5, -.3), (24, -.3), (24, -17), (-9, -17)]), 0, 7),
        h.part(s.ring([(-28, -30.5), (-17.5, -30.5), (-17.5, -19), (-9, -19), (-9, -17), (-20, -17), (-20, -11), (-28, -11)]), 0, 4.5),
        # Cube37 across the lane, with the glass box on the street.
        h.part(s.ring([(31.8, .5), (49.5, .5), (49.5, 28.8), (34, 28.8), (34, 26), (30.8, 26)]), 0, 8),
        h.part(s.ring([(34, 28.8), (45.5, 28.8), (44.5, 35), (33.5, 32.2)]), 0, 6),
    ]
    p += [h.part(s.circle(a, o, .25, 10), 0, 6.2) for a, o in ((-29, 26.4), (-20.5, 28.4), (-11.5, 29), (-3, 27.7))]
    main = [(-45.5, -6), (-28, -6), (-28, -30.5), (-17.5, -30.5), (-17.5, -19), (-9, -19), (-9, -28), (25.5, -28), (25.5, -24), (29.5, -24), (29.5, -.3), (24.8, -.3), (24.8, 24.8), (5, 24.8)] + edge[::-1][1:] + [(-45.8, 8)]
    cube = [(31.8, .5), (49.5, .5), (49.5, 28.8), (45.5, 28.8), (44.5, 35), (33.5, 32.2), (34, 26), (30.8, 26)]
    mark = ['.....####..',
            '.....####..',
            '.....####..',
            '.....####..',
            '...#######.',
            '...#######.',
            '##########.',
            '###########',
            '#..#..#..##',
            '#..#..#..##']
    return {'o': [s.ring(main), s.ring(cube)], 'p': p, 'v': 45, 'g': mark}
