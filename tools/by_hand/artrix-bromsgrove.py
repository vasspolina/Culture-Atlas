"""Artrix, Bromsgrove: an arts centre by Glenn Howells, built 2004-05 (Wikipedia).

Two plain boxes: a low dark brick one, nearly square, and a tall pale metal one, the theatre, rising out of its
east half. The tall box runs flush with the long side on the car park and stops about 2.5 m short of the entrance front, so the
brick base steps out under it at the corner where the glazed entrance is cut in.

Measured: the outline (OpenStreetMap way 54869293; satellite picture and lidar both put it about 2 m further east) and
both roof heights, flat, from Environment Agency 1 m lidar: 9 and 16.2 m above the car park. The entrance recess is
estimated from photographs of that corner. The north and west sides are known only from above.

`along` runs north-east, towards the car park (bearing 51.5), `out` south-east, towards the entrance front.
"""


def draw(h):
    s = h.site(51.5, 52.33867, -2.05155)
    part, box = h.part, s.box
    a0, a1, o0, o1 = -11.7, 16.8, -16.1, 11.6
    p = [
        # The brick base, with the entrance cut into the corner, and its solid top.
        part(s.ring([(a0, o0), (a1, o0), (a1, 7.9), (a1 - .8, 7.9), (a1 - .8, 11.1), (a1, 11.1), (a1, o1), (a0, o1)]), 0, 7.6),
        part(box(a0, a1, o0, o1), 7.6, 9),
        # The theatre.
        part(box(2, a1, o0, 8.9), 9, 16.2),
    ]
    # The entrance corner: the pale box over the dark base, the tall strip of glass.
    mark = ['..#########',
            '..#.......#',
            '..#.......#',
            '..#.......#',
            '..#.......#',
            '###########',
            '###########',
            '#..########',
            '#..########',
            '#..########',
            '#..########']
    # From the car park, towards the entrance corner.
    return {'o': [box(a0, a1, o0, o1)], 'p': p, 'v': 265, 'g': mark}
