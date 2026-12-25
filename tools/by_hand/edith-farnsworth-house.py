"""Edith Farnsworth House, Plano, Illinois (Ludwig Mies van der Rohe, designed 1945-50, built 1951).

One glass room and an open porch between a floor slab and a roof slab, hung on the inner faces of eight white steel
columns; south of it, towards the Fox River, a lower terrace on six columns, slipped west past the end of the house; a
flight of four steps from the lawn to the terrace and one of five from the terrace to the porch.

Sources: Mies van der Rohe's own drawings (the floor plan, the sections sheet and the stair sheet of June 1950, on
ArchEyes); the USGS laser survey of 2018 (USGS_LPC_IL_4County_Kane_2018_LAS_2019); photographs from the south, west and
north and a drone view; and OpenStreetMap's footprint (way 184780920), which gives the place and the bearing. The survey
agrees with the bearing to 0.3 degrees and with the place to under 1 m.

From the drawings: house 23.55 by 8.74 m, columns 6.7 m apart, floor 1.6 m above the ground, 2.9 m from floor to
ceiling, slab edges 0.38 m deep, the roof's top at 5.0 m (5.1 in the survey); porch 6.75 m at the west; terrace 16.8 by
6.75 m, 0.2 m from the house and running 6.7 m past its west end (6.5 in the survey); both flights 3.66 m wide, treads
0.36 m, the top step of the upper one 0.76 m; the wooden core with its end screens 7.6 by 3.8 m. Measured in the survey:
the terrace 0.95 m above the ground. Estimated: the drum that carries the pipes under the floor, seen in the
photographs, and the core drawn as one block up to the ceiling. Left out: the low vents on the roof.

`along` runs with the long side from the house's west end towards the east (bearing 79.4); `out` runs south, towards
the river. The house slab is centred on OpenStreetMap's rectangle, whose south-west corner is the origin.
"""


def draw(h):
    s = h.site(79.4, 41.6349565, -88.5358476)
    part = h.part
    L, W = 23.55, 8.74
    a0, a1 = 12.0 - L / 2, 12.0 + L / 2          # the slabs' west and east ends
    o0, o1 = -4.8 - W / 2, -4.8 + W / 2           # north and south edges
    floor, ceil, top = 1.6, 4.5, 5.0
    edge = 0.38
    p = []
    # The eight columns, outside the long edges, from the lawn to just under the roof's top edge.
    cols = [a0 + 1.7 + i * 6.72 for i in range(4)]
    for a in cols:
        for o in (o0 - 0.2, o1):
            p.append(part(s.box(a - 0.1, a + 0.1, o, o + 0.2), 0, top - 0.15))
    # The floor slab, floating, and the roof slab above it.
    p.append(part(s.box(a0, a1, o0, o1), floor - edge, floor))
    p.append(part(s.box(a0, a1, o0, o1), ceil, top))
    # The glass room; the porch at the west stays open. The core stands inside it, nearer the north side, and the
    # drum with the pipes under the core.
    p.append(part(s.box(a0 + 6.75, a1 - 0.05, o0 + 0.05, o1 - 0.05), floor, ceil))
    p.append(part(s.box(a0 + 12.2, a0 + 19.8, o1 - 7.5, o1 - 3.7), floor, ceil))
    p.append(part(s.circle(a0 + 16.0, o1 - 5.6, 0.45, 12), 0, floor - edge))
    # The lower terrace and its columns: three on the south edge, one on the north edge; the other two on the north
    # are the house's own.
    t0, t1 = a0 - 6.73, a0 + 10.07
    u0, u1 = o1 + 0.2, o1 + 6.95
    tz = 0.95
    p.append(part(s.box(t0, t1, u0, u1), tz - edge, tz))
    for a in (cols[0] - 6.72, cols[0], cols[1]):
        p.append(part(s.box(a - 0.1, a + 0.1, u1, u1 + 0.2), 0, tz - 0.05))
    a = cols[0] - 6.72
    p.append(part(s.box(a - 0.1, a + 0.1, u0 - 0.2, u0), 0, tz - 0.05))
    # The upper flight: five steps on the terrace, the top one level with the porch.
    sa0, sa1 = a0 + 3.23, a0 + 6.89
    for i in range(5):
        lo = o1 + (0.76 + 0.36 * (3 - i) if i < 4 else 0)
        hi = o1 + 0.76 + 0.36 * (4 - i)
        z = tz + (floor - tz) * (i + 1) / 5
        p.append(part(s.box(sa0, sa1, lo, hi), z - 0.06, z))
    # The lower flight: four steps from the lawn, the last one a step below the terrace.
    for i in range(4):
        z = tz * (i + 1) / 5
        p.append(part(s.box(sa0, sa1, u1 + 0.36 * (3 - i), u1 + 0.36 * (4 - i)), z - 0.06, z))
    outline = s.ring([(a0, o0), (a1, o0), (a1, o1), (t1, o1), (t1, u1), (t0, u1), (t0, u0), (a0, u0)])
    # Its mark: the white house on its legs, seen from the south, the terrace low at the left.
    mark = ['...........',
            '..#########',
            '..#..#.#..#',
            '..#..#.#..#',
            '..#..#.#..#',
            '..#########',
            '..#..#.#..#',
            '#######...#',
            '#..#..#....']
    # Seen from the southwest across the lawn, as in the photographs: the camera looks northeast.
    return {'o': [outline], 'p': p, 'v': 35, 'g': mark}
