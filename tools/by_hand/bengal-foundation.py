"""Bengal Foundation: its headquarters, Bengal Shilpalay (the former Bengal Gallery of Fine Arts, opened 2000),
House 42, Road 27 old / Road 16 new, Dhanmondi, Dhaka, as rebuilt to the design of Jubair Hasan Architects (the
architects' page gives 2012 and a plot of 924 square metres; the galleries reopened in April 2019).

The record is an organisation; its address, House 42 Road 16, is this building. It is a stack of raw concrete floors behind
a garden of trees: two gallery storeys, a closed concrete box standing out over the garden at the east, two open
floors with parapets, a glazed floor, a roof terrace with a smaller top floor at the back, and a tall stair tower at
the west, joined to the floors by open landings.

Sources: OpenStreetMap way 298806119 (House 42, Road 16; 24 by 21.5 m) for place and outline. Photographs on the architects'
page (jhasanarchitects.com, "Bengal Shilpalaya"): a drone picture from the south-west, the street front from Road 16, the
garden, the roof terrace. The Esri picture leans: what an earlier drawing took for three roof lanterns are the parapets
of the floors, one above the other. Nothing is published on height. Counted and scaled from the photographs: floors 3.3 m
apart, the terrace 1 to 1.5 storeys above the roof of the six-storey Concord Royal Court next door, and seven storey heights
above the street by the street photograph; so the terrace at 22.7 m and the tower at 31 m, both within about 2 m. Plan
positions within the outline are read from the drone picture against the 24 m width, within about 1 m. The back is not
seen in any photograph and is drawn plain.

Frame: h.site(240) at the plot outline's east corner: `along` runs west-southwest along the Road 16 front, `out` runs
north-northwest, away from the road.
"""


def draw(h):
    s = h.site(240, 23.7533431, 90.3700446)
    part = h.part
    a0, a1, front, back = 0.5, 19.0, 4.0, 21.5
    p = [
        part(s.box(a0, a1, front + 0.3, back), 0, 12.8),         # the gallery storeys
        part(s.box(a0, 11.5, 0.5, front + 0.3), 9.4, 14.0),      # the closed box over the garden
        part(s.box(a0, a1, front, back), 12.8, 14.0),            # first open floor: slab and parapet
        part(s.box(a0 + 1.5, a1 - 1.5, front + 2.5, back), 14.0, 16.1),
        part(s.box(a0, a1, front, back), 16.1, 17.3),            # second open floor
        part(s.box(a0 + 1.5, a1 - 1.5, front + 2.5, back), 17.3, 19.4),
        part(s.box(a0, a1, front, back), 19.4, 20.6),            # the glazed floor
        part(s.box(a0 + 0.3, a1 - 0.3, front + 0.3, back), 20.6, 22.3),
        part(s.box(a0, a1, front, back), 22.3, 22.7),            # the roof terrace
        part(s.box(a0, a1, front, front + 0.4), 22.7, 23.9),     # and its parapets
        part(s.box(a0, a0 + 0.4, front, 14.0), 22.7, 23.9),
        part(s.box(a1 - 0.4, a1, front, 8.5), 22.7, 23.9),
        part(s.box(a0, 12.0, 14.0, back), 22.7, 26.8),           # the top floor at the back
        part(s.box(12.0, a1, 13.0, back), 22.7, 26.3),
        part(s.box(12.0, a1, 8.5, 13.0), 25.9, 26.3),            # its roof, out over the terrace
        part(s.box(a1 - 0.4, a1, 8.5, 13.0), 22.7, 25.9),
        # the stair tower: its outer wall, the landings set back beside it, and the closed head over both
        part(s.box(22.3, 23.7, 13.0, 19.5), 0, 25.9),
        part(s.box(a1, 22.3, 15.5, 19.5), 0, 25.9),
        part(s.box(15.5, 23.7, 13.0, 19.5), 25.9, 31.0),
    ]
    for z in (12.8, 16.1, 19.4, 22.7):                           # the landings' parapets
        p.append(part(s.box(a1, 22.3, 13.2, 15.5), z - 0.4, z + 0.8))
    # Its mark: the stacked floors, the tower at the left and the box standing out at the right.
    mark = ['###........',
            '###..######',
            '#.#########',
            '###.......#',
            '#.#########',
            '###........',
            '#.#########',
            '###........',
            '#.#########',
            '###...#####',
            '###.###....']
    # Seen from the south-west, over Road 16, as in the drone picture.
    return {'o': [s.box(0, 24.0, 0, 21.5)], 'p': p, 'v': 15, 'g': mark}
