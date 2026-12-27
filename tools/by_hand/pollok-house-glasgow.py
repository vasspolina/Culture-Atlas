"""Pollok House, Pollok Country Park, Glasgow: a plain four-storey block under a low roof set with chimneys, with a lower pavilion on
each side joined by short links, a bow-ended porch to the north and a low service wing stepping down to the west.

Measured: plan and heights from the Scottish Government's open lidar surface model (phase 5, 50 cm grid), above the
terrace the house stands on (19.7 m): eaves 13.1 m, roof 14.6 m, pavilions 8.7 m, their chimneys 14.3 m. The lidar puts the house
about 1 m west of OpenStreetMap's outline and its position is used. The ground west of the house is about 2 m lower, so the service
wing shows 2 m less wall here than it has. The garden terraces and their corner pavilions are left out.
Estimated from photographs (Flickr 8700514466, 6159571623, 7419559286, 28660356478): the pediment, the sizes of chimneys, the steps.
`along` runs up the garden front to the east-south-east (bearing 114.7), `out` to the garden (south-south-west).
"""


def draw(h):
    s = h.site(114.7)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', down=None):
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = down
        p.append(q)
    EAST, GARDEN = 114.7, 204.7
    # The house, its flat-topped roof and the pediment on the entrance side.
    box(9.2, 34.3, -9.2, 7.6, 0, 13.0)
    box(8.9, 34.6, -9.5, 7.9, 13.0, 14.7, 1.4, 'mansard')
    box(15.9, 27.5, -9.7, -3.4, 13.0, 15.4, 2.2, 'gabled', EAST)
    box(21.3, 22.1, -9.5, -8.7, 15.2, 16.9)
    for a, o, da, do in ((16.8, -2.9, 0.7, 1.5), (26.5, -2.9, 0.7, 1.5), (19.3, 1.4, 0.7, 1.4), (24.1, 1.4, 0.7, 1.4), (15.4, 0.0, 1.2, 0.7), (28.2, 0.0, 1.2, 0.7)):
        box(a - da, a + da, o - do, o + do, 14.0, 18.8)
    for a in (10.2, 33.2):
        box(a - 0.6, a + 0.6, -2.4, 0.2, 13.0, 16.8)
    # Links and pavilions, each pavilion with one big chimney on its outer wall.
    box(7.8, 9.2, -7.2, 6.0, 0, 6.2)
    box(34.3, 35.6, -7.2, 6.0, 0, 6.2)
    for a0, a1, o0, o1, c in ((-1.2, 8.0, -10.7, 9.3, -0.7), (35.4, 45.2, -10.5, 9.6, 44.0)):
        box(a0, a1, o0, o1, 0, 7.0)
        box(a0 - 0.3, a1 + 0.3, o0 - 0.3, o1 + 0.3, 7.0, 8.8, 1.6, 'mansard')
        box(c - 0.9, c + 0.9, -2.6, 2.4, 0, 9.6)
        box(c - 0.7, c + 0.7, -2.0, 1.6, 9.6, 14.2)
    # The porch, square at the house and round at the door.
    box(16.6, 27.0, -17.6, -9.2, 0, 7.4)
    p.append(part(s.arc(21.8, -17.6, 0.01, 4.4, 180, 360, 16), 0, 7.4))
    box(20.4, 23.2, -22.5, -21.4, 0, 4.6, 0.9, 'gabled', EAST)
    # The garden door's steps.
    box(19.0, 24.6, 7.6, 9.2, 0, 1.9)
    box(19.8, 23.8, 9.2, 12.4, 0, 1.9, 1.9, 'skillion', GARDEN)
    # The service wing.
    box(-36.4, -26.8, -29.8, 11.4, 0, 4.8, 2.4, 'gabled', EAST)
    box(-27.0, -1.2, -9.2, -1.6, 0, 4.8, 2.7, 'gabled', GARDEN)
    box(-27.0, -1.2, -1.6, 7.8, 0, 2.2)
    box(-28.4, -19.2, 0.2, 11.8, 0, 5.8, 0.9, 'hipped')
    box(-20.6, -19.2, 3.4, 8.0, 0, 9.0)
    box(-24.2, -23.0, -6.4, -4.0, 4.0, 6.4)
    o = [(-36.4, -29.8), (-26.8, -29.8), (-26.8, -9.2), (-1.2, -9.2), (-1.2, -10.7), (8.0, -10.7), (8.0, -9.2), (16.6, -9.2), (16.6, -17.6), (18.0, -20.0),
         (20.4, -22.4), (23.2, -22.4), (25.6, -20.0), (27.0, -17.6), (27.0, -9.2), (35.4, -9.2), (35.4, -10.5), (45.2, -10.5), (45.2, 9.6), (35.4, 9.6), (35.4, 7.6),
         (24.6, 7.6), (23.8, 12.4), (19.8, 12.4), (19.0, 7.6), (8.0, 7.6), (8.0, 9.3), (-1.2, 9.3), (-1.2, 7.8), (-19.2, 7.8), (-19.2, 11.8), (-36.4, 11.4)]
    mark = ['...#.#.#...',
            '..#######..',
            '..#.#.#.#..',
            '#.#######.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.###.#.#',
            '####...####']
    # From the garden, a little from the left.
    return {'o': [s.ring(o)], 'p': p, 'v': 36, 'g': mark}
