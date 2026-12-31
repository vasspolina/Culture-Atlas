"""The Hive, 47 to 51 Lever Street, Manchester (HKR and 5plus Architects, 2010), where Arts Council England has its office.

Plan: OpenStreetMap's outline, 50.4 m along Lever Street and 36.4 m deep, with its courtyard. Floors 3.375 m from one to the
next (the architects' description on e-architect.com), a ground floor and six more (the letting notices).
From photographs (manchesterhistory.net): two brick blocks of three floors laid across the building over a white recessed
floor, two dark brick floors on concrete posts below, the lane that runs through the middle under glazed bridges, the
metal screen in six panels along Lever Street, tall slots of windows.
Estimated from those photographs: the ground floor's height (4.5 m), where the brick blocks end along the street (taken from
the courtyard's edges), the widths of the windows, fins and panels. The roof plant is not drawn: no photograph shows it.
`along` runs northeast with Lever Street from its south corner, `out` runs towards the street, so the building is at negative `out`.
"""


def draw(h):
    s = h.site(39.7, 53.483022, -2.233316)
    part, box = h.part, s.box
    W, D, F = 50.4, 36.4, 3.375
    one, two, three = 4.5, 4.5 + 2 * F, 4.5 + 3 * F
    top = 4.5 + 6 * F + 1.0
    lane = (-21.3, -15.8)
    ends = ((0, 21.4), (32.9, W))
    p = []
    for o0, o1 in ((-D, lane[0]), (lane[1], 0)):
        p.append(part(box(1.2, W - 1.2, o0 + (1.2 if o0 == -D else 0), o1 - (1.2 if o1 == 0 else 0)), 0, one))   # the shops behind the posts
        p.append(part(box(0, W, o0, o1), one, one + F))                      # the dark brick floors
        p.append(part(box(0, W, o0, o1), one + F, two))
        p.append(part(box(1.8, W - 1.8, o0 + (1.0 if o0 == -D else 0), o1 - (1.0 if o1 == 0 else 0)), two, three))  # the white floor
        front = 0 if o1 == 0 else -D
        inward = -1 if front == 0 else 1
        for i in range(9):
            a = (W - 0.6) * i / 8
            p.append(part(box(a, a + 0.6, *sorted((front, front + inward * 0.9))), 0, one))
        for a in (0, W - 0.9):
            for k in (1, 2):
                o = front + inward * 6.2 * k
                p.append(part(box(a, a + 0.9, o - 0.3, o + 0.3), 0, one))
        for a in (0, W - 0.25):                                              # the terrace's rail
            p.append(part(box(a, a + 0.25, o0, o1), two, two + 0.7))
    for a0, a1 in ends:                                                      # the bridges over the lane
        outer, inner = (a0 + 1.5, a1) if a0 == 0 else (a0, a1 - 1.5)
        p.append(part(box(outer, inner, *lane), one + F, two))
        p.append(part(box(outer + 0.3, inner - 0.3, *lane), two, three))
        p.append(part(box(a0 + 1.2 * (a0 == 0), a1 - 1.2 * (a1 == W), -D, 0), three, top))                       # the brick blocks
    # The slots of windows: three floors tall in the brick blocks, one floor each in the dark brick.
    for wall, e in ((1.2, -1), (W - 1.2, 1)):
        for i in range(12):
            o = -1.9 - i * 2.95
            p.append(part(box(*sorted((wall, wall + e * 0.14)), o - 0.35, o + 0.35), three + 0.7, top - 1.3))
            if i % 4 == 1:
                p.append(part(box(*sorted((wall, wall + e * 0.14)), o - 1.4, o - 0.75), three, top - 0.4))
    for wall, e in ((0, -1), (W, 1)):
        for lo, hi, n in ((-15.0, -0.8, 5), (-D + 0.8, -22.1, 5)):
            for i in range(n):
                o = lo + (hi - lo) * (i + 0.5) / n
                for z in (one, one + F):
                    p.append(part(box(*sorted((wall, wall + e * 0.14)), o - 0.7, o + 0.7), z + 0.45, z + F - 0.4))
    # Lever Street and the back: each brick block is a frame round dark fins on one half and tall windows on the other.
    for face, e in ((0, 1), (-D, -1)):
        def out(d):
            return sorted((face, face + e * d))
        for a0, a1 in ends:
            a0, a1 = a0 + 1.2 * (a0 == 0), a1 - 1.2 * (a1 == W)
            for x0, x1 in ((a0, a0 + 0.5), (a1 - 0.5, a1)):
                p.append(part(box(x0, x1, *out(0.6)), three, top))
            p.append(part(box(a0, a1, *out(0.6)), three, three + 0.5))
            p.append(part(box(a0, a1, *out(0.6)), top - 0.6, top))
            mid = a0 + (a1 - a0) * 0.45
            n = 7
            for i in range(n):
                x = a0 + 1.1 + (mid - a0 - 1.1) * i / (n - 1)
                p.append(part(box(x - 0.12, x + 0.12, *out(0.55)), three + 0.5, top - 0.6))
            for i in range(4):
                x = mid + 1.4 + (a1 - mid - 2.8) * i / 3
                p.append(part(box(x - 0.4, x + 0.4, *out(0.14)), three + 0.9, top - 3.4))
    long = 43.2 / 6
    for i in range(6):                                                       # the screen, held off the wall
        a = 3.6 + i * long
        p.append(part(box(a, a + long - 0.35, 0.7, 0.85), one - 0.6, two + 1.2))
        p.append(part(box(a, a + long - 0.35, 0.65, 0.9), two - 0.2, two + 0.0))
    for a in (1.8, W - 1.8):
        for z in (one, one + F):
            p.append(part(box(a - 0.8, a + 0.8, 0, 0.14), z + 0.45, z + F - 0.4))
    mark = ['####...####',
            '#.##...#.##',
            '#.##...#.##',
            '####...####',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#']
    return {'o': [box(0, W, -D, 0), box(21.4, 32.9, *lane)], 'p': p, 'v': 342, 'g': mark}
