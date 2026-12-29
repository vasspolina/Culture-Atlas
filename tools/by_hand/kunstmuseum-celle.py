"""Kunstmuseum Celle mit Sammlung Robert Simon, Schlossplatz 7, Celle: the glass cube that fills the gap in the row on the square, and behind it the long
metal-roofed hall, the glazed corridor beside it and the head building at the back.
Hall, corridor and head building: Walter von Lom, 1993; cube: Ahrens Grabenhorst Architekten, 2006 (Bauwelt 30/2006, which prints plans and
sections at 1:500 and gives the cube as 10 m on every edge).

Measured: Lower Saxony's open surface model (1 m, 2016), LoD2 building model and 20 cm aerial. Heights are above the pavement of the square, 38.6 m above
the sea: cube 10.6 m, hall eaves 11.4 and ridge 15.6, corridor 12.8, low block with the curved wall 7.9, head building 11.4 to 14.9.
From the published plans and photographs of the square (Bing image search thumbnails): the seam between clear and frosted glass at about 3.7 m.
Estimated: the corridor's eaves (12.2 m) and the thickness of the free-standing curved wall.
The old Bomann-Museum next door, which shares the address, is another museum and is not drawn; the two are joined through the corridor, and part of the
hall's lowest floor shows the Bomann's collection. Left out: railing on the cube, the hall's roof light.

Frame: h.site(75, 52.6241, 10.0794): `along` runs east-north-east from the square into the block, `out` south-south-east; the front faces `-along`.
"""


def draw(h):
    s = h.site(75, 52.6241, 10.0794)
    b = s.box
    wall = [(16.6, -31), (20.5, -32.2), (24.5, -33.4), (29, -34.4)]
    low = [(29, -30), (29, -34.4), (30.8, -34.9), (33.5, -35.3), (39.2, -35.8), (42.8, -36), (49, -36.1), (52.6, -35.8), (52.9, -30)]
    P = [
        h.part(b(9.6, 19, -29.7, -20.2), 0, 3.7),                                       # cube: clear glass, then frosted
        h.part(b(9.6, 19, -29.7, -20.2), 3.7, 10.6),
        h.part(b(19, 55.3, -30, -20.4), 0, 15.6, 4.2, 'gabled'),                        # hall
        h.part(b(23.4, 57.8, -20.4, -17.1), 0, 12.8, .6, 'gabled'),                     # glazed corridor
        h.part(s.ring(low), 0, 7.9),                                                    # low block with the curved wall
        h.part(s.ring(wall + [(a, o + .4) for a, o in reversed(wall)]), 0, 5.1),
        h.part(s.ring([(48.3, -17.1), (60.4, -17.4), (60.7, -6.3), (48.8, -6.6)]), 0, 14.9, 3.5, 'hipped'),   # head building
    ]
    o = [(9.6, -29.7), (19, -29.7), (19, -30)] + low + [(55.3, -30), (55.3, -20.4), (57.8, -20.4), (57.8, -17.4), (60.4, -17.4), (60.7, -6.3),
                                                        (48.8, -6.6), (48.3, -17.1), (23.4, -17.1), (23.4, -20.2), (9.6, -20.2)]
    return {
        'o': [s.ring(o)],
        'p': P,
        'v': 98,
        'g': ['....#......',
              '...###.....',
              '#########..',
              '#.#.#.#.#..',
              '#########..',
              '#.#.#.#.#..',
              '#########..',
              '#.......#..',
              '#.......#..'],
    }
