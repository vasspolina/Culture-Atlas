"""Art Pavilion in Zagreb (Umjetnicki paviljon), King Tomislav Square: the iron frame of a pavilion that Floris Korb and
Kalman Giergl designed for the Budapest exhibition of 1896, given its Zagreb walls by Fellner & Helmer in 1897-98.

The plan is OpenStreetMap's outline (53 m long, 30 m deep over the two porticoes). No heights are published: they are
scaled against that outline from a photograph square to the south front, where the basement storey stands clear of the
ground: wing cornice 14.4 m and ridge 16.5 m, middle block 19.8 m, corner piers 25 m, drum 24 m, glass dome 29.5 m, lantern
tip 34.5 m. The north side was seen only from its north-west corner: its porch and side rooms take their places from the
outline and their heights from that view. The ground is drawn level at the square; on the north it is higher.
`along` runs east down the length (bearing 88.6), `out` runs south, towards the square and the railway station.
"""


def draw(h):
    s = h.site(88.6, 45.80722, 15.97861)
    b, part, ring = s.box, h.part, s.ring
    ca, co = 1.75, 14.8

    def octagon(r, chamfer):
        c = r - chamfer
        return ring([(ca - r, co - c), (ca - c, co - r), (ca + c, co - r), (ca + r, co - c),
                     (ca + r, co + c), (ca + c, co + r), (ca - c, co + r), (ca - r, co + c)])

    p = [
        # The two wings, a glazed ridge roof between their end gables.
        part(b(-25.7, -8.1, 8.6, 21.0), 0, 14.4),
        part(b(11.5, 27.6, 8.6, 21.0), 0, 14.4),
        part(b(-25.7, -8.1, 8.6, 21.0), 14.4, 17.0, 2.6, 'gabled'),
        part(b(11.5, 27.6, 8.6, 21.0), 14.4, 17.0, 2.6, 'gabled'),
        # The middle block, its cornice and attic.
        part(b(-8.1, 11.6, 6.8, 22.7), 0, 18.4),
        part(b(-8.4, 11.9, 6.5, 23.0), 18.4, 18.9),
        part(b(-7.8, 11.3, 7.1, 22.4), 18.9, 19.8),
        # South front: the bay with its shoulders, the balcony over the basement arches, and the pediment.
        part(b(-5.6, 9.1, 22.7, 28.6), 0, 15.2),
        part(b(-4.1, 7.6, 22.7, 30.2), 0, 15.2),
        part(b(-4.1, 7.6, 30.2, 31.2), 4.9, 6.0),
        part(b(-4.4, 7.9, 14.0, 30.4), 15.2, 18.7, 3.5, 'gabled'),
        # North front: the low rooms on each side, and the entrance bay with its pediment.
        part(b(-6.8, 10.5, 1.3, 6.8), 0, 9.6),
        part(b(-3.4, 7.0, 0.2, 6.8), 0, 15.2),
        part(b(-3.7, 7.3, 0.0, 13.0), 15.2, 18.7, 3.5, 'gabled'),
        # The eight-sided drum.
        part(octagon(7.4, 3.6), 19.8, 21.2),
        part(octagon(6.9, 3.1), 21.2, 24.0),
    ]
    # The glass dome, flat-sided and flat on top.
    for r, z0, z1 in ((6.5, 24.0, 25.2), (6.2, 25.2, 26.3), (5.7, 26.3, 27.3), (5.1, 27.3, 28.2), (4.4, 28.2, 28.9), (3.7, 28.9, 29.3), (2.4, 29.3, 29.7)):
        p.append(part(octagon(r, r * 0.45), z0, z1))
    # The lantern.
    p += [part(s.circle(ca, co, 1.3, 16), 29.7, 30.7), part(s.circle(ca, co, 0.9, 16), 30.7, 32.2),
          part(s.circle(ca, co, 1.15, 16), 32.2, 33.6, 1.4, 'dome'), part(s.circle(ca, co, 0.3, 8), 33.4, 34.7)]
    # The four piers at the corners of the middle block.
    for a in (-6.5, 10.0):
        for o in (8.4, 21.1):
            p.append(part(b(a - 1.2, a + 1.2, o - 1.2, o + 1.2), 19.8, 23.0))
            p.append(part(b(a - 0.7, a + 0.7, o - 0.7, o + 0.7), 23.0, 24.9))
    outline = ring([(7.6, 30.2), (7.6, 28.6), (9.1, 28.6), (9.1, 22.7), (11.5, 22.7), (11.5, 21.0), (27.6, 21.0), (27.6, 8.6),
                    (11.5, 8.6), (11.5, 6.8), (10.5, 6.8), (10.5, 1.3), (7.0, 1.3), (7.0, 0.2), (-3.4, 0.2), (-3.4, 1.3),
                    (-6.8, 1.3), (-6.8, 6.8), (-8.1, 6.8), (-8.1, 8.6), (-25.7, 8.6), (-25.7, 21.0), (-8.1, 21.0),
                    (-8.1, 22.7), (-5.6, 22.7), (-5.6, 28.6), (-4.1, 28.6), (-4.1, 30.2)])
    # The south front: lantern, glass dome, pediment and the two long wings.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#.###.#..',
            '..#######..',
            '..###.###..',
            '####...####',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 359, 'g': mark}
