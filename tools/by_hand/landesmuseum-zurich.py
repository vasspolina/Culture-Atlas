"""Landesmuseum Zuerich (Swiss National Museum), Museumstrasse 2, Zurich: Gustav Gull's castle of 1898 and the folded
concrete extension by Christ & Gantenbein, opened in 2016, which closes the court towards the Platzspitz park.

Measured: the outline, OpenStreetMap relation 4281153; it agrees with swisstopo's aerial photograph (SWISSIMAGE). The
heights are read from swisstopo's laser surface model (swissSURFACE3D Raster, 2024, half-metre cells) over a court floor
at 407 m: gate tower eaves 40 m and roof top 54 m, hall wing ridge 30 m with its cross gable 32 m, the other wings 19 m
at the ridge and 13 m at the eaves, corner block by the extension 26 m, round towers 29 to 42 m, the entrance block
25 m, and the extension's roof planes, which rise and fall between 12 and 23 m.
From photographs (Wikimedia Commons: an aerial view from the north-west, the entrance court, the inner court, the
extension from the park): the roof shapes, the stepped gables, the corner turrets and the raised underside of the
extension, which bridges the way into the court. Estimated: that underside (up to 6 m, falling to the ground at the
east) and the turrets' thickness.
`along` runs along Museumstrasse, about east-south-east (bearing 112); `out` runs square to it, towards the street and
the station, so the park side and the extension lie at negative `out`.
"""


