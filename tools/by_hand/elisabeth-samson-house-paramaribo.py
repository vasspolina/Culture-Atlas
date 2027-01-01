"""Elisabeth Samson House, Wagenwegstraat 22, Paramaribo: the town house on the corner of Wagenwegstraat and Heerenstraat.

A free-standing white weatherboarded house on a red brick base: two full storeys, five windows wide at the gable ends and
seven down the sides, under one steep roof whose gables hold two more rows of windows. A gabled dormer between two small
ones sits on each roof slope. Brick steps rise to the door in the north-east gable and to the door in the north-west side.

Sources: the outline from OpenStreetMap (way 360600377, named "Huis van Elisabeth Samson"), 13.5 by 18.1 m; Esri's aerial
view for the ridge direction; photographs on the foundation's own site (elisabethsamsonhuis.org), the National Archives of
Suriname page and news pages about the foundation buying the house, all captioned with the house and showing the same
corner building from the north and from the east.
Heights are read from the photographs: the brick base about 1.1 m, two storeys of about 3.6 m give the eaves at 8.4 m; the
gable holds two more window rows and a small light, about 7.2 m, ridge 15.6 m. Dormer sizes are estimates. The south-east slope's
dormers are taken to match the north-west ones (one photograph shows a dormer there).

`along` runs south-east with the entrance gable (bearing 123), `out` runs south-west down the length of the house; the
origin is the pin.
"""


def draw(h):
    s = h.site(123)
    part, box = h.part, s.box
    A0, A1, O0, O1 = -5.4, 8.1, -8.5, 9.6
    mid, om = (A0 + A1) / 2, (O0 + O1) / 2
    BASE, EAVE, RIDGE = 1.1, 8.4, 15.6
    p = [
        part(box(A0 - 0.15, A1 + 0.15, O0 - 0.15, O1 + 0.15), 0, BASE),
        part(box(A0, A1, O0, O1), BASE, EAVE),
        part(box(A0 - 0.3, A1 + 0.3, O0, O1), EAVE, RIDGE, RIDGE - EAVE, 'gabled'),
    ]
    rise = (RIDGE - EAVE) / (mid - A0)
    for a0, d in ((A0, 1), (A1, -1)):
        f = a0 + d * 0.7                     # the dormer fronts stand just back from the wall
        lo = EAVE + rise * 0.7
        # The middle dormer, gabled towards the street.
        a, b = sorted((f, f + d * 4.2))
        p.append(part(box(a, b, om - 1.5, om + 1.5), lo, lo + 2.6))
        p.append(part(box(a, b, om - 1.8, om + 1.8), lo + 2.6, lo + 3.9, 1.3, 'gabled'))
        # The small ones either side of it.
        a, b = sorted((f + d * 0.3, f + d * 2.0))
        for o in (om - 4.6, om + 4.6):
            p.append(part(box(a, b, o - 1.3, o + 1.3), lo + 0.3, lo + 1.7))
    # Brick steps: to the door in the north-east gable and to the door in the north-west side.
    p.append(part(box(mid - 2.2, mid + 2.2, O0 - 1.6, O0), 0, BASE))
    p.append(part(box(mid - 3.6, mid + 3.6, O0 - 1.6, O0 - 0.5), 0, BASE / 2))
    p.append(part(box(A0 - 1.5, A0, om - 1.5, om + 1.5), 0, BASE))
    p.append(part(box(A0 - 1.5, A0 - 0.5, om - 2.8, om + 2.8), 0, BASE / 2))
    mark = ['.....#.....',
            '....###....',
            '...##.##...',
            '..###.###..',
            '.##.#.#.##.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.####.####.',
            '###########']
    return {'o': [box(A0, A1, O0, O1)], 'p': p, 'v': 175, 'g': mark}
