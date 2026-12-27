"""Joburg Contemporary Art Foundation (JCAF), 1 Durris Road, Forest Town, Johannesburg: a red-brick tram shed and electrical
substation of the city's tramways (they ran 1906 to 1961), turned into a gallery by StudioMAS, lead architect Pierre
Swanepoel (jcaf.org.za, Architecture & Heritage; visi.co.za, April 2021).

Which building: Wikipedia's coordinate, -26.1744, 28.0330, falls on the brick hall at the south end of Durris Road; the
satellite view there shows the folded red steel entrance and the two small lawns of the foundation's own photographs. The
record's pin lies about 75 m north of it, among houses. OpenStreetMap does not map the building.

Seen: the foundation's and Graham de Lacy's photographs in those two pages (the street corner, the entrance canopy from
the street and from inside, the glazed link between the two brick blocks) and Esri's satellite view, from which the
plan was traced: the hall 31 by 16 m with two low gabled roofs behind its parapet, the north block 14 by 8 m, the link.

Estimated from the photographs, by bollards, doors and storeys: the hall (8.5 m), the north block (7.6 m), the link (6.8 m),
the canopy (5 m at the street, 2.8 m at its lowest, 3.6 m at the link), the walls (2.9 m). The wedge-shaped concrete building south of the
hall is left out: no source says it is the foundation's.

`along` runs east-south-east down the hall to Durris Road, `out` runs south-south-west.
"""


def draw(h):
    s = h.site(99.7, -26.1743, 28.03295)
    part = h.part
    p = []

    # The hall: brick box with a parapet, two gabled roofs of sheet inside it, three ventilators.
    A0, A1, O0, O1 = -12.4, 18.8, 0.6, 16.6
    p.append(part(s.box(A0, A1, O0, O1), 0, 7.6))
    p.append(part(s.box(A0, A1, O0, O0 + 0.5), 7.6, 8.5))
    p.append(part(s.box(A0, A1, O1 - 0.5, O1), 7.6, 8.5))
    p.append(part(s.box(A0, A0 + 0.5, O0, O1), 7.6, 8.5))
    p.append(part(s.box(A1 - 0.5, A1, O0, O1), 7.6, 8.5))
    mid = (O0 + O1) / 2
    for o0, o1 in ((O0 + 0.7, mid - 0.1), (mid + 0.1, O1 - 0.7)):
        half = (o0 + o1) / 2
        p.append([[s.box(A0 + 0.7, A1 - 0.7, o0, half)], 7.6, 8.8, 1.1, 'skillion', 9.7, 0])
        p.append([[s.box(A0 + 0.7, A1 - 0.7, half, o1)], 7.6, 8.8, 1.1, 'skillion', 189.7, 0])
    for a in (-5.0, 4.3, 12.8):
        p.append(part(s.circle(a, 12.4, 0.45, 12), 8.6, 9.6))

    # The north block, with its string course below the upper windows.
    p.append(part(s.box(-12.6, 1.3, -17.6, -10.0), 0, 7.6))
    p.append(part(s.box(-12.8, 1.5, -17.8, -9.8), 7.5, 7.8))
    p.append(part(s.box(-12.8, 1.5, -17.8, -9.8), 5.0, 5.2))

    # The link: a brick back, and the glazed front on two floors facing the lawns.
    p.append(part(s.box(-12.6, -5.8, -10.0, O0), 0, 6.4))
    p.append(part(s.box(-5.8, 1.0, -10.0, O0), 0, 6.8))
    p.append(part(s.box(1.0, 1.25, -10.0, O0), 3.2, 3.6))
    p.append(part(s.box(1.0, 1.25, -10.0, O0), 6.4, 6.9))
    for i in range(6):
        o = -9.8 + 2.0 * i
        p.append(part(s.box(1.0, 1.25, o, o + 0.15), 0, 6.4))

    # The folded red steel entrance: a roof high at the street, dipping, and rising again to the link, carried on two
    # triangular plates that touch the ground: the inner one along its north edge, the outer one along its south edge.
    n = 13
    for i in range(n):
        t0, t1 = i / n, (i + 1) / n
        t = (t0 + t1) / 2
        a0, a1 = 1.6 + 19.8 * t0, 1.6 + 19.8 * t1
        top = round(2.8 + (0.8 * (0.45 - t) / 0.45 if t < 0.45 else 2.2 * (t - 0.45) / 0.55), 2)
        o0, o1 = -7.4 + 0.2 * t, -5.3 + 1.1 * t
        p.append(part(s.box(a0, a1, o0, o1), round(top - 0.3, 2), top))
        inner, outer = abs(t - 0.28) / 0.22, abs(t - 0.62) / 0.34
        if inner < 0.9:
            p.append(part(s.box(a0, a1, o0, o0 + 0.25), round((top - 0.3) * inner, 2), round(top - 0.3, 2)))
        if outer < 0.9:
            p.append(part(s.box(a0, a1, o1 - 0.25, o1), round((top - 0.3) * outer, 2), round(top - 0.3, 2)))

    # The brick walls round the lawns, open where the entrance passes.
    p.append(part(s.box(1.3, 21.0, -14.6, -14.2), 0, 2.9))
    p.append(part(s.box(20.6, 21.0, -14.6, -8.2), 0, 2.9))
    p.append(part(s.box(20.6, 21.0, -3.6, O0), 0, 2.9))
    p.append(part(s.box(18.8, 21.0, O0, O0 + 0.4), 0, 2.9))

    mark = ['##.........',
            '#####......',
            '#######.###',
            '#.#.###.###',
            '#.#.###.##.',
            '###.###.##.',
            '#######.#..',
            '#########..',
            '#########..',
            '###########']
    outline = s.ring([(A0, O1), (A0, O0), (-12.8, O0), (-12.8, -17.8), (1.5, -17.8), (1.5, -14.6), (21.0, -14.6), (21.0, O0),
                      (A1, O0), (A1, O1)])
    # From Durris Road on the north-east: the hall's corner at the left, the red entrance at the middle.
    return {'o': [outline], 'p': p, 'v': 250, 'g': mark}
