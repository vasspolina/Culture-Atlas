"""Yokoyama Taikan Memorial Hall, Ikenohata, Tokyo: the painter's own two-storey timber house beside Shinobazu Pond, rebuilt in
1954 after the air raid of 1945, with the low guest room, the Shokodo, standing out into the garden.

Every roof, with its eaves and ridge heights, is the city's 3D model's (Project PLATEAU, where the building is named); it matches the
aerial picture of Japan's mapping agency. Photographs from the garden show the two-storey block, the veranda and the guest room.
Estimated: how far the walls stand in under the eaves (about 0.9 m) and the depth of the eaves. The gate and fence on the
street, and the sheds in the grounds, are not drawn.
`along` runs east-north-east (77 degrees), `out` south-south-east into the garden.
"""

EAST, SOUTH, WEST, NORTH = 77, 167, 257, 347      # the way a slope falls


def draw(h):
    s = h.site(77, 35.712095, 139.768166)
    p = []

    def walls(a0, a1, o0, o1, top):
        p.append(h.part(s.box(a0, a1, o0, o1), 0, top))

    def slope(pts, low, high, fall):
        q = h.part(s.ring(pts), low - 0.2, high, round(high - low, 2), 'skillion')
        q[5] = fall
        p.append(q)

    def skirt(a0, a1, o0, o1, b0, b1, q0, q1, low, high):
        """The lean-to eaves that run round all four sides below a gable."""
        slope([(a0, o1), (a1, o1), (b1, q1), (b0, q1)], low, high, SOUTH)
        slope([(a0, o0), (a1, o0), (b1, q0), (b0, q0)], low, high, NORTH)
        slope([(a1, o0), (a1, o1), (b1, q1), (b1, q0)], low, high, EAST)
        slope([(a0, o0), (a0, o1), (b0, q1), (b0, q0)], low, high, WEST)

    def gable(a0, a1, o0, o1, low, high):
        p.append(h.part(s.box(a0, a1, o0, o1), low - 0.2, high, round(high - low, 2), 'gabled'))

    # The main two-storey block, over the garden
    walls(0.4, 8.5, -8.3, -2.4, 7.1)
    skirt(-0.5, 9.4, -9.1, -1.5, 0.8, 8.4, -8.2, -2.6, 7, 7.4)
    gable(0.8, 8.4, -8.2, -2.6, 7.4, 8.8)
    # The second two-storey block, behind it
    walls(-4.4, 0.9, -13.4, -8.5, 7.2)
    gable(-5.15, 1.6, -14.05, -9.05, 7.1, 8.7)
    walls(3.2, 7.3, -10.2, -8.3, 6.1)
    slope([(3, -10.45), (7.55, -10.45), (7.55, -9.2), (3, -9.2)], 6.1, 7, NORTH)
    # The one-storey west wing
    walls(-9.8, 0.4, -10.9, -2.8, 4.1)
    slope([(-6.8, -2.1), (-0.5, -2), (-0.5, -6.85), (-6.8, -6.85)], 4.1, 5.9, SOUTH)
    slope([(-10.45, -11.55), (-5.15, -11.55), (-0.4, -11.55), (-0.4, -6.85), (-6.8, -6.85), (-10.45, -6.85)], 4.3, 5.9, NORTH)
    slope([(-10.5, -7.8), (-6.8, -7.8), (-6.8, -2.1), (-10.5, -2.1)], 3.5, 5.6, WEST)
    p.append(h.part(s.ring([(-11.65, -12.6), (-5.1, -12.45), (-5.1, -11.5), (-10.4, -11.5), (-10.5, -7.7), (-11.65, -7.8)]), 3.9, 4.2))
    # The rear and east wings round a small open court
    p.append(h.part(s.box(1.6, 5.2, -13.1, -9.2), 0, 3.5))
    walls(5.8, 14.8, -13.2, -9, 3.7)
    gable(5.15, 15.55, -13.95, -8.35, 3.7, 5.4)
    walls(8.5, 11.2, -8.6, -2.6, 3.2)
    walls(11.2, 14, -8.6, -7.1, 3.2)
    p += [h.part(s.box(9.3, 11.25, -8.4, -1.6), 3.1, 3.3), h.part(s.box(11.25, 13.8, -8.4, -7.1), 3.1, 3.3),
          h.part(s.box(11.25, 13.8, -4.1, -2.65), 0, 3.3)]
    walls(14.3, 18.7, -9, -3, 3.5)
    slope([(13.8, -7.4), (16.7, -7.4), (16.7, -2.55), (13.8, -2.55)], 3.6, 5.1, WEST)
    slope([(19.45, -7.4), (16.7, -7.4), (16.7, -2.55), (19.45, -2.55)], 3.6, 5.1, EAST)
    slope([(15.45, -9.7), (19.4, -9.7), (19.4, -7.4), (15.45, -7.4)], 3.1, 4, EAST)
    # The veranda eaves on the garden, and the raised floor under them
    p.append(h.part(s.ring([(-4, -2), (9.3, -1.6), (9.4, 3.9), (8.2, 3.9), (8.1, -0.4), (-4, -0.7)]), 3, 3.2))
    p.append(h.part(s.box(-3.6, 8.6, -2.6, -1), 0, 0.5))
    # The Shokodo, the guest room in the garden
    p.append(h.part(s.box(9.9, 16.2, -2.4, 4.2), 0, 0.6))
    walls(10.4, 15.9, -2.4, 3.8, 4.4)
    skirt(9.4, 16.9, -2.55, 4.9, 10.2, 15.8, -1.4, 3.9, 4.4, 5.1)
    gable(10.2, 15.8, -1.4, 3.9, 5.1, 6.3)

    o = [(9.4, 4.9), (9.4, 3.9), (8.2, 3.9), (8.1, -0.4), (-4, -0.7), (-4, -2), (-10.6, -2.1), (-10.5, -7.7), (-11.7, -7.8), (-11.6, -12.6),
         (-5.1, -12.4), (-5.1, -14.1), (1.6, -14), (1.6, -13.2), (5.2, -13.1), (5.2, -14), (15.6, -13.9), (15.6, -9.7), (19.4, -9.7),
         (19.5, -2.5), (16.9, -2.5), (16.9, 4.9)]
    mark = ['...###.....',
            '..#####....',
            '.#######...',
            '..#.#.#....',
            '..#.#.#.#..',
            '#######.##.',
            '#########..',
            '.#.#.######',
            '.#.#.#.#.#.',
            '######.#.#.']
    return {'o': [s.ring(o)], 'p': p, 'v': 355, 'g': mark}
