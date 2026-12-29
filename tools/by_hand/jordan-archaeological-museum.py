"""Jordan Archaeological Museum, on the Citadel Hill, Amman: a low flat-roofed stone building, a tall front block with
the outside stair to its door, lower wings behind it, and a raised square with windows over the middle hall.

Sources: OpenStreetMap way 381723554 (outline), the Esri satellite view (the raised square, the stair, the width of
the front block), and photographs of the south front (visitjordan.com, Flickr). No published height was found.
Measured from the outline and the satellite view: all plan sizes. Estimated: every height, scaled from the front's
width in the photographs (door sill 3.2 m, front parapet 7.8 m, wings 6.4 m); the raised square's 8.7 m from its shadow
and the high windows seen inside.
`along` runs east with the front, `out` runs south from the pin, so the building lies at negative `out`.
"""


def draw(h):
    s = h.site(90)
    wings = [(-12.6, -26.1), (11.6, -25.5), (11.1, -6.0), (-13.1, -6.6)]
    p = [
        h.part(s.ring(wings), 0, 6.4),
        h.part(s.box(-7.9, 6.0, -13.0, -0.8), 0, 7.8),          # front block
        h.part(s.box(-4.3, 3.8, -17.7, -9.2), 6.4, 8.7),        # raised square over the hall
        h.part(s.box(-3.0, 1.0, -0.8, 0.6), 0, 3.2),            # landing
    ]
    n = 8
    for i in range(n):                                          # the stair, between two sloping cheek walls
        a, b, z = 0.6 + i * 0.75, 0.6 + (i + 1) * 0.75, 3.2 * (n - i) / (n + 1)
        p.append(h.part(s.box(-2.6, 0.6, a, b), 0, round(z, 2)))
        for x in (-3.0, 0.6):
            p.append(h.part(s.box(x, x + 0.4, a, b), 0, round(z + 0.7, 2)))
    o = s.ring([(-12.6, -26.1), (11.6, -25.5), (11.1, -6.0), (6.0, -6.1), (6.0, -0.8), (1.0, -0.8), (1.0, 6.6),
                (-3.0, 6.6), (-3.0, -0.8), (-7.9, -0.8), (-7.9, -6.5), (-13.1, -6.6)])
    return {'o': [o], 'p': p, 'v': 0, 'g': [
        '..#######..',
        '..#######..',
        '####...####',
        '####...####',
        '####...####',
        '####...####',
        '####.#.####',
        '###.###.###',
        '##.#####.##',
    ]}
