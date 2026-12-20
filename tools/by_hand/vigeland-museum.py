"""Vigeland Museum (Vigelandmuseet), Nobels gate 32, Oslo (Lorentz Harboe Ree with Carl Emil Buch, 1921-1929;
built as Gustav Vigeland's studio and home, a museum since 1947).

From OpenStreetMap (way 30176633, "Vigelandmuseet", and its building:parts 911837527-911837539), the Norwegian
Wikipedia article and two photographs of the entrance front (Wikimedia Commons "Vigelandsmuseet.JPG" and
"VIGELANDMUSEET_Foto_UnniIrmelinKvam-Vigelandmuseet.jpg"). A square of red-brick, one-storey wings lit by skylights
round a colonnaded courtyard with a fountain; on the east front, the entrance side, a two-storey centre block with
three arched doors, and on its axis the copper-clad tower that holds Vigeland's urn, with a balustrade and a small
lantern under a low pyramid. The footprint and the wing heights (9.5 to 11 m) are OpenStreetMap's and match the
photographs; the centre block's 13 m is mapped and agrees with the photographs. The tower is redrawn: body from the
roof to about 18 m, a projecting balustrade, a lantern to about 21.6 m and its cap to 22.6 m, estimated from the
photographs against the 13 m block (OpenStreetMap gives 12-18 m and 18-22 m). Positions are in metres east and north
of the pin; the tower's frame `t` has `along` running north up the east front (bearing 14.9) and `out` running east,
out of the front.
"""

# OpenStreetMap's parts, rings in metres east/north of the pin: (ring, top, roof, shape)
PARTS = [
    ([(-9.3, 18.2), (-7.5, 17.8), (-8.2, 15.3), (-14.7, -9.2), (-15.5, -12.3), (-17.3, -11.8)], 9, 0, ''),
    ([(16.8, 11.3), (20.2, 10.4), (12.2, -19.6), (8.8, -18.7), (9.6, -15.7), (16.1, 8.8)], 9, 0, ''),
    ([(-14.7, -9.2), (9.6, -15.7), (8.8, -18.7), (-15.5, -12.3)], 6, 1, 'skillion'),
    ([(16.8, 11.3), (16.1, 8.8), (-8.2, 15.3), (-7.5, 17.8)], 6, 1, 'skillion'),
    ([(-22.4, -30.9), (-20.9, -25.3), (8.6, -33.1), (7.1, -38.8)], 6, 3, 'skillion'),
    ([(-17.3, -11.8), (-15.5, -12.3), (8.8, -18.7), (12.2, -19.6), (8.6, -33.1), (-20.9, -25.3)], 10, 1, 'skillion'),
    ([(-4.6, 35.8), (24.9, 28.0), (20.2, 10.4), (16.8, 11.3), (-7.5, 17.8), (-9.3, 18.2)], 10, 1, 'hipped'),
    ([(-22.4, 19.1), (-20.4, 18.5), (-8.2, 15.3), (-14.7, -9.2), (-28.9, -5.4)], 11, 1, 'hipped'),
    ([(28.9, 5.4), (22.4, -19.1), (21.0, -18.7), (9.6, -15.7), (16.1, 8.8)], 13, 1, 'hipped'),
    ([(-14.6, 40.5), (-4.1, 37.7), (-4.6, 35.8), (-9.3, 18.2), (-17.3, -11.8), (-20.9, -25.3), (-22.4, -30.9),
      (-32.8, -28.2)], 9.8, 0.8, 'hipped'),
    ([(33.4, 27.8), (27.5, 5.8), (21.0, -18.7), (15.1, -40.9), (7.1, -38.8), (8.6, -33.1), (12.2, -19.6), (24.9, 28.0),
      (25.4, 29.9)], 9.5, 0.5, 'hipped'),
]
OUTLINE = [(-14.6, 40.5), (-20.4, 18.5), (-22.4, 19.1), (-28.9, -5.4), (-26.9, -6.0), (-32.8, -28.2), (-22.4, -30.9),
           (7.1, -38.8), (15.1, -40.9), (21.0, -18.7), (22.4, -19.1), (28.9, 5.4), (27.5, 5.8), (33.4, 27.8),
           (25.4, 29.9), (24.9, 28.0), (-4.6, 35.8), (-4.1, 37.7)]


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):
        r = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in pts]
        return r + [r[0]]

    p = [part(ring(r), 0, top, roof, shape) for r, top, roof, shape in PARTS]
    # The tower on the centre block's axis, square to the front.
    ta, to = s.at(-5.25, 18.8)[1], s.at(-5.25, 18.8)[0]
    t = h.site(14.9, ta, to)
    p.append(part(t.box(-2.5, 2.5, -2.5, 2.5), 12.0, 17.6))       # copper-clad body
    p.append(part(t.box(-2.9, 2.9, -2.9, 2.9), 17.6, 18.6))       # cornice and balustrade
    p.append(part(t.box(-1.6, 1.6, -1.6, 1.6), 18.6, 21.6))       # lantern with the clock faces
    p.append(part(t.box(-1.8, 1.8, -1.8, 1.8), 21.6, 22.6, 1.0, 'pyramidal'))
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '....###....',
            '....###....',
            '..#######..',
            '..#######..',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '###########']
    # The entrance front faces east-southeast onto the lawn: the camera looks west-northwest at it.
    return {'o': [ring(OUTLINE)], 'p': p, 'v': 285, 'g': mark}
