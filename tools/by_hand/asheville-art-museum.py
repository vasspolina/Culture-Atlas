"""Asheville Art Museum, 2 South Pack Square: the marble Pack Memorial Library of 1926 (Edward L. Tilton) at the
corner of the square, the glass-fronted west wing of 2019 beside it on Biltmore Avenue (Ennead Architects with ARCA
Design) with its metal-clad box hanging over the pavement, and behind both the north part of the Pack Place block
of 1992, which the museum took over whole. The Wortham theatre, the south part of the same block, is left out, as is
the restaurant building on Biltmore Avenue that the block wraps round.

The outline is OpenStreetMap's (way 379472904, "Asheville Art Museum"). Heights are measured from the North Carolina
laser scan of 2017 (NC_Phase5_Buncombe), above the square: library roof 12.2 m, the Pack Place roof 11.8 m with a
box of 14.9 m at its east side, the low south strip 5.6 m. In 2017 the west wing was a steel frame, so its heights
are read from photographs against the library (ashevilleart.org, clearscapes.com, arca-design.com, all naming the
museum): the glass hall a little under the library's cornice (11.5 m), the hanging box from about 6 to 14.5 m, the
stone slab at its south end 13.5 m. Those three are estimates.
`along` runs east, `out` runs south; the square is at low `out`, Biltmore Avenue at low `along`.
"""


def draw(h):
    s = h.site(90, 35.5944, -82.551)
    part, ring = h.part, s.ring
    library = [(-30.8, -46.2), (-6.6, -52.1), (-3.1, -38.0), (-27.3, -32.1)]
    wing = [(-43.8, -30.7), (-27.5, -34.6), (-27.3, -32.1), (-22, -33.4), (-17.6, -19.1), (-36.1, -14.5), (-38.6, -9.0)]
    slab = [(-39.6, -12.5), (-35.6, -13.5), (-34.5, -8.0), (-39.1, -6.9)]
    east = [(-22, -33.4), (-3.1, -38.0), (-1.1, -29.6), (25.9, -36.2), (28.8, -24.5), (37.5, 12), (4.5, 12.5), (4.5, -5),
            (-5, -7.5), (-9, -12.5), (-10, -20.5), (-17.6, -19.1)]
    box = [(19.5, -12), (32, -15.5), (37.5, 12), (24, 12)]
    south = [(-1.8, -2.5), (4.5, -5), (4.5, 12.5), (37.5, 12), (38.1, 13.2), (11.3, 19.8), (10.3, 15.5), (3.1, 17.3)]
    p = [part(ring(library), 0, 12.2),
         part(ring(wing), 0, 11.5),
         part(ring(slab), 0, 13.5),
         part(ring([(-46.3, -30.1), (-35.3, -32.7), (-32.6, -17.0), (-43.6, -14.4)]), 6, 14.5),     # the hanging box
         part(ring(east), 0, 11.8),
         part(ring(box), 0, 14.9),
         part(ring(south), 0, 5.6)]
    o = ring([(-30.8, -46.2), (-6.6, -52.1), (-1.1, -29.6), (25.9, -36.2), (28.8, -24.5), (38.1, 13.2), (11.3, 19.8),
              (10.3, 15.5), (3.1, 17.3), (-1.8, -2.5), (-5, -7.5), (-9, -12.5), (-10, -20.5), (-17.6, -19.1), (-36.1, -14.5),
              (-34.5, -8.0), (-39.1, -6.9), (-43.8, -30.7), (-27.5, -34.6)])
    mark = ['...........',
            '.......####',
            '######.####',
            '######.####',
            '#.#.##.....',
            '#.#.##.####',
            '######.#.#.',
            '#.#.##.####',
            '#.#.##.#.#.',
            '######.####',
            '######.#..#']
    return {'o': [o], 'p': p, 'v': 150, 'g': mark}
