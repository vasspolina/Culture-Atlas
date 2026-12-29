"""Urasoe Art Museum, Nakama, Urasoe, Okinawa (Uchii Shozo's office with Kamimori, 1989).

Eight-sided pavilions, each under two tiers of grey copper roof with a small domed lantern on top, set in two clusters round a
court with a tall eight-sided watch tower; the eastern pavilions stand on columns. The designers, the date and the
twelve photographs used (the park side, the north-west, the court and the view from the tower) are the Agency for Cultural
Affairs' survey, okinawa/027 on bunka.go.jp. The place and width of every pavilion are read off Esri's satellite picture
and agree with OpenStreetMap's outline. No height is published: 17.5 m for a pavilion and 24 m for the tower are judged from
their widths in the photographs. The flat south block is seen only from above. The covered walks are left out.
`along` runs east, `out` runs south.
"""
import math


def draw(h):
    s = h.site(90, 26.249917, 127.719472)
    p = []

    def add(ring, base, top, roof=0, shape=''):
        p.append(h.part(ring, base, top, roof, shape))

    def octagon(a, o, r):
        return s.ring([(a + r * math.cos(math.radians(22.5 + 45 * i)), o + r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)])

    def pavilion(a, o, r, eave, columns=False):
        if columns:
            for i in range(0, 8, 2):
                x, y = a + (r - 1) * math.cos(math.radians(22.5 + 45 * i)), o + (r - 1) * math.sin(math.radians(22.5 + 45 * i))
                add(s.box(x - 0.45, x + 0.45, y - 0.45, y + 0.45), 0, 4.4)
        add(octagon(a, o, r - 0.5), 4.4 if columns else 0, eave)
        add(octagon(a, o, r + 0.3), eave, eave + 3.8, 3.6, 'pyramidal')            # the lower roof
        add(octagon(a, o, r * 0.46), eave, eave + 3.5)                            # the band of windows
        add(octagon(a, o, r * 0.54), eave + 3.5, eave + 6.2, 2.6, 'pyramidal')    # the upper roof
        add(octagon(a, o, r * 0.19), eave + 3.5, eave + 7.3, 0.7, 'dome')         # the lantern

    # The western cluster, on the ground, and the flat roofs that join it.
    for a, o, r in ((-1.5, -54.5, 6.2), (3.2, -45, 6.5), (-7.9, -40.4, 6.2), (-3.3, -29, 6.5)):
        pavilion(a, o, r, 10.2)
    add(s.ring([(-8.5, -25), (3.2, -27), (7, -18), (3, -12), (-3, -12)]), 0, 8.4)
    add(s.box(8, 15, -42.5, -37.5), 0, 6.5)
    # The eastern cluster, on columns.
    for a, o in ((20.2, -46.8), (33.0, -45.6), (18.7, -34.6), (31.4, -33)):
        pavilion(a, o, 6.2, 10.2, True)
    # The hall, larger and higher.
    pavilion(11.5, -11.3, 8.5, 13.6)
    # The flat south block with the low octagon on its roof.
    add(s.ring([(-7.4, -4), (15, -1.6), (17, 5), (9.8, 24.4), (-9, 20), (-13.5, 15)]), 0, 9.0)
    add(octagon(4.4, 5.8, 7.4), 9.0, 11.0)
    # The gabled wing by the court.
    add(s.box(27, 35, -20.4, -6.2), 0, 8.6, 2.6, 'gabled')
    # The watch tower: shaft, open look-out, dome and lantern.
    add(octagon(24.8, -23.4, 2.9), 0, 19.0)
    add(octagon(24.8, -23.4, 2.5), 19.0, 20.6)
    add(octagon(24.8, -23.4, 3.5), 20.6, 21.0)
    add(s.circle(24.8, -23.4, 2.7, 20), 21.0, 23.2, 2.2, 'dome')
    add(s.circle(24.8, -23.4, 0.7, 10), 23.0, 24.0)
    o = [s.ring([(-7, -60), (3, -60), (9.7, -49), (9.7, -42.5), (13.8, -42.5), (13.8, -51), (37.6, -51), (37.6, -26.5), (28, -26.5),
                 (28, -20.4), (35, -20.4), (35, -6.2), (27, -6.2), (24, -20), (20, -13), (19, -5), (17, 5), (9.8, 24.4), (-9, 20),
                 (-13.5, 15), (-3, -12), (-10, -27), (-14, -42), (-8, -47)])]
    mark = ['..#........',
            '.###.......',
            '.###..#....',
            '..#..###...',
            '..#...#...#',
            '..#.#####.#',
            '..#..###.##',
            '..#.#######',
            '..#.#######',
            '..#..#.#..#',
            '..#..#.#..#']
    # Seen from the park to the east, where the raised pavilions and the tower stand together.
    return {'o': o, 'p': p, 'v': 280, 'g': mark}
