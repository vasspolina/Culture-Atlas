"""Khoj Studios, S-17 Khirki Extension, New Delhi: two old houses joined round two courts by Studio Lotus, 2012-13.

Which plot: OpenStreetMap has Khoj only as a point and a rough patch of 2011, west of a long tan block. The building is the
plot east of that block: Esri's dated view of 29 May 2025 shows there the steel grid over the south-west terrace, the tree
court behind it and the second court to the north-east, as on the architect's terrace plan. The mapped east corner of the
tan block places the west wall on the street map.

Sources: Studio Lotus's three floor plans and two sections (architexturez.net, az-cf-193279), its photographs, and the
street photographs on khojstudios.org. The drawings carry no scale. Their width was set to 20.5 m from the aerial views
(20.7 to 21.2 m read on two dates); the depth then comes to 17.2 m (16.6 to 17.1 m read) and the people drawn in the
sections to about 1.6 m. Heights are read from the sections at that scale, above the street: first floor 2.5, roofs 6.1
to 6.7, rear top storey 8.5 and 9.5, stair tower 9.6. The parapets of the street front (7.2, 7.6) and the height of the
steel grid (9.3) and of the lower frame before the hall (6.6) are proportions on the street photograph, about 0.5 m
either way. The bridges and open stairs in the courts are left out.

`along` runs along the street front from its west corner (0) to the east end (20.5), bearing 85.5; `out` is 0 at the
street and negative into the plot, to -17.2 at the back.
"""


def draw(h):
    s = h.site(85.5, 28.53103 - 4.4 / 111320, 77.21744 + 16.1 / 97808)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top):
        p.append(part(s.box(a0, a1, o0, o1), base, top))

    # West house, back range: two floors, then two rooms on the roof with a gap between them.
    box(0, 10.4, -17.2, -11.8, 0, 6.5)
    box(0, 3.5, -17.2, -13.0, 6.5, 9.5)
    box(6.7, 10.4, -17.2, -13.0, 6.5, 9.5)
    # West house, street range: its back wall runs askew to the tree court; the east part is set back below.
    p.append(part(s.ring([(0, -6.7), (6.2, -7.6), (6.2, 0), (0, 0)]), 0, 6.1))
    p.append(part(s.ring([(6.2, -7.6), (10.3, -8.0), (10.3, -2.3), (6.2, -2.3)]), 0, 6.1))
    box(6.2, 10.3, -2.3, 0, 2.4, 6.1)
    box(9.9, 10.3, -0.4, 0, 0, 2.4)
    box(0, 0.3, -11.8, -6.7, 0, 8.0)      # the outer wall of the tree court
    # The parapets of its front.
    box(0, 6.2, -0.3, 0, 6.1, 7.2)
    box(6.2, 10.3, -0.3, 0, 6.1, 7.6)
    box(10.0, 10.3, -8.0, -0.3, 6.1, 7.6)
    # East house: stair tower, back range and its roof rooms, the east range, the hall with its high street wall.
    box(10.4, 12.3, -17.2, -14.9, 0, 9.6)
    box(12.3, 20.5, -17.2, -13.6, 0, 6.5)
    box(12.3, 17.8, -17.2, -14.9, 6.5, 8.5)
    box(18.6, 20.5, -17.2, -13.8, 6.5, 8.5)
    box(14.7, 17.2, -13.6, -9.8, 0, 2.5)
    box(17.2, 20.5, -13.6, -2.4, 0, 6.5)
    box(10.4, 17.2, -9.8, -2.4, 0, 6.7)
    box(10.4, 20.5, -2.7, -2.4, 6.5, 7.9)
    box(17.2, 20.5, -2.4, -0.2, 0, 3.5)
    # The steel grid over the west house and its court, and the lower frame before the hall.
    for a in (0.1, 3.3, 6.2, 10.1):
        for o in (-11.7, -4.1, -0.2):
            box(a, a + 0.2, o, o + 0.2, 0 if o < -11 else 6.1, 9.3)
        box(a, a + 0.2, -11.7, 0, 9.1, 9.3)
    for o in (-4.1, -0.2):
        box(0.1, 10.3, o, o + 0.2, 9.1, 9.3)
    for a in (10.5, 13.0, 15.1, 17.0):
        box(a, a + 0.2, -0.4, -0.2, 0, 6.6)
        box(a, a + 0.2, -2.4, -0.4, 6.4, 6.6)
    box(10.5, 20.5, -0.4, -0.2, 6.4, 6.6)
    box(20.3, 20.5, -0.4, -0.2, 3.5, 6.6)
    # Its mark: the grid over the west house and the lower frame before the hall.
    mark = ['######.....',
            '#.#..#.....',
            '#.#..######',
            '######.#..#',
            '######.#..#',
            '######.#..#',
            '#.##.#.#.##',
            '#.##.#.#.##']
    return {'o': [s.box(0, 20.5, -17.2, 0)], 'p': p, 'v': 320, 'g': mark}
