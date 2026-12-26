"""National Maritime Museum, Greenwich, London (Queen's House, Inigo Jones, 1616 to 1635; the wings and colonnades, Daniel
Alexander, 1807 to 1811, added to in the 19th century; Neptune Court's glass roof, 1999; Sammy Ofer Wing, 2011).

The museum's four joined pieces from west to east: the main building with the glass roof over its court and the Sammy
Ofer Wing on the park side, a colonnade, the Queen's House, a colonnade, the east wing. Measured: the plan is
OpenStreetMap's; the heights are read from the Environment Agency's 1 m lidar surface model, taken from the ground beside
each piece. Shapes are from photographs on Wikimedia Commons (the front, the view down from the observatory, the south
side of the Queen's House) and a satellite view. Estimated: the pediment and ship figures over the door (3 to 4 m), the
number of columns (fewer than in life), the terrace details of the Sammy Ofer Wing. `along` runs with the colonnades, to
the east-north-east; `out` runs to the park, south-south-east.
"""


def draw(h):
    s = h.site(61, 51.4811, -0.005556)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))
    # The main building: west and east ranges with taller, wider ends, and the range across the park side.
    box(-24, -10.6, -9, 62, 0, 14.0, 3.2, 'gabled')
    box(-24, -10.4, -19.2, -9, 0, 14.6, 1.8, 'hipped')
    box(28.4, 42, -8.8, 70.6, 0, 14.0, 3.2, 'gabled')
    box(28.4, 45.3, -18.4, -8.8, 0, 14.6, 1.8, 'hipped')
    box(41.7, 44.8, 31.8, 41.6, 0, 11.5)
    box(27.3, 44.3, 70.6, 80.3, 0, 13.0, 1.8, 'hipped')
    box(-10.6, 28.4, 48, 62, 0, 14.0, 3.0, 'gabled')
    # Neptune Court: the glass roof, a very low pyramid over the whole court.
    box(-10.6, 28.4, -2.8, 48, 0, 17.2, 4.0, 'pyramidal')
    # The entrance block in front of the glass: the door bay, the arms over it and a ship on each side.
    box(-5, 22.6, -11.4, -2.8, 0, 11.8)
    box(3.3, 14.6, -12.8, -9.0, 0, 12.4)
    box(6.7, 11.3, -12.4, -9.6, 12.4, 16.2, 1.2, 'round')
    box(3.5, 5.7, -12.4, -10.2, 12.4, 14.8)
    box(12.3, 14.5, -12.4, -10.2, 12.4, 14.8)
    # The Sammy Ofer Wing: the older south-west range, and the low terraced building in front of it.
    box(-87.5, -29.7, 41, 53.8, 0, 14.4, 3.4, 'hipped')
    box(-83.6, -24.7, 53.8, 78.2, 0, 2.6)
    box(-83.5, -59.1, 55.1, 70.2, 2.6, 6.6)
    box(-48, -44, 62, 73, 2.6, 6.4)
    box(-38, -34, 62, 73, 2.6, 6.4)
    # The Queen's House: a white cube with a balustrade, chimneys, and the curved stair on the north side.
    box(96.7, 132.1, 38.5, 74.2, 0, 13.6)
    box(98.5, 130.3, 40.3, 72.4, 13.6, 14.4)
    for a, o in ((104, 45), (125, 45), (104, 67), (125, 67)):
        box(a - 1.6, a + 1.6, o - 0.8, o + 0.8, 14.4, 16.4)
    box(97.2, 132.2, 30.3, 38.5, 0, 1.8)
    # The two colonnades: a pitched roof on columns.
    for a0, a1, n in ((44.5, 96.4, 8), (132.3, 185.2, 8)):
        box(a0, a1, 50.8, 61.0, 5.0, 7.0, 1.5, 'gabled')
        for i in range(n):
            a = a0 + (a1 - a0) * (i + 0.5) / n
            for o in (51.8, 60.0):
                box(a - 0.5, a + 0.5, o - 0.5, o + 0.5, 0, 5.0)
    # The east wing: one long range with wider blocks at the ends and in the middle.
    box(185.2, 196.6, -7.5, 72.0, 0, 13.4, 3.2, 'gabled')
    box(183.1, 200.1, -17.0, -7.5, 0, 14.2, 1.8, 'hipped')
    box(182.5, 199.5, 33.2, 42.8, 0, 13.2, 1.8, 'hipped')
    box(196.4, 204.0, 52.8, 62.2, 0, 11.5)
    box(182.0, 199.1, 72.0, 81.7, 0, 13.0, 1.8, 'hipped')
    ring = [(-24, -19.2), (-10.4, -19.2), (-10.6, -2.8), (-5, -2.8), (-5, -11.4), (3.2, -12.8), (14.7, -12.8), (22.6, -11.3),
            (22.6, -2.8), (28.4, -2.8), (28.4, -18.4), (45.3, -18.4), (45.3, -8.8), (42, -8.8), (41.8, 31.8), (44.8, 31.8),
            (44.8, 41.7), (41.7, 41.7), (41.6, 50.5), (96.6, 50.8), (97.2, 30.2), (132.3, 30.5), (132.3, 51.3), (185.2, 51.6),
            (185.3, 42.8), (182.4, 42.8), (182.5, 33.1), (185.4, 33.2), (185.6, -7.5), (183.1, -7.5), (183.1, -17), (200.1, -17),
            (200.0, -7.4), (197, -7.4), (196.6, 33.4), (199.5, 33.4), (199.4, 42.9), (196.3, 42.9), (196.2, 52.8), (204, 52.8),
            (204, 62.2), (196.1, 62.2), (196.0, 72), (199.1, 72), (199.0, 81.8), (181.9, 81.8), (182, 72), (185.1, 72),
            (185.1, 62.4), (131.8, 61.7), (131.5, 74.4), (96.5, 74.0), (96.5, 61.1), (41.5, 60.9), (41.5, 70.6), (44.3, 70.8),
            (44.2, 80.4), (27.2, 80.2), (27.4, 70.5), (29.4, 70.5), (29.6, 62), (-24.5, 62), (-24.9, 78.8), (-83.6, 78),
            (-83.6, 53.8), (-87.5, 53.7), (-87.5, 40.9), (-29.6, 41.2), (-29.6, 45), (-24, 45)]
    # Its mark: the Queen's House between its colonnades and the ends of the two wings, as from the park.
    mark = ['...#...#...',
            '...#####...',
            '##.#.#.#.##',
            '##.#####.##',
            '###########',
            '##.#.#.#.##',
            '##.#####.##']
    # Seen from the park, below the observatory: the camera looks north-north-west.
    return {'o': [s.ring(ring)], 'p': p, 'v': 331, 'g': mark}
