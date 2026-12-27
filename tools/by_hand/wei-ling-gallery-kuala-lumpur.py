"""Wei-Ling Gallery, 8 Jalan Scott, Kuala Lumpur: one shophouse in a terrace, rebuilt by the architect Jimmy Lim after a fire
in 2004 (The Star, 2005 and 2010, on the gallery's site): the old front with its covered walk and three tall windows, and
a glass-fronted storey on top of it.

The plot is OpenStreetMap's (6.1 x 33 m; the press gives a little over 19 feet of width). The front is drawn from The Star's
night photograph of September 2005, the only picture of it found: heights are scaled there from the plot's width (walk
3.8 m, old front 8.1, top 12.8). Behind it the roofs' lengths are read on Esri's satellite picture; their heights, and the
low yard at the end, are estimates. The neighbours are left out.
`along` runs 138 degrees, with the street, to the south-east; `out` runs 228 degrees, from the street to the back.
"""


def draw(h):
    s = h.site(137.6, 3.135896, 101.691492)
    p = []
    W = 3.03

    def add(a0, a1, o0, o1, base, top):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # The covered walk: a pier at each side, a slimmer one between, the wall behind it.
    add(-W, W, 0, 2.6, 0, .25)
    for q in (-1, 1):
        add(*sorted((q * W, q * (W - .55))), 0, .55, 0, 3.8)
    add(-1.3, -1, .1, .4, 0, 3.8)
    add(-W, W, 2.6, 12.6, 0, 3.8)
    # The old front: three tall windows between strips of wall, a ledge over them.
    add(-W, W, .3, 12.6, 3.8, 8.1)
    x = -W
    for a in (-1.75, 0, 1.75):
        add(x, a - .55, 0, .3, 3.8, 8.1)
        add(a - .55, a + .55, 0, .3, 7.3, 8.1)
        x = a + .55
    add(x, W, 0, .3, 3.8, 8.1)
    add(-W, W, -.25, .3, 8.0, 8.35)
    # The glass storey: side walls and roof as a frame, the glass set back, a rail across it.
    add(-W + .2, W - .2, .8, 12.6, 8.1, 12.2)
    for q in (-1, 1):
        add(*sorted((q * W, q * (W - .25))), 0, 12.6, 8.1, 12.5)
    add(-W, W, 0, 12.6, 12.2, 12.8)
    add(-W + .25, W - .25, .3, .4, 9.2, 9.35)
    # The house behind, its roof falling to front and back; the yard with its walls.
    add(-W, W, 12.6, 26.5, 0, 9.6)
    for o0, o1, b in ((12.6, 19.5, 47.6), (19.5, 26.5, 227.6)):
        p.append([[s.box(-W, W, o0, o1)], 9.6, 11.6, 2, 'skillion', b, 0])
    add(-W, W, 26.5, 29.5, 0, 3.4)
    for a in (-W, W - .25):
        add(a, a + .25, 29.5, 33, 0, 2.6)
    add(-W, W, 32.75, 33, 0, 2.6)
    # The glass storey, three tall windows, the open walk.
    mark = ['#########',
            '#.......#',
            '#.......#',
            '#########',
            '##.#.#.##',
            '##.#.#.##',
            '##.#.#.##',
            '#########',
            '#..#....#',
            '#..#....#',
            '#..#....#']
    return {'o': [s.box(-W, W, 0, 33)], 'p': p, 'v': 228, 'g': mark}
