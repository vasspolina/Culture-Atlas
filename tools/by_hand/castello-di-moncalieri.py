"""Castello di Moncalieri: the brick castle of the Savoy above the town, a long front between two square blocks.

Two round towers of the later fifteenth century stand out of the middle of the south front. The rest took its shape in the
seventeenth century under Amedeo di Castellamonte: a square block at each end, two long wings running back round a
courtyard open to the garden, each ending in another block, and low service ranges outside them (Italian Ministry of
Culture's catalogue, found through a search).

Measured: the plan from OpenStreetMap; the middle of the front and the two towers from the cadastral plan in Piedmont's open
regional map (BDTRE), moved about 3 m to sit on OpenStreetMap's outline; the 8 m of the east service range from the same.
That map gives no height for the castle itself. Its eaves, about 19.5 m, are worked out from the shadow in the courtyard on
Esri's satellite image of 6 October 2025, with the sun's height that day. Estimated from photographs against that and the
towers' width: the towers at 31 m, the corner blocks at 25 m to the eaves, every roof slope, the west service range.
Seen: the south front from below, an air photograph from the south-west (both Wikimedia Commons), the satellite image. The
ground drops away to the south and west, so the real walls go some metres further down there, onto an arcaded terrace.

`along` runs along the south front to the east-south-east; `out` runs out of it to the south-south-west.
"""


def draw(h):
    s = h.site(113)
    part = h.part
    p = [
        # The south range, its middle brought forward between the towers.
        part(s.box(-32, 76, -22.7, 0.6), 0, 23.6, 4.1, 'gabled'),
        part(s.box(4.8, 36.6, 0.6, 4.2), 0, 19.2),
        # The four square blocks under hipped roofs.
        part(s.box(-49.4, -30.4, -18.8, 6.1), 0, 29.5, 4.6, 'hipped'),
        part(s.box(74.4, 95.5, -24.5, 7.8), 0, 29.5, 4.6, 'hipped'),
        part(s.box(-51.2, -31.9, -148.5, -123), 0, 29, 4.6, 'hipped'),
        part(s.box(73.9, 94.4, -149.4, -123.3), 0, 29, 4.6, 'hipped'),
        # The two wings along the courtyard.
        part(s.ring([(-44.4, -123), (-32.8, -123), (-32.2, -22), (-43.4, -18.8)]), 0, 22.4, 2.9, 'gabled'),
        part(s.ring([(74, -123.3), (85.3, -123.3), (86.2, -24), (74.9, -22.5)]), 0, 22.4, 2.9, 'gabled'),
        # The outer service ranges, and the low buildings that close their yards to the north.
        part(s.box(-100, -88.2, -138.4, -19), 0, 10.5, 2.7, 'gabled'),
        part(s.box(-108.9, -100, -89.1, -68), 0, 10.5, 2.4, 'hipped'),
        part(s.box(-88.5, -84.2, -31, -5.7), 0, 6),
        part(s.box(-88.6, -51.2, -145.8, -135.5), 0, 4.5),
        part(s.ring([(119.4, -146.3), (127.5, -146.4), (128.4, -40.2), (120.4, -40.1)]), 0, 9.2, 2.4, 'gabled'),
        part(s.box(94.4, 119.4, -146.3, -136.3), 0, 5.5, 1.5, 'gabled'),
    ]
    # The round towers: shaft, the wider top storey on its corbels, a very flat cone.
    for a in (5, 36.4):
        p.append(part(s.circle(a, 4.4, 3.5, 24), 0, 26))
        p.append(part(s.circle(a, 4.4, 3.7, 24), 26, 30))
        p.append(part(s.circle(a, 4.4, 4.1, 24), 30, 31.2, 0.9, 'cone'))

    outline = s.ring([(-49.4, 6.1), (-30.4, 6.1), (-30.4, 0.6), (1.5, 0.6), (1.5, 7), (8.5, 7), (8.5, 4.2), (33, 4.2), (33, 7), (40, 7),
                      (40, 0.6), (74.4, 0.6), (74.4, 7.8), (95.5, 7.8), (95.5, -24.5), (86.2, -24.5), (85.3, -123.3), (94.4, -123.3),
                      (94.4, -149.4), (73.9, -149.4), (74.9, -22.7), (-32.2, -22.7), (-32.8, -123), (-31.9, -123), (-31.9, -148.5),
                      (-51.2, -148.5), (-51.2, -123), (-44.4, -123), (-43.4, -18.8), (-49.4, -18.8)])
    west = s.ring([(-100, -138.4), (-88.6, -138.4), (-88.6, -145.8), (-51.2, -145.8), (-51.2, -135.5), (-88.2, -135.5), (-88.2, -31), (-84.2, -31),
                   (-84.2, -5.7), (-88.5, -5.7), (-88.5, -19), (-100, -19), (-100, -68), (-108.9, -68), (-108.9, -89.1), (-100, -89.1)])
    east = s.ring([(94.4, -146.3), (127.5, -146.4), (128.4, -40.2), (120.4, -40.1), (119.4, -136.3), (94.4, -136.3)])
    # Its mark: the long front, two round towers in the middle, a block at each end.
    mark = ['...#...#...',
            '..###.###..',
            '..###.###..',
            '##.#...#.##',
            '###########',
            '#.#######.#',
            '###.#.#.###',
            '#.#######.#',
            '###.###.###',
            '#.###.###.#']
    # From the gardens below, up at the south front.
    return {'o': [outline, west, east], 'p': p, 'v': 23, 'g': mark}
