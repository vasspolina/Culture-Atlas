"""Oita Art Museum, Ueno Hill, Oita (Uchii Shozo's office, opened February 1999).

Two groups of low earth-coloured buildings on a wooded ridge, joined by a glazed bridge over the dip between them. The eastern
one has the oval entrance hall with its porch, a sawtooth-roofed gallery, a round room and the square service block with a
flared metal plant screen; the western one a metal-clad hall under a single slope, a drum, and brick boxes set at angles.
Designer, date, two storeys and 6,571 square metres of ground are the museum's annual report for 2024 (Oita City). OpenStreetMap maps no
building here: every outline is read off the GSI aerial picture, good to a metre or two. The shapes of the roofs come
from the city's aerial photograph from the east, its picture of the bridge, and a photograph of the entrance court. No height is
published: all are judged from those pictures, the western group's only from far off. Heights are over the entrance court and
terrace, taken as 0; the ground falls by a storey to the car park in the east, so the lower floor, with its small
grass-roofed pavilion, is left out.
`along` runs east, `out` runs south.
"""


def draw(h):
    s = h.site(90, 33.2235, 131.60228)
    p = []

    def add(ring, base, top, roof=0, shape=''):
        p.append(h.part(ring, base, top, roof, shape))

    def west(pts):
        return s.ring([(a - 91.2, o) for a, o in pts])

    # The oval entrance hall, its overhanging roof and round roof light, and the porch on columns.
    oval = [(-50, 17.5), (-48.6, 12.9), (-45, 9.9), (-41, 9), (-36.5, 10), (-31, 14.2), (-26.7, 18.2), (-26.3, 21.2), (-28, 24.6), (-31, 25.7),
            (-38, 25.8), (-43, 25.5), (-47, 23.2), (-49.4, 20.4)]
    add(s.ring([(-38 + (a + 38) * 0.93, 17.5 + (o - 17.5) * 0.92) for a, o in oval]), 0, 7.4)
    add(s.ring(oval), 7.4, 8)
    add(s.circle(-42.4, 17.8, 2.5, 20), 8, 9.6)
    add(s.ring([(-43.7, 24), (-32.6, 24), (-29.6, 35), (-37.5, 39)]), 3.6, 4.4)
    for a, o in ((-41, 28.5), (-37.2, 36.6), (-33.4, 28.2), (-31, 34.2)):
        add(s.circle(a, o, 0.65, 12), 0, 3.6)
    # The covered walk along the terrace, on posts.
    n, (a0, o0), (a1, o1) = 9, (-29.6, 34), (35, 9.6)
    add(s.ring([(a0, o0), (a1, o1), (a1 + 0.8, o1 + 2), (a0 + 0.8, o0 + 2)]), 3.2, 3.6)
    for i in range(1, n + 1):
        a, o = a0 + (a1 - a0) * i / (n + 0.3) + 0.4, o0 + (o1 - o0) * i / (n + 0.3) + 1
        add(s.box(a - 0.3, a + 0.3, o - 0.3, o + 0.3), 0, 3.2)
    # The wing behind the hall, and the round room.
    add(s.ring([(-36.9, 10), (-25.7, -0.9), (-19.7, -14.6), (-17, 5), (-15, 13), (-15.5, 17), (-26.7, 18.2), (-31, 14.2)]), 0, 6)
    add(s.circle(-9, 12.5, 6.7, 28), 0, 7)
    # The large gallery: twelve ridges of roof light, and a flat strip and a lower lean-to on the terrace side.
    add(s.ring([(-18.9, -11), (19.3, -15.3), (20.5, 0.8), (20.7, 3.4), (-16.4, 6.4), (-17, 4.2)]), 0, 6.6)
    for i in range(12):
        t0, t1 = i / 12, (i + 1) / 12
        n0, n1 = (-18.9 + 38.2 * t0, -11 - 4.3 * t0), (-18.9 + 38.2 * t1, -11 - 4.3 * t1)
        s1, s0 = (-17 + 37.5 * t1, 4.2 - 3.4 * t1), (-17 + 37.5 * t0, 4.2 - 3.4 * t0)
        add(s.ring([n0, n1, s1, s0]), 6.6, 8.4, 1.8, 'gabled')
    add(s.ring([(-3, 5.3), (20.7, 3.4), (34, 5), (34, 7), (-2.6, 10)]), 0, 4.4)
    # The north gallery, the block between, and the service block with its plant screen.
    add(s.ring([(-5, -30.7), (24, -34.5), (25.5, -19.9), (18.7, -19.3), (19.3, -15.3), (-3.3, -12.8)]), 0, 8)
    add(s.ring([(18.7, -19.3), (26.6, -19.7), (31.3, -0.9), (20.5, 0.8)]), 0, 7.4)
    add(s.ring([(25.7, -28.7), (42.4, -34.3), (56.6, -2.6), (33.9, 6)]), 0, 7.4)
    for k in range(3):
        g = 1 + 0.06 * k
        add(s.ring([(40.5 + a * g, -11.5 + o * g) for a, o in ((-7.6, -3.6), (3, -7.6), (7.4, 3.2), (-3.2, 7.2))]), round(7.4 + 1.3 * k, 1), round(8.7 + 1.3 * k, 1))
    # The bridge.
    add(s.ring([(-61.2, 17.4), (-49.6, 15.3), (-49.4, 19.6), (-60.6, 21.4)]), 0, 3.6, 0.7, 'gabled')
    # The western group: the metal-clad hall, high along the drum and sloping away from it.
    hall = h.part(west([(-23.1, -15.9), (6.9, 16.7), (-5.6, 26.6), (-33.4, -6.4)]), 0, 10, 3, 'skillion')
    hall[5] = 227
    p.append(hall)
    # The drum, cut off straight against the hall.
    drum = [(-14.1, -8.1), (-12, -11.6), (-8.6, -14.1), (-5.6, -15.2), (-2.6, -15.3), (0.6, -14.2), (3.4, -12), (6.2, -8.6), (7.7, -4.3), (7.4, -0.4),
            (6, 3), (2.8, 6), (-0.9, 7.3)]
    add(west([(-3.6 + (a + 3.6) * 0.93, -4 + (o + 4) * 0.93) for a, o in drum]), 0, 8)
    add(west(drum), 8, 8.6)
    # The brick boxes and the low roof that leads to the bridge.
    add(west([(-19, -40.7), (-6, -26.7), (-18.4, -16.3), (-30.9, -29.8)]), 0, 9.5)
    add(west([(-45, -24.4), (-33, -35.1), (-30.9, -29.8), (-26.5, -19.6), (-32.6, -9)]), 0, 6)
    add(west([(1.9, -20.4), (18, -15.3), (12.9, 0.4), (7.7, -4.3), (3.4, -12), (0.6, -14.2)]), 0, 7)
    add(west([(12.9, 0.4), (30, 20), (22, 20.5), (6.9, 16.7), (6, 3), (7.6, -1.5)]), 0, 4.6)
    o = [s.ring([(-50, 17.5), (-48.6, 12.9), (-45, 9.9), (-36.9, 9.4), (-25.7, -0.9), (-19.7, -14.6), (-17.9, -11), (-3.6, -13), (-5, -30.7),
                 (24, -34.5), (25.2, -28.5), (42.4, -34.3), (56.6, -2.6), (35, 6.5), (36, 11.6), (-28.8, 36), (-37.5, 39), (-43.7, 25.5), (-49.4, 20.4)]),
         west([(-45, -24.4), (-33, -35.1), (-30.9, -29.8), (-19, -40.7), (-6, -26.7), (-15, -18), (-8.6, -14.1), (-2.6, -15.3), (0.6, -14.2),
               (1.9, -20.4), (18, -15.3), (12.9, 0.4), (30, 17.4), (41.6, 15.3), (41.8, 19.6), (30, 21.4), (6.9, 16.7), (-5.6, 26.6), (-32.6, -9)])]
    mark = ['....##.....',
            '.########..',
            '##########.',
            '.########..',
            '.##########',
            '.#..#######',
            '.#..#.#..#.',
            '.#..#.#..#.']
    # From the entrance court to the south-west.
    return {'o': o, 'p': p, 'v': 30, 'g': mark}
