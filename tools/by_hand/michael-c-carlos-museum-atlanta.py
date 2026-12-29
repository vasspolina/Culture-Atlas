"""Michael C. Carlos Museum, Emory University, 571 South Kilgo Circle, Atlanta, Georgia: the marble building by Michael
Graves that the museum opened in 1993 (architect and date from the museum and the New Georgia Encyclopedia).

A long hall under a low tiled hip roof with a broad wing towards South Kilgo Circle, where the door is a tent-shaped
opening at the foot of a tower bay. On the other side, one storey higher, a square porch crowned by an open lattice of
three spreading slabs faces the university's quadrangle, with the wall sloping down to both sides of it.

Measured, from the USGS laser scan of 2018 (GA_Statewide_B3_2018), in metres above South Kilgo Circle at the tent door: every
eaves line, the eaves 15.1, the ridges 18.05, the corner pavilions 16.1, the tower bay 14.85, the porch 11.25 and its lattice
14.45, the sloping walls 5.4 to 9.9, the flat link 14.35. The quadrangle lies 3.65 m higher than South Kilgo Circle: seen from
there the eaves are 11.5 m high.
Scaled from photographs: the tent door (7 m wide, 4 m high), the opening of the porch, the lattice's posts, the eaves' depth.
OpenStreetMap (way 51284602) lies about 0.8 m too far east; the scan was followed.
Not drawn: Michael C. Carlos Hall, the older building joined on the south-west by the flat link, which is mapped apart.
Left out: windows, bands of darker stone, the lattice pattern on the tower bay, the stairs and pergola on the north-east.
Seen: all four sides.

`along` runs north-east (bearing 53.9), `out` runs south-east, to South Kilgo Circle.
"""


def draw(h):
    s = h.site(53.9, 33.790418, -84.324235)
    part, box, ring = h.part, s.box, s.ring
    q = 3.65                                    # the quadrangle above South Kilgo Circle
    e, d = 14.8, .6                             # underside of the eaves, and how far they stand out

    def hall(a0, a1, o0, o1, top, shape):       # walls, and a tiled roof standing out over them
        return [part(box(a0 + d, a1 - d, o0 + d, o1 - d), 0, e),
                part(box(a0, a1, o0, o1), e, top, round(top - e - .3, 2), shape)]

    p = hall(-8.5, 26.6, -10, 8.3, 18.05, 'hipped') + hall(-12.9, -5.3, -12.5, -4.9, 16.1, 'pyramidal') \
        + hall(23.9, 30.7, -12.9, -5.3, 16.1, 'pyramidal')
    p += [
        part(box(.6, 18.3, 0, 14.9), 0, e),
        part(box(0, 18.9, -9.9, 17.6), e, 18, 2.9, 'hipped'),
        part(box(-17.6, -7.9, -6.8, 6.4), 0, 14.35),
        # The wing's front, with the tower bay before it.
        part(box(.6, 4.8, 14.9, 17), 0, e),
        part(box(14.4, 18.3, 14.9, 17), 0, e),
        part(box(4.8, 14.4, 14.9, 17.9), 4, 14.85),
    ]
    # The tent door: its two sloping sides in steps.
    m, n = 9.6, 5
    for i in range(n):
        w = 3.5 * (1 - (i + .5) / n)
        p.append(part(box(4.8, m - w, 14.9, 17.9), 4 * i / n, 4 * (i + 1) / n))
        p.append(part(box(m + w, 14.4, 14.9, 17.9), 4 * i / n, 4 * (i + 1) / n))
    # The porch to the quadrangle, and the open lattice on it.
    p += [
        part(box(4.7, 13.7, -14.1, -11.5), 0, q + .7),
        part(box(4.7, 6.7, -14.1, -11.5), q + .7, 8.85),
        part(box(11.7, 13.7, -14.1, -11.5), q + .7, 8.85),
        part(box(4.7, 13.7, -11.5, -9.4), 0, 8.85),
        part(box(4.7, 13.7, -14.1, -9.4), 8.85, 11.25),
    ]
    for z, a, o in ((12.2, 5.95, -12.9), (13.15, 5.6, -13.3), (14.1, 5.2, -13.8)):
        b = 18.4 - a
        p.append(part(ring([(a, -9.4), (a, o), (b, o), (b, -9.4), (11.6, -9.4), (11.6, -12), (6.8, -12), (6.8, -9.4)]), z, z + .35))
    for a, o in [(6.15 + 1.4 * i, -12.7) for i in range(5)] + [(6.15, -11), (11.75, -11)]:
        p.append(part(box(a, a + .5, o, o + .5), 11.25, 14.1))
    # The walls that slope down from it.
    for a0, a1, down in ((-5, 4.7, 233.9), (13.7, 23.4, 53.9)):
        r = part(box(a0, a1, -11.2, -9.4), 0, 9.95, 4.6, 'skillion')
        r[5] = down
        p.append(r)
    outline = ring([(-17.6, -6.8), (-12.3, -6.8), (-12.3, -11.9), (-5.9, -11.9), (-5.9, -11.2), (4.7, -11.2), (4.7, -14.1), (13.7, -14.1),
                    (13.7, -11.2), (24.5, -11.2), (24.5, -12.3), (30.1, -12.3), (30.1, -5.9), (26, -5.9), (26, 7.7), (18.3, 7.7), (18.3, 17),
                    (14.4, 17), (14.4, 17.9), (4.8, 17.9), (4.8, 17), (.6, 17), (.6, 7.7), (-7.9, 7.7), (-7.9, 6.4), (-17.6, 6.4)])
    # The South Kilgo Circle front: the tower bay with its tent door.
    mark = ['...#####...',
            '###########',
            '.#########.',
            '.##.#.#.##.',
            '.#########.',
            '.#########.',
            '.#########.',
            '.####.####.',
            '.###...###.',
            '.##.....##.']
    return {'o': [outline], 'p': p, 'v': 345, 'g': mark}
