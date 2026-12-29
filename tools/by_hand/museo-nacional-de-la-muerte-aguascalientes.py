"""Museo Nacional de la Muerte, Jardin del Estudiante, Aguascalientes: the university's buildings beside San Diego.

The museum's page on Google Arts and Culture says that it fills three adjoining university buildings. The long front
that carries the museum's name is the western one, against the yellow Templo de San Diego; the block on the corner of
Morelos and the ranges round the two courts behind are drawn with it as the other two. That grouping is read from the
map, the aerial and photographs of the courts, not from a plan. The churches and the separate white-roofed building to
the north-west are left out.
Sources: OpenStreetMap's outlines, Esri's aerial for the roofs, photographs on Flickr and Wikimedia Commons of the front,
the cloister and the second court.
Measured: the plan. Estimated: all heights; the front, two tall floors, about 10 m, from its doors and balconies.
`along` runs east-north-east with the front (bearing 64.5), `out` runs south to the garden, from 21.88397 N, 102.29551 W.
"""


def draw(h):
    s = h.site(64.5, 21.88397, -102.29551)
    part = h.part
    p = []
    # The front building round its cloister.
    p.append(part(s.ring([(-42.0, -7.0), (-12.3, -7.0), (-12.3, 3.7), (-41.4, 3.9)]), 0, 10.0))
    p.append(part(s.ring([(-44.0, -22.6), (-32.0, -22.6), (-32.0, -7.0), (-42.3, -7.0)]), 0, 9.4))
    p.append(part(s.box(-39.6, -17.5, -30.0, -20.0), 0, 9.4))
    p.append(part(s.box(-39.2, -32.0, -34.8, -30.0), 0, 9.4))
    p.append(part(s.ring([(-41.5, 3.4), (-12.2, 3.2), (-12.2, 4.1), (-41.5, 4.3)]), 9.7, 10.4))     # the cornice
    # The cloister's arcades: piers under the upper walk, on the two open sides.
    for i in range(4):
        p.append(part(s.box(-31.0 + i * 3.4, -30.2 + i * 3.4, -9.0, -8.2), 0, 8.4))
    p.append(part(s.box(-32.0, -19.0, -9.0, -7.0), 4.4, 5.2))
    p.append(part(s.box(-32.0, -19.0, -9.0, -7.0), 8.4, 9.4))
    p.append(part(s.box(-19.0, -12.0, -20.0, -7.0), 0, 11.0, 1.4, 'round'))                         # the white vaulted hall
    # The door with its columns, and the balconies.
    p.append(part(s.box(-28.7, -28.1, 4.0, 5.0), 0, 4.6))
    p.append(part(s.box(-25.9, -25.3, 4.0, 5.0), 0, 4.6))
    p.append(part(s.box(-29.0, -25.0, 3.9, 5.2), 4.6, 5.7))
    for a in (-39.0, -35.2, -31.6, -22.4, -18.6, -14.8):
        p.append(part(s.box(a - 1.1, a + 1.1, 3.8, 4.7), 4.8, 5.7))
    # The corner block, with its metal hipped roof.
    p.append(part(s.box(-9.2, 11.4, -9.4, 4.0), 0, 10.0))
    p.append(part(s.box(-9.6, 11.8, -9.8, 4.4), 10.0, 12.4, 2.2, 'hipped'))
    p.append(part(s.box(-12.3, -9.2, -9.4, 3.7), 0, 9.0))
    # The ranges round the second and third courts.
    p.append(part(s.box(2.7, 12.0, -45.2, -9.4), 0, 9.0))
    p.append(part(s.box(-9.8, 2.7, -12.1, -9.4), 0, 9.0))
    p.append(part(s.box(-17.5, -9.8, -36.0, -9.4), 0, 9.0))
    p.append(part(s.box(-9.8, 2.7, -38.8, -28.8), 0, 9.0))
    p.append(part(s.box(2.9, 13.1, -59.2, -45.2), 0, 9.4))
    p.append(part(s.box(-10.5, 2.9, -62.6, -57.5), 0, 8.0))
    p.append(part(s.box(-10.5, -9.0, -57.5, -38.8), 0, 8.0))
    outline = [(13.1, -59.2), (3.1, -59.4), (3.1, -62.6), (-10.5, -62.6), (-10.5, -36.0), (-39.2, -34.8), (-39.6, -23.0),
               (-44.0, -22.6), (-41.4, 5.2), (-12.2, 4.6), (11.8, 4.4)]
    mark = ['###########',
            '...........',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###.###.###',
            '...........',
            '....###....',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '###########']
    return {'o': [s.ring(outline), s.box(-32.0, -19.0, -20.0, -7.0), s.box(-9.8, 2.7, -28.8, -12.1), s.box(-9.0, 2.9, -57.5, -38.8)],
            'p': p, 'v': 334.5, 'g': mark}
