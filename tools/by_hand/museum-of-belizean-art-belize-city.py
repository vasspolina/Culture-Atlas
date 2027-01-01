"""Museum of Belizean Art, Belize City: the old Government House of 1814 on Regent Street (for years the House of
Culture), a white weatherboarded mansion of two storeys under one low green hipped roof, with a deep carriage porch
on paired posts under a pediment on its west front; the museum opened in it in April 2024.

The plan is OpenStreetMap's (way 130793104, "House of Culture", tourism=museum), which Esri's aerial picture
agrees with: a block 23.4 m by 25 m, the porch 7 m by 6 m on the west side, and a small raised building of one
storey at the south-west corner. Photographs: gpsmycity.com (captioned Museum of Belizean Art: the porch head-on
with the small building to its right), alluringworld.com and Alamy (captioned Government House or House of
Culture: the west front seen along its length). No height is published. The eaves (8.5 m) are read as two storeys
over a low base against the porch, whose posts and pedestals stand about 3.6 m by the door behind them; the roof
rises about 3.7 m at the slope the photographs show. The small building's 4.5 m eaves are read the same way.
OpenStreetMap also maps a shallow porch in the middle of the south side; no photograph I could tie to that side
shows it, so it is left out.

`along` runs east, `out` runs south, from the middle of the house at 17.48860, -88.18705.
"""


def draw(h):
    s = h.site(90, 17.48860, -88.18705)
    P = h.part
    house = [(-9.3, -14.7), (13.8, -11.2), (10.1, 13.6), (-13.0, 10.1)]
    porch = [(-17.6, -6.3), (-10.8, -5.3), (-11.7, 0.5), (-18.5, -0.5)]
    small = [(-21.3, 15.0), (-20.3, 8.4), (-13.1, 9.5), (-13.8, 16.1)]
    parts = [
        P(s.ring(house), 0, 12.2, 3.7, 'hipped'),
        P(s.ring(porch), 0, 0.5),                       # the porch floor
        P(s.ring(porch), 3.6, 5.6, 1.6, 'gabled'),      # its roof, pediment to the west
        P(s.ring(small), 0, 6.0, 1.5, 'hipped'),
    ]
    for t in (0.04, 0.5, 0.96):                         # the posts down both sides of the porch
        for a, b in ((porch[0], porch[1]), (porch[3], porch[2])):
            x = a[0] + (b[0] - a[0]) * t * 0.9
            y = a[1] + (b[1] - a[1]) * t * 0.9
            parts.append(P(s.box(x, x + 0.4, y - 0.2, y + 0.2), 0.5, 3.6))
    outline = [(-9.3, -14.7), (13.8, -11.2), (10.1, 13.6), (-13.1, 10.1), (-13.8, 16.1), (-21.3, 15.0), (-20.3, 8.4),
               (-12.9, 9.5), (-11.7, 0.5), (-18.5, -0.5), (-17.6, -6.3), (-10.8, -5.3)]
    return {
        'o': [s.ring(outline)],
        'p': parts,
        'v': 98,
        'g': [
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#####.#####',
            '####...####',
            '#.########.',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
