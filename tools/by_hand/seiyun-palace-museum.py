"""Seiyun Palace (the Kathiri sultans' palace, a museum since 1984), Seiyun, Hadhramaut. Mud brick, lime-washed;
the present form is of the 1920s and 1930s on an older fort.

OpenStreetMap does not map it (the one outline nearby is another building). Plan from Esri's aerial view at zoom 18
(so 2 or 3 m either way) read with drone photographs (Saudi Press Agency 2025 from the east, square on; Slaati and
Getty from the south and south-west) and the well-known views from the south-east (Dreamstime, Alamy): a long
two-storey base, its east side a row of 22 windows, its south side an arcade of eleven arches with the gate pavilion
at its west end; the tall block of five more floors stands on it towards the west, a round turret at each corner, stepping up
from the west to a pavilion one floor higher on its east side; a lower white block north of it.

Heights are measured on the square-on drone photograph, scaled by the 60 m of the east side: the base 10.5 m, the
tall block's parapet about 28 m, the pavilion 32 m, the north block about 22 m (floors there come out at 3.2 m).
Estimated: the turrets' caps, where the
block steps (two floors lower in its western part, from the south-east photographs), the gate pavilion's 8 m, how far west the base runs, and the depth of the north block.
`along` runs east, `out` south (turned 3 degrees to the palace's walls). The bare terrace east of the palace and
the mound it stands on are not drawn.
"""


def draw(h):
    s = h.site(87)
    part = h.part
    B, M = 10.5, 28.0
    A0, A1, O0, O1 = -27.0, 2.0, -30.0, -1.0       # the tall block
    W = M - 6.4                                    # its west part, two floors lower
    p = [
        part(s.box(-29, 10.3, -45, 15), 0, B),                       # the base
        part(s.box(A0, A1, O0, O1), B, W),                           # the tall block
        part(s.box(-14, A1, O0, O1), W, M),
        part(s.box(-9, 1, -17, -6), M, 32.0),                        # the higher pavilion
        part(s.box(-22, -4, -39, -30), B, 22.0),                     # the north block
        part(s.box(-36, -29, 6, 14), 0, 8.0),                        # the gate pavilion
    ]
    for a, top in ((A0, W), (A1, M)):
        for o in (O0, O1):
            p.append(part(s.circle(a, o, 2.2, 16), B, top + 1.0))
            p.append(part(s.circle(a, o, 2.2, 16), top + 1.0, top + 2.6, 1.6, 'dome'))
    o = s.ring([(-29, -45), (10.3, -45), (10.3, 15), (-29, 15), (-29, 14), (-36, 14), (-36, 6), (-29, 6)])
    mark = ['.#...###.#.',
            '.#.#####.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [o], 'p': p, 'v': 315, 'g': mark}
