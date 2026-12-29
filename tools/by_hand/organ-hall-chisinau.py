"""Organ Hall (Sala cu Orga), Chisinau: the former City Bank, a hall of white columns on Stefan cel Mare Boulevard with a
dark dome and spire behind its entrance porch; a concert hall since 1978.

Sources: photographs of every main side (Baumit's page on the renovation, Flickr) and Esri's aerial view, with
OpenStreetMap's outline (way 25192896) for the plan: 25 m across the front, about 60 m deep, with the side porticoes
of the hall standing 1 to 2 m out. No height is published. They are estimated from the photographs against the plan:
plinth 2.7 m, front and rear blocks 11 m, porch pediment 15.3, hall 14.3 with side pediments to 17.3, dome 20.3,
spire about 28. A pedimented rear or side doorway with a double stair appears in one photograph; its place could not
be settled, so it is left out.

`along` runs north-west across the front, `out` north-east to the boulevard; 0, 0 is the record's pin.
"""


def draw(h):
    s = h.site(315)
    P = h.part
    p = []

    def gable(a0, a1, o0, o1, base, top, rise, along):
        """A pediment in four steps: its triangle faces `out` (along=False) or `along` (True)."""
        n = 5
        for k in range(n):
            f = 1 - (k + 0.5) / n
            z0, z1 = base + (top - base) * k / n, base + (top - base) * (k + 1) / n
            if along:
                c, w = (o0 + o1) / 2, (o1 - o0) / 2 * f
                p.append(P(s.box(a0, a1, c - w, c + w), z0, z1))
            else:
                c, w = (a0 + a1) / 2, (a1 - a0) / 2 * f
                p.append(P(s.box(c - w, c + w, o0, o1), z0, z1))

    # plinth, then the lower blocks: front, link and rear, each with cornice and parapet
    p.append(P(s.box(-12.2, 12.2, 10.5, 30.1), 0, 2.7))
    p.append(P(s.box(-11.8, 11.8, 10.5, 29.8), 2.7, 10.0))
    p.append(P(s.box(-12.3, 12.3, 10.5, 30.3), 10.0, 10.3))
    p.append(P(s.box(-11.7, 11.7, 10.5, 29.7), 10.3, 11.0))
    p.append(P(s.box(-12.0, 11.6, -26.0, -16.4), 0, 10.0))
    p.append(P(s.box(-12.4, 12.0, -26.4, -16.4), 10.0, 10.3))
    p.append(P(s.box(-11.8, 11.4, -25.8, -16.4), 10.3, 11.0))
    # small columned bays on the sides of the link
    for a0, a1 in ((-13.0, -11.5), (11.5, 13.0)):
        p.append(P(s.box(a0, a1, 12.6, 18.2), 0, 10.3))
        gable(a0, a1, 12.4, 18.4, 10.3, 11.9, 0, True)
    # the concert hall
    p.append(P(s.box(-13.3, 12.9, -16.4, 10.5), 0, 13.2))
    p.append(P(s.box(-13.9, 13.5, -16.9, 11.0), 13.2, 13.6))
    p.append(P(s.box(-13.1, 12.7, -16.2, 10.3), 13.6, 14.3))
    p.append(P(s.box(-12.3, 11.9, -15.4, 9.5), 14.3, 15.8, 1.5, 'gabled'))
    # its porticoes: plinth, four columns, entablature, pediment, and the attic behind
    for side in (-1, 1):
        a_in, a_out = side * 13.0, side * 14.7
        lo, hi = min(a_in, a_out), max(a_in, a_out)
        p.append(P(s.box(lo, hi, -10.2, 5.2), 0, 2.7))
        for c in (-9.3, -4.8, -0.2, 4.3):
            p.append(P(s.circle(side * 14.1, c, 0.5, 12), 2.7, 11.6))
        p.append(P(s.box(lo, hi, -10.2, 5.2), 11.6, 13.7))
        gable(lo - 0.3, hi + 0.3, -10.9, 5.9, 13.7, 17.3, 0, True)
        b = side * 11.6
        p.append(P(s.box(min(b, a_in), max(b, a_in), -9.0, 4.0), 14.3, 16.7))
    # the entrance: steps between the lions, paired columns, entablature and pediment
    p.append(P(s.box(-5.6, 5.6, 29.8, 33.4), 0, 2.7))
    p.append(P(s.box(-4.0, 4.0, 33.4, 34.6), 0, 1.7))
    p.append(P(s.box(-4.0, 4.0, 34.6, 35.8), 0, 0.8))
    for a in (-4.7, -3.1, 3.1, 4.7):
        p.append(P(s.circle(a, 32.6, 0.5, 12), 2.7, 10.7))
        p.append(P(s.box(a - 0.5, a + 0.5, 29.8, 30.5), 2.7, 10.7))
    p.append(P(s.box(-5.4, 5.4, 22.4, 33.3), 10.7, 12.5))
    gable(-6.0, 6.0, 22.4, 33.8, 12.5, 15.3, 0, False)
    gable(-5.8, 5.8, 22.0, 33.2, 12.5, 15.1, 0, True)
    # the dome, its lantern and the spire
    p.append(P(s.circle(0, 26.6, 4.1, 28), 12.5, 15.8))
    p.append(P(s.circle(0, 26.6, 3.8, 28), 15.8, 20.3, 4.5, 'dome'))
    p.append(P(s.circle(0, 26.6, 1.3, 14), 19.8, 21.6))
    p.append(P(s.circle(0, 26.6, 1.0, 14), 21.6, 23.6, 2.0, 'onion'))
    p.append(P(s.circle(0, 26.6, 0.22, 8), 23.4, 28.0, 3.6, 'cone'))
    o = [s.ring([(-12.2, -26.2), (11.8, -26.2), (11.8, -16.4), (12.9, -16.4), (12.9, -10.3), (14.7, -10.3), (14.7, 5.2),
                 (12.9, 5.2), (12.9, 10.5), (12.2, 10.5), (12.2, 30.1), (5.6, 30.1), (5.6, 34.4), (-5.6, 34.4),
                 (-5.6, 30.1), (-12.2, 30.1), (-12.2, 10.5), (-13.3, 10.5), (-13.3, 5.2), (-14.7, 5.2),
                 (-14.7, -10.3), (-13.3, -10.3), (-13.3, -16.4), (-12.2, -16.4)])]
    # The boulevard front: spire, dome, pediment on paired columns, low wings.
    mark = ['.....#.....',
            '.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '..#######..',
            '####...####',
            '#.##...##.#',
            '#.##.#.##.#',
            '####.#.####',
            '..#######..']
    return {'o': o, 'p': p, 'v': 248, 'g': mark}
