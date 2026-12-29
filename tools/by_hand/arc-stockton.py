"""ARC, Dovecot Street, Stockton-on-Tees: an arts centre of the 1990s by RHWL (named on the centre's own site), with a curved
glass front under a wide flat roof, a red curved screen behind it, and plain studio blocks at the back and side. The whole
building is the arts centre's.

Measured: every height, from the Environment Agency's open 1 m lidar (first return), counted from the pavement at the
front (14.9 m above sea), and the plan of the roofs, from the same survey moved 2 m west and 1 m north, which lays the
buildings around it on their OpenStreetMap outlines. OpenStreetMap's outline (way 99274814) agrees with the roof edge on the street
sides; its western edge takes in a low yard 3 to 4 m wide, left out here.
Seen in photographs: the glass front from the south, south-east and east, and the entrance side with the tall block.
Estimated: how far the roof stands out over the glass (about 2 m), its thickness, and the inner side of the red
screen, which hides roof plant and is drawn as a solid. The sunshades, the sloping rendered wall set against the
glass, the sculptures on the walls and the loose plant are left out.
`along` runs at 88 degrees (east along Dovecot Street), `out` at 178 degrees (south, towards the street).
"""


def draw(h):
    s = h.site(88, 54.564426, -1.31562)
    P = h.part
    B = lambda a0, a1, o0, o1, b, t: P(s.box(a0, a1, o0, o1), b, t)
    glass = [(-10.7, 17.4), (3.2, 17.6), (7, 16.9), (10.3, 15.6), (13.2, 13.8), (15.6, 11.8), (17.4, 9.6), (18.6, 7.4), (19.8, 3.4),
             (20.9, -1), (21.9, -5.5), (22.6, -9.5)]
    roof = [(-10.7, 19.5), (0, 19.8), (4.4, 19.4), (8.4, 18.5), (12, 17), (15, 15.1), (17.4, 12.9), (19.3, 10.2), (20.6, 7.4), (21.6, 4),
            (22.7, -1), (23.4, -5.5), (23.8, -9.5)]
    back = [(2.7, -9.5), (2.7, 8), (-1.5, 13.3), (-10.7, 13.3)]
    p = [
        # the glass front, and the flat roof that stands out over it
        P(s.ring(glass + back), 0, 12.2),
        P(s.ring(roof + back), 12.2, 13.0),
        # the red screen behind it
        P(s.ring([(2.7, 11.6), (5.5, 10.6), (8.5, 9), (11.5, 7.6), (14.2, 5.8), (16.4, 3.4), (18.2, 0.8), (19.4, -1.8), (20.3, -5), (20.7, -9.5),
                  (2.7, -9.5)]), 13.0, 15.4),
        # the corner block on the entrance side, the studio behind it, and the tall spine
        B(-17.5, -10.7, 8.6, 17.2, 0, 15.3),
        B(-10.7, -1.5, 8.6, 13.3, 0, 14.8),
        B(-17.5, -1.5, -0.3, 8.6, 0, 16.1),
        B(-2.7, 2.7, -9.5, 12, 0, 15.4),
        B(-2.7, 7.3, -16.2, -9.5, 0, 15.4),
        # the back blocks on the north side and the plain wall on the east side
        B(-17.5, -2.7, -16.4, -0.3, 0, 11.4),
        B(7.3, 15.4, -16.4, -9.5, 0, 11.4),
        P(s.ring([(15.4, -16.6), (24.6, -16.8), (23.4, -9.5), (15.4, -9.5)]), 0, 12.5),
    ]
    outer = [(-17.5, -16.4), (15.4, -16.6), (24.6, -16.8), (23.8, -9.5)] + roof[::-1][1:] + [(-10.7, 17.2), (-17.5, 17.2)]
    return {'o': [s.ring(outer)], 'p': p, 'v': 318,
            'g': ['....######.',
                  '.##########',
                  '###########',
                  '.#.#.#.#.##',
                  '.#.#.#.#.##',
                  '.#########.',
                  '.#.#.#.#.##',
                  '.#.#.#.#.##',
                  '.##########']}
