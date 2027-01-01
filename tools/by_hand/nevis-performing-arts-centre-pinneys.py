"""Nevis Performing Arts Centre (NEPAC), Pinneys, Nevis: a theatre by IXI Design of Sint Maarten, opened in 2012.

A long block whose roof is one wave along its length: low over the foyer at the east end, up to a hump behind it and
down again to the west end. Over the hump stands the red box of the stage and hall roof. The foyer, at the north-east
corner, is raised on a terrace with steps and has its own canopy under a tall portal of two posts and a beam. From
photographs captioned as the centre (ixidesign.com, the architects' project page; nevispages.com; bajanreporter.com:
the north-east corner, the north side looking east to Nevis Peak, and the south side during the roof repairs) and
OpenStreetMap's outline (way 400330138, named, a ground survey of 2015: 55 m by 29 m). Esri World Imagery has nothing
sharper than zoom 17 here, enough for the place only. No height is published: all are read from the photographs
against the stair to the terrace (about fourteen steps, 2.3 m), doors and the men on the red roof: wave 7 m at the
west end, 12 m at the hump, 9 m at the foyer; red box 15 m; portal 13 m. The red box's place along the block and its
setback are estimates from two oblique views.
The frame is at the record's pin, the block's middle: `along` runs east by south along the block, `out` to the south.
"""

WAVE = [(19, 9.0), (14, 11.0), (8, 12.0), (0, 11.3), (-8, 9.8), (-16, 8.3), (-27.5, 7.0)]


def draw(h):
    s = h.site(97.5)
    N, S = -14.5, 14.5
    p = []
    for (a0, h0), (a1, h1) in zip(WAVE, WAVE[1:]):
        lo, hi = min(h0, h1), max(h0, h1)
        p.append(h.part(s.box(a1, a0, N, S), 0, lo))
        low, high = (a0, a1) if h0 < h1 else (a1, a0)
        p.append(s.slope([(low, N), (low, S)], [(high, N), (high, S)], lo, hi))
    p += [h.part(s.box(-8, 17, -9, 11), 0, 15.0),            # the red box
          h.part(s.box(19, 27.5, N, S), 0, 7.5),             # foyer end
          h.part(s.box(19, 30, -19, -6), 0, 2.3),            # terrace
          h.part(s.box(30, 33, -15, -9), 0, 1.1),            # steps
          h.part(s.box(19, 30, -19, -8), 8.0, 8.5),          # canopy
          h.part(s.box(27.5, 28.4, -17.5, -16.6), 2.3, 13.0),
          h.part(s.box(27.5, 28.4, -11.4, -10.5), 2.3, 13.0),
          h.part(s.box(27.5, 28.4, -17.5, -10.5), 12.2, 13.0)]
    mark = ['...........',
            '....#####..',
            '...######..',
            '..########.',
            '.##########',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    o = [s.ring([(-27.5, N), (19, N), (19, -19), (33, -19), (33, -6), (27.5, -6), (27.5, S), (-27.5, S)])]
    return {'o': o, 'p': p, 'v': 220, 'g': mark}
