"""Centre culturel franco-bissau-guinéen, Praça Che Guevara, Bissau: two plain bars and the glazed slot between them.

Two long flat-roofed bars, 48 m deep, stand side by side with a roof-lit hall between; towards the square each bar ends
in a tall blank wall, the name on the left one, and the slot between them is glazed behind two posts under a metal roof
that tilts up and forward. From photographs with the name on the wall (Africa Press 2024, Alamy, Getty, Wikitravel's
older view of the corner with the long street side) and Esri's satellite pictures. OpenStreetMap maps no building on
the plot, so the plan is measured on the satellite picture, good to about 2 m: 48 by 24 m. Heights read from the
photographs against people standing at the wall: the two front walls about 9 m, the bars behind them about 7.5 m (the
street side meets the front wall at five sixths of its height), the tip of the tilted roof about 10.5 m. The back
(north-east) end has not been seen and is drawn plain.
`along` runs north-east, from the square into the plot; `out` runs south-east. The front is the end at along = -24.
"""


def draw(h):
    s = h.site(54)
    p = [h.part(s.box(-23.5, 24, -10, -1.8), 0, 7.5),        # the bar along the street
         h.part(s.box(-23.5, 24, 4.7, 14), 0, 7.5),          # the bar on the other side
         h.part(s.box(-21, 24, -1.8, 4.7), 0, 8),              # the hall between them, glazed towards the square
         h.part(s.box(-24, -23.5, -10, -1.8), 0, 9),       # the front wall with the name
         h.part(s.box(-24, -23.5, 4.7, 14), 0, 9),         # the front wall on the right
         h.part(s.box(-23.8, -23.4, -0.3, 0.1), 0, 9),      # two posts in the slot
         h.part(s.box(-23.8, -23.4, 2.8, 3.2), 0, 9),
         # the metal roof over the slot, rising towards the square
         s.slope(((-15, -2.8), (-15, 5.7)), ((-26, -2.8), (-26, 5.7)), 9, 10.5)]
    mark = ['....###....',
            '...#####...',
            '####...####',
            '####.#.####',
            '####.#.####',
            '####.#.####',
            '####.#.####',
            '####.#.####',
            '####...####']
    return {'o': [s.box(-24, 24, -10, 14)], 'p': p, 'v': 54, 'g': mark}
