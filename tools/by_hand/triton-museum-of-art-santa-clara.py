"""Triton Museum of Art, Santa Clara: a low, many-cornered building in the park opposite City Hall, finished in October 1987 (the museum's own
site, which gives 22,000 square feet and its pyramid skylights).

An eight-sided hall rises in the middle under a glass pyramid; a gallery goes west, two more go east, and a curved glazed passage looks on the
sculpture garden behind. Two higher wings stand either side of the porch.

Plan and heights: measured on the open USGS laser survey of Santa Clara County (2020), which matches OpenStreetMap's outline (way 484497570) and the
aerial within about 1 m. Metres above the pavement: roofs 6.3, wings of the front 7.7, eight-sided hall 8.7, its pyramid 11.4, the three
small pyramids 8.9, passage 5.5, east gallery 4.9, front wall of the west court 5.3.
Estimated from photographs (alamy.com): the undersides of the porch and of the lintel over the west court, the columns, the recessed doors.
The passage is drawn closed; its glass stands
behind thin columns. Left out: sculpture, garden and ramp walls, the walled service yard at the east end, roof machinery.

`along` runs east-south-east with Warburton Avenue, `out` runs to the avenue; 0, 0 is 37.356109, -121.95523.
"""


def draw(h):
    s = h.site(116, 37.356109, -121.95523)
    P = h.part

    def strip(a, b, base, top, w=0.4):
        """A length of parapet: from a to b, its thickness to the left of that line, inside the wall."""
        d = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5
        n = ((b[1] - a[1]) / d * w, -(b[0] - a[0]) / d * w)
        return P(s.ring([a, b, (b[0] + n[0], b[1] + n[1]), (a[0] + n[0], a[1] + n[1])]), base, top)

    octagon = [(-3.1, -15.1), (2.3, -15.1), (5, -12.2), (5, -7.2), (2.4, -4), (-3.1, -4), (-6.2, -6.9), (-6.2, -11.8)]
    west = [(-32.2, -11.2), (-28, -15.8), (-20, -16.1), (-16, -11.7), (-6.2, -11.8), (-3.1, -4), (-6.3, 0.2), (-10, -2.4),
            (-15.6, -2.4), (-17.9, -4.7), (-20, -2), (-28, -1.9), (-32, -5.3)]
    east = [(2.3, -15.1), (8.3, -22.1), (8, -36.9), (7.6, -41.9), (25.2, -42.2), (25.2, -34.3), (39.2, -34.3), (39.2, -21.7),
            (25.7, -21.5), (25.7, -18.1), (20, -17.9), (27, -10.3), (17, 0), (11, -5.3), (6, 0.2), (2.4, -4)]
    curve = [(-9.6, -16.4), (-8.3, -17.6), (-5.7, -19.7), (-2, -21), (0, -21.9), (1.7, -24.2), (2.7, -27.3), (2.3, -30.3), (0.9, -33.3), (0.8, -36.9)]
    p = [P(s.ring(west), 0, 6.3), P(s.ring(east), 0, 6.3),
         P(s.ring(octagon), 0, 8.6), P(s.box(-3.7, 2.7, -12.9, -6.5), 8.6, 11.5, 2.9, 'pyramidal'),
         P(s.box(11.8, 17.6, -39, -33.6), 6.3, 8.9, 2.6, 'pyramidal'), P(s.box(12, 17.8, -29, -23.4), 6.3, 8.9, 2.6, 'pyramidal'),
         P(s.ring([(12.6, -10), (16.6, -14), (20.6, -10), (16.6, -6)]), 6.3, 8.9, 2.6, 'pyramidal'),
         # The curved passage and the low room beside it, on the garden side.
         P(s.ring(curve + [(8, -36.9), (8.3, -22.1), (2.3, -15.1), (-3.1, -15.1), (-6.2, -11.8), (-10.4, -11.8)]), 0, 5.5),
         P(s.ring([(-20, -16.1), (-9.6, -16.4), (-10.4, -11.8), (-16, -11.7)]), 0, 4.5),
         # The lower gallery at the east end.
         P(s.ring([(20, -17.9), (25.7, -18.1), (25.7, -21.5), (39.3, -21.7), (39.3, -10.1), (27, -10.3)]), 0, 4.9),
         # The west court behind its front wall: two low rooms and the opening between them.
         P(s.ring([(-32, -5.3), (-28, -1.9), (-27, -1.9), (-27, 0.9), (-32, 0.9)]), 0, 4.9),
         P(s.ring([(-20, -2), (-17.9, -4.7), (-15.6, -2.4), (-15.6, 0.9), (-20, 0.9)]), 0, 4.9),
         P(s.box(-32, -27, 0.5, 0.9), 4.9, 5.3), P(s.box(-27, -20, 0.5, 0.9), 3.8, 5.3), P(s.box(-20, -15.6, 0.5, 0.9), 4.9, 5.3),
         # The front: parapets of the two wings, the porch roof between them, its two columns, the doors set back.
         strip((-10, -2.4), (-15.6, -2.4), 6.3, 7.7), strip((-6.3, 0.2), (-10, -2.4), 6.3, 7.7), strip((-3.1, -4), (-6.3, 0.2), 6.3, 7.7),
         strip((6, 0.2), (2.4, -4), 6.3, 7.7), strip((11, -5.3), (6, 0.2), 6.3, 7.7),
         strip((17, 0), (11, -5.3), 6.3, 6.8), strip((27, -10.3), (17, 0), 6.3, 6.8),
         P(s.ring([(-3.1, -4), (2.4, -4), (6, 0.2), (-6.3, 0.2)]), 4.0, 6.7),
         P(s.ring([(-3.1, -4), (2.4, -4), (3.7, -2.5), (-4.2, -2.5)]), 0, 4.0),
         P(s.box(-2.7, 2.0, 0.2, 0.8), 4.4, 5.2),
         P(s.circle(-2.4, 0.5, 0.3, 12), 0, 4.4), P(s.circle(1.7, 0.5, 0.3, 12), 0, 4.4)]
    o = [(-32, 0.9), (-32.2, -11.2), (-28, -15.8), (-20, -16.1)] + curve + [(8, -36.9), (7.6, -41.9), (25.2, -42.2), (25.2, -34.3), (39.2, -34.3),
         (39.3, -10.1), (27, -10.3), (17, 0), (11, -5.3), (6, 0.2), (-6.3, 0.2), (-10, -2.4), (-15.6, -2.4), (-15.6, 0.9)]
    return {'o': [s.ring(o)], 'p': p, 'v': 26,
            'g': ['.....#.....',
                  '....#.#....',
                  '...#####...',
                  '.#########.',
                  '##.......##',
                  '##.#####.##',
                  '##.#...#.##',
                  '##.#...#.##']}