def draw(h):
    s = h.site(112, 47.379166, 8.539722)
    p = []

    def add(ring, base, top, roof=0, shape=''):
        p.append(h.part(ring, base, top, roof, shape))

    def fold(e0, e1, h0, h1, n, bases=None):
        """A sloping roof plane between two edges, as n level strips; bases lifts their undersides."""
        def mix(q0, q1, t):
            return (q0[0] + (q1[0] - q0[0]) * t, q0[1] + (q1[1] - q0[1]) * t)
        for i in range(n):
            t0, t1 = i / n, (i + 1) / n
            ring = s.ring([mix(e0[0], e1[0], t0), mix(e0[0], e1[0], t1), mix(e0[1], e1[1], t1), mix(e0[1], e1[1], t0)])
            add(ring, bases[i] if bases else 0, round(h0 + (h1 - h0) * (i + 0.5) / n, 1))

    # The hall wing on Museumstrasse, its cross gable in the middle and four round turrets at its corners.
    add(s.box(-13.0, 39.5, 8.0, 23.4), 0, 30, 10, 'hipped')
    add(s.box(2.3, 23.8, 4.8, 26.3), 0, 32, 11, 'gabled')
    for a, o in ((-11.4, 7.0), (-11.4, 24.3), (37.5, 7.0), (37.5, 24.3)):
        add(s.circle(a, o, 2.0, 12), 0, 29, 6, 'cone')
    # The lower ranges either side of it.
    add(s.box(-26.0, -13.0, 8.8, 23.0), 0, 19, 6, 'gabled')
    add(s.box(39.5, 52.0, 8.6, 22.8), 0, 19, 6, 'gabled')
    # The west wing, its cross wing with the bay to the court, and the round tower.
    add(s.box(-39.5, -25.8, -38.5, 27.5), 0, 19.3, 6.3, 'gabled')
    add(s.box(-49.1, -25.0, -13.3, -3.2), 0, 18.5, 5, 'gabled')
    add(s.ring([(-26, -13.4), (-22.3, -13.4), (-19.5, -10.5), (-19.5, -6.3), (-22.4, -3.4), (-26, -3.2)]), 0, 22, 6, 'pyramidal')
    add(s.circle(-40.6, 9.8, 4.4, 20), 0, 42, 13, 'cone')
    # The north-west range and the tall corner block with its four turrets.
    add(s.box(-32.0, -13.0, -38.4, -25.5), 0, 19.3, 6.3, 'gabled')
    add(s.box(-13.0, -1.9, -39.2, -24.6), 0, 26, 5, 'hipped')
    for a, o in ((-12.6, -38.8), (-2.3, -38.8), (-12.6, -25.0), (-2.3, -25.0)):
        add(s.circle(a, o, 0.9, 8), 16, 28.5, 5.5, 'cone')
    # The gate tower, with the stair turret at its foot.
    add(s.box(54.0, 65.6, -15.3, -3.0), 0, 54, 14, 'hipped')
    for a, o in ((54.5, -3.5), (65.1, -3.5), (54.5, -14.8), (65.1, -14.8)):
        add(s.circle(a, o, 0.9, 8), 36, 44.5, 5, 'cone')
    add(s.circle(50.6, -3.6, 1.9, 12), 0, 28, 7, 'cone')
    # The east wing, south and north of the tower.
    add(s.box(51.6, 64.8, -3.0, 27.3), 0, 18.3, 5.8, 'gabled')
    add(s.box(51.4, 64.2, -38.0, -15.3), 0, 18.3, 5.8, 'gabled')
    # The north range with its stepped gable towards the court.
    add(s.box(27.6, 64.5, -38.0, -25.0), 0, 19.5, 6, 'gabled')
    add(s.box(30.5, 38.0, -39.2, -24.6), 0, 21, 6, 'gabled')
    for lo, hi, half in ((13, 16, 5.0), (16, 18.5, 3.5), (18.5, 21.5, 2.0)):
        add(s.box(34.2 - half, 34.2 + half, -25.2, -24.4), 0 if lo == 13 else lo, hi)
    # The entrance: the round stair tower with its tall cone, the arcaded front, the big corner block and the end wing.
    add(s.circle(67.0, -36.8, 4.8, 24), 0, 37.5, 15.5, 'cone')
    add(s.ring([(64.2, -21.1), (69.1, -21.2), (74.3, -22.9), (80.0, -27.1), (77.5, -31.5), (64.2, -31.0)]), 0, 7.5)
    add(s.ring([(64.2, -26.0), (71.0, -26.5), (77.0, -31.5), (71.5, -40.5), (64.2, -38.0)]), 0, 18, 4, 'hipped')
    add(s.ring([(71.0, -41.0), (82.3, -51.0), (94.2, -37.1), (84.0, -22.3), (79.5, -27.0)]), 0, 25.5, 9, 'hipped')
    add(s.ring([(84.0, -22.3), (94.2, -37.1), (114.0, -13.9), (100.4, -2.5)]), 0, 19.3, 6.3, 'hipped')
    # The extension: one folded concrete band, its roof planes rising and falling between the old wings.
    ridge1, valley = [(23.7, -62.2), (22.1, -42.0)], [(49.0, -88.6), (55.8, -67.8)]
    ridge2 = [(53.5, -92.5), (75.0, -50.3)]
    fold([(-13.0, -39.2), (-1.9, -39.8)], [(-6.0, -62.2), (2.3, -46.6)], 12, 16.5, 4)
    fold([(-6.0, -62.2), (2.3, -46.6)], ridge1, 16.5, 23, 5)
    fold(ridge1, valley, 23, 17.2, 6, [0, 6, 5, 4, 2.5, 1])
    fold(valley, ridge2, 17.2, 22.3, 4)
    fold(ridge2, [(66.0, -91.6), (75.8, -64.5)], 22, 19, 3)
    add(s.ring([(75.0, -50.3), (74.8, -66.8), (80.0, -66.6), (79.8, -49.0), (78.1, -47.5)]), 0, 17)
    add(s.ring([(80.0, -66.6), (84.3, -66.4), (81.9, -50.6), (79.8, -49.0)]), 0, 14.5)

    outer = s.ring([(-39.9, -38.4), (-13.2, -38.3), (-6, -62.2), (23.7, -62.2), (52.7, -92.6), (66, -91.6), (74.8, -66.8),
                    (84.3, -66.4), (81.9, -50.6), (114, -13.9), (100.4, -2.5), (80, -27.1), (74.3, -22.9), (69.1, -21.2),
                    (64.1, -21.1), (65.5, -15.1), (65.5, -3.1), (64.8, 27.3), (51.7, 27.5), (51.9, 22.9), (39.6, 22.7),
                    (38.1, 26), (36.5, 26.3), (35.5, 23.4), (23.6, 23.2), (23.6, 26.4), (2.4, 26.3), (2.5, 23.3),
                    (-9.3, 23.6), (-11.2, 26.2), (-13.1, 23), (-25.6, 23), (-25.8, 27.5), (-38.9, 27.6), (-38.8, 14),
                    (-43.1, 13.4), (-44.9, 10.7), (-43.9, 7.4), (-41, 5.9), (-41, -3.1), (-49.1, -3.2), (-49.1, -13.3),
                    (-39.5, -13.2)])
    court = s.ring([(2.3, -46.6), (-1.9, -39.8), (-2, -24.6), (-26, -25.5), (-25.8, -13.4), (-22.3, -13.4), (-19.5, -10.5),
                    (-19.5, -6.3), (-22.4, -3.4), (-25.8, 8.8), (-13.7, 8.8), (-11.4, 5.2), (-9.3, 8), (2.2, 8),
                    (2.3, 4.8), (23.9, 4.8), (23.9, 7.8), (35.2, 7.8), (37.5, 5), (39.8, 8.6), (47.5, 8.6), (47.6, -2.8),
                    (51.2, -5.6), (51.6, -26), (27.6, -24.6), (27.6, -39.2), (62.9, -38), (66.6, -41.7), (70.1, -40.5),
                    (78.1, -47.5), (55.8, -67.8), (22.1, -42)])
    # Its mark: the gate tower with its steep roof, the cone of the round stair tower and the arched entrance.
    mark = ['..#........',
            '.###.......',
            '.###.......',
            '.###...#...',
            '.#.#...#...',
            '.###..###..',
            '.###..###.#',
            '.##########',
            '.###.#.#.##',
            '.#.########',
            '.#.##.#.#.#']
    # Seen from the park to the north, as in the museum's aerial view: the extension in front, the castle behind.
    return {'o': [outer, court], 'p': p, 'v': 150, 'g': mark}
