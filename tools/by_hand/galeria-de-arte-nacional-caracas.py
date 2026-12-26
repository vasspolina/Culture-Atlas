"""Galeria de Arte Nacional, Caracas: a long concrete gallery under close-set roof beams, with a metal vault running the whole length of its east side.

By Carlos Gomez de Llarena; begun 1989, opened 2009 (Wikipedia, guiaccs.com). Every position is traced from the Esri satellite
view, on which OpenStreetMap's plot outline sits well. Photographs: guiaccs.com's exterior from the east and its high view from
the south, and interiors there and on Wikimedia Commons that show the vault springing high on columns to the west and low on the
terrace wall to the east. No height is published: the vault's crown, 18 m, is scaled from the length of the south front in the
high view, and the rest from it. `along` runs up the building from south to north, `out` east.
"""
import math


def draw(h):
    s = h.site(12.4, 10.5007, -66.9026)
    p = []

    def add(a0, a1, o0, o1, base, top, roof=0, shape='', face=None):
        p.append([[s.box(a0, a1, o0, o1)], base, top, roof, shape, face, 0])

    # The body, and the two planted terraces stepping down to the east and south.
    add(-60, 63, -20, 7, 0, 10.5)
    add(-66, 75, 7, 27, 0, 5.0)
    add(-61, 77, 7, 23.5, 5.0, 8.4)
    add(-67, -60, -38, 27, 0, 4.6)
    add(63, 76, -23, 7, 0, 5.0)
    # The vault: high on its west columns, curving down to the terrace wall. Strips across it, each at its own height.
    n = 10
    top = []
    for i in range(n):
        c = 6 + 17.5 * (i + 0.5) / n
        t = (c - 12) / (6.4 if c < 12 else 11.8)
        top.append(round(8.6 + 9.4 * math.sqrt(max(0, 1 - t * t)), 1))
    for i in range(n):
        low = min(top[max(0, i - 1):i + 2])
        add(-57, 78, 6 + 17.5 * i / n, 6 + 17.5 * (i + 1) / n, 8.4 if i == n - 1 else round(min(low, top[i]) - 0.5, 1), top[i])
    for i in range(9):
        a = -56 + i * 16.4
        add(a, a + 1.4, 6, 7.4, 8.4, 14.5)
    # The roof beams over the galleries: eighteen, a gap for the court, four more, and the flat end.
    for i in range(18):
        a = -20.5 + i * 4.6
        add(a, a + 3.1, -19.5, 5.5, 10.5, 12.2)
        if i % 2 == 0:
            add(a, a + 3.6, -24, -19.5, 0, 9.6)
    for i in range(4):
        a = -50 + i * 4.2
        add(a, a + 2.8, -19, 5.5, 10.5, 12.2)
    # The court's concrete saucer, and the plant and stores along the west.
    p.append([[s.circle(-28, 0.5, 5)], 10.5, 13.0, 1.4, 'dome', None, 0])
    add(-32, -16, -38, -27, 0, 5.4)
    add(-58, -37, -38, -28, 0, 4.4)
    outline = [s.ring([(-67, -38), (-67, 27), (76, 27), (77, 7), (76, -23), (60, -24.5), (-16, -24), (-16, -38)])]
    # Its mark: the end of the vault, high at one side and curving to the ground at the other, over the terraces.
    mark = ['...####....',
            '..##..###..',
            '..#.....##.',
            '..#......#.',
            '###......##',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # From the plaza on the east, a little from the south.
    return {'o': outline, 'p': p, 'v': 318, 'g': mark}
