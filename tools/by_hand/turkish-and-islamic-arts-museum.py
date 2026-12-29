"""Turkish and Islamic Arts Museum, Istanbul, in the palace of Ibrahim Pasha on the Hippodrome (dated to 1524; museum here
since 1983): the second court of the palace, with the tall striped hall and its roofed balcony over the square, long
domed ranges behind the garden, and a low vaulted front that carries a terrace.

Plan: OpenStreetMap's outline of the palace, cut to the second court; the roofs, domes and chimneys are measured on an
aerial photograph (Esri World Imagery) and moved back for its lean. The hall is drawn from two photographs taken on the square,
the domed ranges from three taken in the court. Heights are estimated: the hall 18.6 m to the eaves, read off a
frontal photograph against its mapped width of 18.3 m; the domed ranges about 10.5 m from people standing below
them; the front range and the tiled block at the north end from the same view, partly behind trees. Left out: the
tiled building beyond along = 36 and the first court with its many domes, which are mapped as the same palace but not
known to be the museum's, and the Defter-i Hakani building on the square.
`along` runs north-east down the square (bearing 34.6), `out` runs south-east, to the Hippodrome; the front is at out = 32.
The origin is the record's pin, which stands in the court, inside the museum.
"""


def draw(h):
    s = h.site(34.6, 41.006278, 28.974556)
    b, part = s.box, h.part
    p = [
        # The great hall, with its low hipped lead roof.
        part(b(-36.6, -18.4, -7, 32), 0, 21.2, 2.6, 'hipped'),
        # The balcony over the square: floor, posts, tent roof.
        part(b(-34.6, -28.6, 32, 34.4), 10.8, 12.4),
        part(b(-35.2, -28.0, 32, 35.0), 16.0, 18.4, 2.2, 'hipped'),
        # The same on the court side.
        part(b(-18.4, -16.2, 24, 30.6), 10.8, 12.4),
        part(b(-18.4, -15.6, 23.4, 31.2), 16.0, 18.4, 2.2, 'hipped'),
        # The long range behind the court, and the one across its north end.
        part(b(-36.6, 34.6, -18.7, -7), 0, 10.5),
        part(b(20.4, 34.6, -7, 14.5), 0, 10.5),
        # The low vaulted front under its tiled roof, the terrace behind it.
        part(b(-18.4, 15, 26.6, 32), 0, 7.2, 1.6, 'gabled'),
        part(b(-18.4, 15, 19.5, 26.6), 0, 5.0),
        # The tiled block at the north end of the front, and the lower piece beside it.
        part(b(14, 25.6, 17.2, 32), 0, 9.6, 2.4, 'hipped'),
        part(b(25.6, 34.6, 14.5, 32), 0, 7.4, 1.4, 'gabled'),
    ]
    for a in (-34.6, -31.8, -29.0):
        p.append(part(b(a, a + 0.4, 34.0, 34.4), 12.4, 16.0))
    for o in (24, 27.1, 30.2):
        p.append(part(b(-16.6, -16.2, o, o + 0.4), 12.4, 16.0))
    # The domes, 5.4 m apart, and the chimneys behind them.
    for i in range(13):
        p.append(part(s.circle(-33.8 + 5.4 * i, -9.8, 2.2, 16), 10.5, 12.3, 1.8, 'dome'))
    for o in (-4.6, 0.4, 5.4):
        for a in (25.8, 31.2):
            p.append(part(s.circle(a, o, 2.2, 16), 10.5, 12.3, 1.8, 'dome'))
    for a in (-36, -31, -20.6, -15.2, -9.8, -4.6, 0.8, 6.0, 16.6, 21.8, 27.0):
        p.append(part(b(a, a + 0.9, -16.4, -15.5), 10.5, 13.4, 0.7, 'pyramidal'))
    outer = s.ring([(-36.6, 32), (-36.6, -18.7), (34.6, -18.7), (34.6, 32)])
    court = s.ring([(-18.4, -7), (20.4, -7), (20.4, 14.5), (25.6, 14.5), (25.6, 17.2), (14, 17.2), (14, 19.5), (-18.4, 19.5)])
    # The tall hall with its tent-roofed balcony, the low arched front running off to the right.
    mark = ['#######....',
            '##.####....',
            '#...###....',
            '.....##....',
            '#.#.###....',
            '#...###....',
            '#######....',
            '###########',
            '###########',
            '##.##.##.##',
            '##.##.##.##']
    return {'o': [outer, court], 'p': p, 'v': 305, 'g': mark}
