"""Storyhouse, Hunter Street and Northgate Street, Chester: the brick Odeon cinema of 1936 with the theatre built behind it.

Bennetts Associates turned the cinema into a theatre, library and cinema, opened in 2017 (press accounts of the project).
Measured: heights and most of the plan from the Environment Agency's open 1 m lidar (first return), shifted onto the
neighbouring map outlines (2 m west, about 1 m north) and counted from the pavement on Hunter Street (29.85 m above
sea; the ground falls 1.2 m to the west end). OpenStreetMap's outline (way 166805720) is about 1 m short on the south
and west sides, where the glass storeys overhang.
Seen in photographs: both ends, the Hunter Street side and the corner tower.
Estimated: the height of the overhang (4.5 m), the underside of the copper box (12.6 m) and the canopy's thickness.
Left out: the lower shops to the north on Northgate Street, which stand apart across a 2 m alley (no source places them
in Storyhouse), and the plant on the roofs.
`along` runs at 70 degrees (towards Northgate Street), `out` at 160 degrees (Hunter Street).
"""


def draw(h):
    s = h.site(70, 53.192676, -2.893177)
    P = h.part
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': P(s.box(a0, a1, o0, o1), b, t, r, k)
    slope = B(-22, 6.5, 9.9, 13.9, 0, 14.7, 2.5, 'skillion')      # the green roof over the old side wall
    slope[5] = 160
    o = [(-72, -13.4), (-41, -13.4), (-41, -12), (17, -12), (20, -11), (25.4, -11), (25.4, 13.9), (-31.5, 13.9), (-31.5, 15.6),
         (-45.5, 15.6), (-45.5, 13.9), (-72, 13.9)]
    p = [
        # the theatre: brick ground floor, then two glass storeys that overhang it
        B(-70.4, -26.5, -12.4, 13.0, 0, 4.5),
        B(-72, -26.5, -12.4, 13.9, 4.5, 12.2),
        B(-65.2, -50.6, -7.8, 10.6, 12.2, 21.1),           # fly tower
        B(-58.5, -43, -13.4, -7.8, 0, 17.7),
        B(-50.6, -30, -7.8, 10.9, 12.2, 19.0),              # auditorium
        B(-45.5, -31.5, 10.9, 15.6, 12.6, 19.0),            # copper-clad studio, hung over the street
        B(-30, -26.5, -11.6, 10.9, 12.2, 13.4),
        # the old cinema
        B(-26.5, 12, -11.8, 9.9, 0, 14.8),
        B(-26.5, -22, 9.9, 14.2, 0, 15.0),                  # brick pier at the join
        slope,
        B(6.5, 10, 9.9, 14.2, 0, 14.9),                     # brick pier beside the entrance
        B(12, 20, -10.8, 10.4, 0, 14.0),
        B(20, 25.2, -10.8, 5, 0, 10.5),                     # three storeys on Northgate Street
        # the corner tower, its corners stepped in
        B(18.4, 25.2, 4.4, 10.2, 0, 15.6),
        P(s.ring([(19.4, 5), (24.4, 5), (24.4, 8.8), (23, 10.4), (19.4, 10.4)]), 15.6, 17.1),
        B(10, 25.4, 10.2, 13.7, 3.6, 4.2),                  # canopy over the entrance
    ]
    return {'o': [s.ring(o)], 'p': p, 'v': 292,
            'g': ['.....####..',
                  '.....#.##..',
                  '.....#.##..',
                  '..####.##..',
                  '#######.##.',
                  '#######.###',
                  '#######.###',
                  '..########.',
                  '###########',
                  '##.#.#.#.##']}
