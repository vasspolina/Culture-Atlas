"""Mazeh 9, the Berlin-Pasovsky or Twins' House, 7-9 Mazeh Street, Tel Aviv (Joseph Berlin and Richard Pasovsky; one storey
in 1922, raised by two storeys and rooms on the roof in 1925; restored in 2002-2003).

Two mirrored brick blocks joined by a set-back link with a great arch through it. Each block has a street porch: an
arcade below, a columned balcony over it. From three small photographs with a 2003 ynet article (the street front seen
along the street; the middle with the arch before and after the restoration) and satellite imagery (Esri). The whole
twin house is drawn: the city's centre has had both halves since 2021 (Time Out Tel Aviv).
Measured: the footprint (OpenStreetMap; the west block set 2 m further east, where the satellite shows it).
Estimated: the heights (cornice 11.6 m, roof rooms 14.5 m, scaled from the porches), the roof rooms' size, the porches'
depth, and the back, seen only from above. The record's pin stands about 35 m to the northeast, so the frame has its
own origin. `along` runs up Mazeh Street to the east-northeast; `out` runs to the street; the front is at out = 13.
"""


def draw(h):
    s = h.site(76, 32.0675, 34.7728)
    part, box = h.part, s.box
    o0, o1 = .2, 13.0
    blocks = ((-50.3, -37.9), (-27.6, -15.2))
    p = []
    for a0, a1 in blocks:
        m = (a0 + a1) / 2
        p.append(part(box(a0 - .15, a1 + .15, o0 - .15, o1 + .15), 0, 3.9))
        p.append(part(box(a0, a1, o0, o1), 3.9, 11.0))
        p.append(part(box(a0 - .5, a1 + .5, o0 - .5, o1 + .5), 11.0, 11.6))
        p.append(part(box(a0 + 1.7, a1 - 1.7, o0 + 1.0, o1 - 2.6), 11.6, 14.2))
        p.append(part(box(a0 + 1.4, a1 - 1.4, o0 + .7, o1 - 2.3), 14.2, 14.5))
        # the porch: arcade, balcony, columns, entablature
        x0, x1, y = m - 3.2, m + 3.2, o1 + 2.0
        for i in range(5):
            x = x0 + .3 + i * (x1 - x0 - .6) / 4
            p.append(part(box(x - .3, x + .3, y - .6, y), 0, 3.4))
            p.append(part(box(x - .2, x + .2, y - .5, y - .1), 4.9, 7.2))
        p.append(part(box(x0, x1, o1, y), 3.4, 4.2))
        p.append(part(box(x0, x1, y - .15, y), 4.2, 4.9))
        p.append(part(box(x0 - .1, x1 + .1, o1, y + .1), 7.2, 8.1))
    # the link, open below under the arch
    b0, b1, c0, c1 = blocks[0][1], blocks[1][0], 4.8, 8.4
    m = (b0 + b1) / 2
    p.append(part(box(b0, m - 1.9, c0, c1), 0, 4.7))
    p.append(part(box(m + 1.9, b1, c0, c1), 0, 4.7))
    for w, z in ((1.0, 4.2), (1.5, 3.7), (1.75, 3.1)):      # the arch, in steps
        p.append(part(box(m - 1.9, m - w, c0, c1), z, z + .5 if z < 4 else 4.7))
        p.append(part(box(m + w, m + 1.9, c0, c1), z, z + .5 if z < 4 else 4.7))
    p.append(part(box(b0, b1, c0, c1), 4.7, 10.8))
    p.append(part(box(b0, b1, c0 - .3, c1 + .3), 10.8, 11.2))
    (a0, a1), (a2, a3) = blocks
    o = [s.ring([(a0, o0), (a1, o0), (a1, c0), (a2, c0), (a2, o0), (a3, o0), (a3, o1), (a2 + 9.4, o1), (a2 + 9.4, o1 + 2),
                 (a2 + 3, o1 + 2), (a2 + 3, o1), (a2, o1), (a2, c1), (a1, c1), (a1, o1), (a1 - 3, o1), (a1 - 3, o1 + 2),
                 (a0 + 3, o1 + 2), (a0 + 3, o1), (a0, o1)])]
    mark = ['.##.....##.',
            '####...####',
            '###########',
            '####.#.####',
            '#..#####..#',
            '#..##.##..#',
            '####...####',
            '#..#...#..#',
            '#..#...#..#']
    return {'o': o, 'p': p, 'v': 346, 'g': mark}
