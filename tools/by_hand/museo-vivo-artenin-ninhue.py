"""Museo Vivo Artenin, Ninhue: a one-storey white craft house with tiled hipped roofs and gabled porches, opened in 2022.

The record gives the date. The outline and its place are OpenStreetMap's, which names the museum. Esri's aerial picture
shows the same two pieces, a block with a splayed wing at its west end, about 4 m further north, and their tiled hips.
The front comes from the one photograph found, in the national museum register: a porch on two posts under a clipped
gable that carries the name, a second gable to its right, and the wing's plain wall coming forward on the left. That
hollow corner fits only the south-south-east side of the outline, so the front is put there.
Measured: the plan. From the people in the photograph, good to about 0.4 m: the porch (posts 5.5 m apart, gable 7.5 m
wide), the eaves (2.6 m), the clipped gable's edge (3.2 m) and its peak (5.2 m). Estimated: where along the front the two
gables stand, how far they come forward, and the ridges behind.

`along` runs up the front to the east-north-east from the hollow corner; `out` runs from it to the south-south-east.
"""


def draw(h):
    s = h.site(65, -36.409892, -72.4012891)
    w = h.site(21, -36.4099002, -72.4014184)
    p = []
    box = lambda a0, a1, o0, o1, top, base=0: p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def plane(f, pts, base, eave, ridge, way):
        p.append([[f.ring(pts)], base, ridge, round(ridge - eave, 2), 'skillion', way, 0])
    # The block: walls and a hipped roof.
    box(0, 15.7, -13.2, 0, 2.6)
    a0, a1, o0, o1, m, e, r = -0.6, 16.3, -13.8, 0.5, -6.6, 2.6, 5.4
    plane(s, [(a0, o1), (a1, o1), (a1 - 6, m), (a0 + 6, m)], 2.4, e, r, 155)
    plane(s, [(a0, o0), (a1, o0), (a1 - 6, m), (a0 + 6, m)], 2.4, e, r, 335)
    plane(s, [(a0, o0), (a0, o1), (a0 + 6, m)], 2.4, e, r, 245)
    plane(s, [(a1, o0), (a1, o1), (a1 - 6, m)], 2.4, e, r, 65)
    # The wing at the west end, in its own frame: along to the north-north-east, out to the east-south-east.
    p.append(h.part(w.ring([(0, 0), (13.4, 0), (13.4, 7.5), (5.2, 10.4), (0, 10.4)]), 0, 2.6))
    a0, a1, o0, o1, m, r = -0.5, 13.6, -0.5, 10.9, 5.2, 5.0
    plane(w, [(a0, o0), (a1, o0), (a1 - 5, m), (a0 + 5, m)], 2.4, e, r, 291)
    plane(w, [(a0, o1), (a1, o1), (a1 - 5, m), (a0 + 5, m)], 2.4, e, r, 111)
    plane(w, [(a0, o0), (a0, o1), (a0 + 5, m)], 2.4, e, r, 201)
    plane(w, [(a1, o0), (a1, o1), (a1 - 5, m)], 2.4, e, r, 21)
    # The two clipped gables on the front, the first over the door.
    for c, f in ((5.0, 2.4), (12.3, 1.8)):
        k, d, b = 2.9, 2.0, -6.0
        plane(s, [(c - 3.7, b), (c - 3.7, f), (c - k, f), (c, f - d), (c, b)], 2.4, 2.6, 5.2, 245)
        plane(s, [(c + 3.7, b), (c + 3.7, f), (c + k, f), (c, f - d), (c, b)], 2.4, 2.6, 5.2, 65)
        plane(s, [(c - k, f), (c + k, f), (c, f - d)], 2.4, 3.2, 5.2, 155)
        for x in (c - 2.75, c + 2.75):
            box(x - 0.12, x + 0.12, f - 0.5, f - 0.26, 2.4)
    # The door's leaves and the step.
    box(3.9, 6.1, 0, 0.12, 2.1)
    box(2.0, 8.0, 0, 2.1, 0.12)
    o = [s.ring([(0, 0), (15.7, 0), (15.7, -13.2), (-1.2, -13.2)])[:-1] + [w.at(0, 0), w.at(0, 10.4), s.at(0, 0)]]
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '..#.....#..',
            '..#.###.#..',
            '..#.###.#..',
            '..#.###.#..']
    # Seen from the south-south-east, facing the porch.
    return {'o': o, 'p': p, 'v': 335, 'g': mark}
