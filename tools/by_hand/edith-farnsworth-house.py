"""Edith Farnsworth House, 14520 River Road, Plano, Illinois (Ludwig Mies van der Rohe, designed 1945-50, built 1951).

From OpenStreetMap's footprint of the house (way 184780920, "Edith Farnsworth House": a rectangle about 24 by 9.6 m whose
long side runs at a bearing of about 79 degrees, along the Fox River), the dimensions in the house's Wikipedia article
and the NPS register form, and the well-known view from the southwest across the lawn. Published: the floor slab
77 ft 3 in by 28 ft 8 in (23.5 by 8.7 m), raised 5 ft 3 in (1.6 m) above the ground; the roof slab 9 ft 6 in (2.9 m)
above the floor; eight H columns, four on each long side, 22 ft (6.7 m) apart; the glazed room 55 by 28 ft at the east,
an open porch at the west; the core 13 by 25 ft; the lower terrace 55 by 22 ft (16.8 by 6.7 m) on its own legs,
south of the house and slipped west ("downstream"), reached by a flight of four steps from the lawn and a flight of
five from the terrace to the porch. Estimated: the slabs' fascia depth (0.38 m), the terrace at 0.8 m, how far the
terrace runs past the house's west end (4.5 m), the width and place of the two flights.
`along` runs with the long side from the house's west end towards the east (bearing 79.4); `out` runs south, towards
the river; the house's southwest corner, as OpenStreetMap maps it, is the origin, and the house slab is centred on the
mapped rectangle.
"""


def draw(h):
    s = h.site(79.4, 41.6349565, -88.5358476)
    part = h.part
    L, W = 23.55, 8.74
    a0, a1 = 12.0 - L / 2, 12.0 + L / 2          # the slabs' west and east ends
    o0, o1 = -4.8 - W / 2, -4.8 + W / 2           # north and south edges
    floor, ceil = 1.6, 1.6 + 2.9                 # floor top, roof soffit
    fascia = 0.38
    p = []
    # The eight columns, on the outside of the long edges, running from the lawn to the roof's top edge.
    c0 = 12.0 - 1.5 * 6.7
    for i in range(4):
        a = c0 + i * 6.7
        for o in (o0 - 0.2, o1):
            p.append(part(s.box(a - 0.1, a + 0.1, o, o + 0.2), 0, ceil + fascia))
    # The floor slab, floating, and the roof slab above it.
    p.append(part(s.box(a0, a1, o0, o1), floor - fascia, floor))
    p.append(part(s.box(a0, a1, o0, o1), ceil, ceil + fascia))
    # The glass room, the eastern two-thirds; the porch at the west stays open. The core stands inside it.
    g0 = a1 - 16.8
    p.append(part(s.box(g0, a1 - 0.05, o0 + 0.05, o1 - 0.05), floor, ceil))
    p.append(part(s.box(g0 + 4.4, g0 + 12.0, o0 + 1.6, o0 + 5.6), floor, ceil))
    # The lower terrace, south of the porch and slipped west past the house's end, on four legs of its own.
    t0, t1 = a0 - 4.5, a0 - 4.5 + 16.8
    u0, u1 = o1 + 0.3, o1 + 0.3 + 6.7
    tz = 0.8
    p.append(part(s.box(t0, t1, u0, u1), tz - 0.3, tz))
    for a in (t0 + 0.6, t1 - 0.6):
        for o in (u0 + 0.6, u1 - 0.6):
            p.append(part(s.box(a - 0.1, a + 0.1, o - 0.1, o + 0.1), 0, tz - 0.3))
    # The upper flight: five steps on the terrace, rising north to the porch in its middle bay.
    sa0, sa1 = a0 + 2.6, a0 + 6.3
    for i in range(5):
        p.append(part(s.box(sa0, sa1, o1 - 0.05, u0 + 0.35 * (5 - i)), tz, tz + (floor - tz) * (i + 1) / 6))
    # The lower flight: four steps from the lawn up to the terrace's south edge.
    la0, la1 = t0 + 4.0, t0 + 7.7
    for i in range(4):
        p.append(part(s.box(la0, la1, u1 - 0.3, u1 + 0.3 * (4 - i)), 0, tz * (i + 1) / 5))
    outline = s.ring([(a0, o0), (a1, o0), (a1, o1), (t1, o1), (t1, u1), (t0, u1), (t0, u0), (a0, u0)])
    # Its mark: the white house on its legs, seen from the south, the terrace low at the left.
    mark = ['...........',
            '###########',
            '.#....#####',
            '.#....#####',
            '.#....#####',
            '###########',
            '.#....#..#.',
            '######...#.',
            '#....#.....']
    # Seen from the southwest across the lawn, as in the photographs: the camera looks northeast.
    return {'o': [outline], 'p': p, 'v': 35, 'g': mark}
