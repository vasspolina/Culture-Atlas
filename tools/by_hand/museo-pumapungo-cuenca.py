"""Museo Pumapungo, Cuenca, once the museum of the Banco Central: a concrete block with a deep entrance between two bastions.

Position: OpenStreetMap's outline, corrected in its corners from the Esri satellite view (the many-sided bastion at the north-east, the
saw-tooth west side, the lower terraces to the south). Photographs on Wikimedia Commons show the entrance front from the
north and north-west, with the glass set between the concrete fins of the west side. Heights are scaled from people at the door:
right bastion 14 m, left bastion 13 m, the wall over the door 12.5 m; OpenStreetMap says 17 m. The back has been seen only from
above, so the heights of the southern terraces are estimates. The bank tower and the Teatro Pumapungo beside it are other
buildings and are left out. `along` runs east, `out` south.
"""


def draw(h):
    s = h.site(90)
    p = []

    def add(ring, base, top, roof=0, face=None):
        p.append([[ring], base, top, roof, 'skillion' if roof else '', face, 0])

    # out is south, so a point seen at (east, north) is (east, -north).
    en = lambda *q: s.ring([(e, -n) for e, n in q])
    # The two bastions, the wall over the door, and the glass set back under it.
    add(en((6.5, 21.8), (12, 27.4), (18, 25), (19, 10), (6.5, 10)), 0, 13.0)
    add(en((-14, 19.6), (-10.5, 21), (-4.5, 21), (-3, 19), (-3, 10), (-14, 10)), 0, 14.0)
    add(en((-3, 20.4), (6.5, 21.4), (6.5, 17), (-3, 17)), 6.4, 12.5)
    add(en((-3, 17), (6.5, 17), (6.5, 10), (-3, 10)), 0, 11.8)
    add(en((18.4, 17), (21, 17), (21, 13), (18.8, 13)), 0, 3.4)
    # The body behind them.
    add(en((-14, 10), (19, 10), (19.4, 4), (-14, 0.8)), 0, 12.0)
    # The west side: four concrete fins stepping out, dark glass between them.
    for i in range(4):
        x, n = -14.4 - i * 1.25, 14.4 - i * 5.4
        add(en((x - 1.6, n + 0.9), (-12, n + 0.9), (-12, n - 0.2), (x - 1.6, n - 0.2)), 0, 13.0 - i * 0.5)
        add(en((x - 0.2, n - 0.2), (-12, n - 0.2), (-12, n - 4.5), (x - 0.2, n - 4.5)), 0, 11.0 - i * 0.5)
    # South of it: lower roofs, one with rows of small rooflights, and the glazed slope over the middle.
    add(en((-14, 0.8), (1.5, 2), (1.5, -12), (-17, -12), (-17, -6), (-14, -6)), 0, 9.6)
    add(en((9, 3), (20.6, 4), (24.4, -18.6), (1.5, -21), (1.5, -8), (9, -8)), 0, 9.0)
    add(en((1.5, 8), (9, 8.6), (9, -5.4), (1.5, -5.4)), 9.0, 13.2, 3.2, 180)
    add(en((1.5, -5.4), (9, -5.4), (9, -8), (1.5, -8)), 0, 9.6)
    add(en((-20.6, -13), (1.5, -12), (1.5, -21), (-19.6, -24)), 0, 8.4)
    for j in range(3):
        for i in range(6):
            e, n = -18.6 + i * 3.2, -15.2 - j * 2.6 + i * 0.3
            add(en((e, n), (e + 1.6, n), (e + 1.6, n - 1.2), (e, n - 1.2)), 8.4, 9.0)
    outline = [en((-14, 19.6), (-10.5, 21), (6.5, 21.4), (12, 27.4), (18, 25), (18.6, 17), (21, 17), (21, 13), (19, 13), (20.6, 4), (24.4, -18.6), (1.5, -21),
                  (-19.6, -24), (-20.6, -13), (-20, -5), (-16, 14), (-14, 14.4))]
    # Its mark: two bastions, the wall over the dark door, the fins.
    mark = ['.....###...',
            '###..###...',
            '########.#.',
            '########.##',
            '########.##',
            '###..###.##',
            '###..###.##',
            '###..###.##']
    # Seen from the square by the fountain: the front faces north, the fins west.
    return {'o': outline, 'p': p, 'v': 155, 'g': mark}
