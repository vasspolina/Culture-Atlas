"""Kolkata Centre for Creativity, 777 Anandapur, off the EM Bypass (Pinakin Patel, opened November 2018).

From the photograph of the street front in art&deal's report of June 2020 (a PDF on the Emami Group's site: a grey ribbed slab,
two storeys of deep red louvres round the entrance bay, a strip of windows, and above it a wall of open windows that
screens the roof terrace) and Esri's aerial picture (the terrace, its glazed garden room, the service strips at both
ends). The plan is OpenStreetMap's outline, 48.2 by 20.1 m. Forbes India gives five storeys; no height is published. The
photograph's perspective gives between 31 and 35 m for the front's top: 32 m is used here, an estimate, and every level is read off the photograph
in proportion to it. `along` runs east with the front (bearing 100) from its west corner; `out` runs south to the
street, the front at out = 0.
"""


def draw(h):
    s = h.site(100, 22.5218615 - 0.5 / 111320, 88.4008708 - 22.8 / 102830)
    part = h.part
    L, D = 48.2, 20.1
    p = []

    def box(a0, a1, o0, o1, lo, hi):
        p.append(part(s.box(a0, a1, o0, o1), lo, hi))

    # The body up to the terrace, with the entrance bay set back behind its frame.
    box(0, 16.8, -D, 0, 0, 27)
    box(26.6, L, -D, 0, 0, 27)
    box(16.8, 26.6, -D, -2, 0, 16.7)
    box(16.8, 26.6, -D, 0, 16.7, 27)
    for a in (18.7, 24.0):
        box(a, a + 1.1, -2, 0.1, 0, 16.7)
    box(16.8, 26.6, -1.4, 0.1, 10.7, 11.7)
    # The entrance canopy.
    box(10.3, 28.4, 0, 3.6, 5.2, 5.6)
    # The red louvres: ten deep ribs either side of the entrance bay, the top and bottom ones right across.
    for k in range(10):
        z = round(5.8 + 1.12 * k, 2)
        if k in (0, 9):
            box(0, L, 0, 0.8, z, z + 0.75)
        else:
            box(0, 16.8, 0, 0.8, z, z + 0.75)
            box(26.6, L, 0, 0.8, z, z + 0.75)
    # The screen before the roof terrace: six open windows in a thin wall, solid at both ends.
    x0, x1 = 7.8, 41.1
    box(0, x0, -0.9, 0, 27, 32)
    box(x1, L, -0.9, 0, 27, 32)
    box(x0, x1, -0.9, 0, 27, 27.7)
    box(x0, x1, -0.9, 0, 30.4, 32)
    w = (x1 - x0) / 6
    for k in range(1, 6):
        box(x0 + w * k - 0.6, x0 + w * k + 0.6, -0.9, 0, 27.7, 30.4)
    # On the roof: the service strips at both ends, the glazed garden room, the parapet at the back.
    box(0, 6.2, -D, -0.9, 27, 30.2)
    box(41, L, -D, -0.9, 27, 30.4)
    box(14, 26, -15, -5, 27, 30)
    box(6.2, 41, -D, -D + 0.4, 27, 28.4)
    # The small balcony high on the east end.
    box(L, L + 1.8, -17, -12, 19.8, 21.6)
    # Its mark: the open windows along the top, the louvres, the door between them.
    mark = ['###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '...........',
            '####.#.####',
            '...........',
            '####.#.####',
            '...........',
            '####.#.####',
            '####.#.####']
    # Seen from the street, as in the photograph: the camera looks a little west of north.
    return {'o': [s.box(0, L, -D, 0)], 'p': p, 'v': 345, 'g': mark}
