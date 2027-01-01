"""Art Gallery of Peterborough, 250 Crescent Street, Peterborough, Ontario, in Del Crary Park on Little Lake: a
two-storey house with a hipped roof and a porch on posts, and the gallery wing of 1979 joined to its south side: a
long flat-roofed block with a lower band along the street, rooms stepping down towards the lake behind, and at its
corner by the entrance the tall red wall that carries the word Art.

The plan is measured on the Esri aerial picture (zoom 19); OpenStreetMap's outline (way 77774586, CanVec) is the same
building drawn more roughly and about 2 m off. No heights are published. From photographs taken from Crescent Street
with the sign on the red wall (Doors Open Ontario, kawarthanow.com), by the house's two storeys and its porch: the
house's eaves about 6 m and its ridge 8.2 m, the red wall 8.5 m, the wing 6.5 m, the band along the street 4.2 m.
The stepped rooms behind (4.3 m) are estimated from their shadows on the aerial picture; no photograph found shows
them.
`along` runs south with the street front (bearing 180), `out` runs west, to Crescent Street.
"""


def draw(h):
    s = h.site(180)
    part, box = h.part, s.box
    p = [
        # The house, its porch on four posts, and the link to the wing.
        part(box(-1.5, 10.0, 10.0, 27.0), 0, 8.2, 2.2, 'hipped'),
        part(box(0.0, 9.0, 27.0, 29.5), 2.7, 3.1),
        part(box(10.0, 12.0, 9.0, 16.0), 0, 3.5),
        # The gallery wing, the band along the street and the red wall.
        part(box(12.0, 41.0, 6.0, 16.5), 0, 6.5),
        part(box(22.0, 42.0, 16.5, 18.5), 0, 4.2),
        part(box(11.0, 16.0, 16.8, 17.5), 0, 8.5),
        # The rooms stepping down to the lake.
        part(box(13.0, 19.0, -8.0, 6.0), 0, 4.3),
        part(box(19.0, 24.0, -5.0, 6.0), 0, 4.3),
        part(box(24.0, 30.0, -2.0, 6.0), 0, 4.3),
        part(box(30.0, 35.0, 1.5, 6.0), 0, 4.3),
    ]
    for a in (0.2, 3.0, 6.0, 8.8):
        p.append(part(box(a - 0.15, a + 0.15, 29.1, 29.4), 0, 2.7))
    outline = s.ring([(-1.5, 10.0), (-1.5, 27.0), (0.0, 27.0), (0.0, 29.5), (9.0, 29.5), (9.0, 27.0), (10.0, 27.0), (10.0, 16.0), (11.0, 16.0),
                      (11.0, 17.5), (16.0, 17.5), (16.0, 16.5), (22.0, 16.5), (22.0, 18.5), (42.0, 18.5), (42.0, 16.5), (41.0, 16.5), (41.0, 6.0),
                      (35.0, 6.0), (35.0, 1.5), (30.0, 1.5), (30.0, -2.0), (24.0, -2.0), (24.0, -5.0), (19.0, -5.0), (19.0, -8.0), (13.0, -8.0),
                      (13.0, 6.0), (12.0, 6.0), (12.0, 9.0), (10.0, 9.0), (10.0, 10.0)])
    # The house with its hipped roof, the tall red wall, the long wing.
    mark = ['...........',
            '...........',
            '...........',
            '....##.....',
            '.#####.....',
            '#######....',
            '#.#.###....',
            '###########',
            '#.#.###...#',
            '####.######',
            '####.######']
    return {'o': [outline], 'p': p, 'v': 90, 'g': mark}
