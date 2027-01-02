"""The Stag, London Road, Sevenoaks: theatre and cinema behind a brick street front.

Outline: OpenStreetMap way 27762388. Heights: Environment Agency 1 m lidar, laid on the outline with a shift of 1.8 m,
all measured from the pavement of London Road: street front 10.8 m, block behind it 13.7 m, ridge over the auditorium
16.3 m, the ranges at the back 11.2 to 12.2 m with lean-tos of 6.4 to 6.7 m on both sides. The ground at the back lies
about 1.7 m higher; the drawing has level ground. Checked on photographs of the front from both ends and on the aerial.
The return of
the front wall along the lane, about 4 m long, is read from two photographs. The canopy, solar panels and roof plant are left out, and so is the small yard on the south side.
`along` runs north-east, towards the street, `out` runs south-east.
"""


def draw(h):
    s, p = h.site(49, 51.270016, 0.191853), h.part
    up = s.slope
    parts = [
        p(s.box(-40, -29.3, -2.6, 13.7), 0, 8.2),                                                                 # back ranges
        up([(-40, -2.6), (-40, 13.7)], [(-32.8, -2.6), (-32.8, 13.7)], 8.2, 11.2),
        p(s.box(-32.8, -29.3, -2.6, 13.7), 8.2, 9.8),
        up([(-29.3, -2.6), (-29.3, 13.7)], [(-32.8, -2.6), (-32.8, 13.7)], 9.8, 11.2),
        p(s.box(-29.3, -20.7, -2.6, 13.7), 0, 12.2, 2.4, 'gabled'),
        p(s.box(-20.7, -15, -2.6, 13.7), 0, 9.8),
        up([(-20.7, -2.6), (-20.7, 13.7)], [(-15, -2.6), (-15, 13.7)], 9.8, 12.4),
        p(s.box(-40, -17, -6.8, -2.6), 0, 6.7),                                                                   # lean-tos
        p(s.box(-40, -15, 13.7, 17.6), 0, 6.4),
        p(s.box(-15, 15.6, -5.3, 13.7), 0, 12.4),                                                                 # auditorium
        up([(-15, -5.3), (15.6, -5.3)], [(-7.3, 4.3), (15.6, 4.3)], 12.4, 16.3),
        up([(-15, 13.7), (15.6, 13.7)], [(-7.3, 4.3), (15.6, 4.3)], 12.4, 16.3),
        up([(-15, -5.3), (-15, 13.7)], [(-7.3, 4), (-7.3, 4.6)], 12.4, 16.3),
        p(s.box(15.6, 22.7, -3, 9.6), 0, 13.7),
        p(s.box(15.6, 20.5, -5.3, -3), 0, 10.8),
        p(s.box(20.3, 22.7, 9.6, 13.7), 0, 9.2),
        p(s.ring([(20.5, -5.3), (29.6, -5.3), (29.6, 4), (22.7, 4), (22.7, -3), (20.5, -3)]), 0, 8),               # front rooms
        p(s.box(22.7, 29.6, 4, 13.7), 0, 9.7),
        p(s.box(29.6, 30.4, -5.3, 13.7), 0, 10.8),                                                                # street front
        p(s.box(25.6, 29.6, -5.3, -4.8), 0, 10.8),                                                                # its return along the lane
    ]
    return {'o': [s.ring([(-40, -6.8), (-17, -6.8), (-17, -5.3), (30.4, -5.3), (30.4, 13.7), (20.3, 13.7), (20.3, 9.6), (15.6, 9.6), (15.6, 13.7), (-15, 13.7), (-15, 17.6), (-40, 17.6)])],
            'p': parts, 'v': 207,
            'g': ['.#########.',
                  '###########',
                  '##.##.##.##',
                  '#..#..#..##',
                  '#..#..#..##',
                  '#..#..#..##',
                  '###########',
                  '###########',
                  '#.#..#..#.#',
                  '#.#..#..#.#']}
