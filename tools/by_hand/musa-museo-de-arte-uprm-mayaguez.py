"""MUSA, Museo de Arte, University of Puerto Rico at Mayagüez: the former tropical agriculture institute, a hospital in 1937
(Visión Doble); restored under the architect Jaime Cobas, opened 11 February 2016. The academic senate shares the building.

Measured: the plan, from OpenStreetMap; the roofs, the solar panels and the tiled wing from Esri World Imagery (the wing
reaches about 3 m further east there than OpenStreetMap has it). From two photographs of the entrance corner (Visión
Doble): the curved mission gable over an arcade and a row of six windows, the long wall with its cornice to the right, the
wing with a tiled hipped roof and a small gabled porch to the left, the slanted white box on the roof.
Estimated: the heights, from the doors. The south half is seen only from above: its roofs' places are measured, their
heights are a guess.
`along` runs south (bearing 157) from the pin, `out` runs to its right, west.
"""


def draw(h):
    s = h.site(157)
    part, box, ring = h.part, s.box, s.ring
    p = [part(ring([(-25.2, -4.2), (-10.9, -4.2), (-10.9, 12), (-25.2, 12)]), 0, 8.4),            # north half
         part(box(-25.4, -10.9, -7.1, -6.4), 3.6, 9.2),                                         # gabled front, upper wall
         part(box(-25.2, -10.9, -6.4, -4.2), 3.6, 8.4),
         part(box(-10.9, 12.7, -4.5, 12), 0, 8.4)]
    # Arcade under the front: five piers, and the arches' haunches.
    st = 13.3 / 4
    for i in range(5):
        a = -25.2 + i * st
        p.append(part(box(a, a + 1, -6.9, -6.1), 0, 3.6))
        if i < 4:
            p.append(part(box(a + 1, a + 1.6, -6.9, -6.3), 2.6, 3.6))
            p.append(part(box(a + st - .6, a + st, -6.9, -6.3), 2.6, 3.6))
    # The mission gable, stepped to its curve.
    for d, z0, z1 in ((4.6, 9.2, 9.6), (3.4, 9.6, 10.1), (2.4, 10.1, 10.7), (1.7, 10.7, 11.2), (1, 11.2, 11.5)):
        p.append(part(box(-18.1 - d, -18.1 + d, -7.1, -6.4), z0, z1))
    # Cornice on the long north wall and the west one.
    p.append(part(box(-25.5, -25, -6.4, 12.3), 7.9, 8.8))
    p.append(part(box(-25.2, 12.7, 11.8, 12.3), 7.9, 8.8))
    # Roof: solar panels, the low hipped roof, the white box.
    p.append(part(box(-22.4, -12.9, -3, 8.6), 8.4, 8.9))
    p.append(part(box(-11.8, 0, -4, 8.2), 8.4, 9.7, 1.3, 'hipped'))
    p.append(part(box(-24.4, -22.9, -2.5, 1), 8.4, 10.3))
    # The tiled wing on the east, its tower end and the porch.
    p.append(part(box(-10.9, -3.4, -10.4, -4.5), 0, 7.2))
    p.append(part(box(-10.9, -3.4, -14.4, -10.4), 0, 7.2))
    p.append(part(box(-11.6, -2.8, -15, -9.8), 7.2, 8.5, 1.3, 'hipped'))
    p.append(part(box(-10.9, -8.2, -9.8, -4.5), 7.2, 7.8, .6, 'gabled'))
    q = part(box(-12.9, -10.9, -13.8, -11), 2.7, 3.7, 1, 'gabled')
    q[6] = 1
    p.append(q)
    for o in (-13.6, -11.4):
        p.append(part(box(-12.8, -12.6, o, o + .2), 0, 2.7))
    # The south half: a lower tiled piece, then flat roofs at several levels.
    p.append(part(box(-.6, 5.2, -12.6, -6.2), 0, 5.4, 1.2, 'hipped'))
    p.append(part(box(-3.4, 12.7, -6.2, -4.5), 0, 6.4))
    p.append(part(box(12.7, 23.2, -5.5, 2.7), 0, 7.6))
    p.append(part(box(5.2, 23.2, -12, -5.5), 0, 6.8))
    p.append(part(box(2.4, 6.8, -2, 3), 8.4, 9.8))
    p.append(part(box(13.6, 21, -11.4, -6.4), 6.8, 7.8, 1, 'hipped'))
    o = ring([(-25.2, 12), (-25.2, -6.9), (-10.9, -6.9), (-10.9, -14.4), (-3.4, -14.4), (-3.4, -12.6), (5.2, -12.6), (5.2, -12),
              (23.2, -12), (23.2, 2.7), (12.7, 2.7), (12.7, 12)])
    mark = ['.....#.....',
            '....#.#....',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#..##.##..#',
            '#..#...#..#',
            '#..#...#..#']
    return {'o': [o], 'p': p, 'v': 200, 'g': mark}
