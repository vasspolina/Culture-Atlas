"""Modulightor Building, 246 East 58th Street, New York (Paul Rudolph, 1989-93; the fifth and sixth floors were added
to Rudolph's design in 2010-16, after his death). Home of the Paul Rudolph Institute for Modern Architecture.

A narrow mid-block building on one row-house lot, six storeys above the street with a roof deck. The street front is
a white grid of interlocking I-beam rectangles, glass and concrete panels, and it rises past the neighbours to a glass
elevator foyer on the roof, framed on its east side by an open rectangle of white beams. Behind the six-storey block the
lowest two storeys run the full lot depth; the third floor has a deck on top of them (Wikipedia, LPC).

Sources: OpenStreetMap way 265430683 (246 East 58th Street, height 13.8 m, which dates from before the 2016 floors), a
clean rectangle 5.6 m by 30.4 m that matches the published lot (20 ft by 100 ft); its outline is kept. Photograph
seen: Wikimedia Commons "Modulightor Building 2024" (the street front from the east, with 248 and 242-244 beside it).
Published: six storeys plus roof deck, the 20 by 100 ft lot, the 3 ft deep front, a two-storey rear spanning the lot.
Estimated: all heights. The photograph shows the main roof well above the five-storey 244 (mapped 20.8 m), so the
block is drawn to 24 m, the roof foyer to 27 m and the open beam frame to 30 m. The depth of the six-storey block
(17 m from the street) and the rear wing's height (8 m) are estimates; the rear was not seen.

Frame: h.site(119) at the front west corner of the lot: `along` runs east-south-east along 58th Street, `out` runs
south-south-west into the lot, in metres. The front faces north-north-east, so the camera looks along 209.
"""

LAT, LON = 40.760104, -73.9653227
W, D = 5.56, 30.4       # lot frontage and depth from the mapped outline
BLOCK = 17.0            # depth of the six-storey block (estimate)


def draw(h):
    s = h.site(119, LAT, LON)
    P = h.part
    p = [
        P(s.box(0, W, 0, BLOCK), 0, 24),              # six-storey block behind the I-beam front
        P(s.box(0, W, BLOCK, D), 0, 8),               # two-storey rear over the full lot, deck on top
        P(s.box(0.6, W - 0.3, 0.2, 4.2), 24, 27),     # glass elevator foyer at the front of the roof
        P(s.box(2.4, 3.4, 7.0, 10.0), 24, 26.5),      # stair head to the roof deck (estimate)
        # open frame of white beams rising over the foyer at the east side of the front
        P(s.box(W - 0.3, W, 0, 0.3), 24, 30),
        P(s.box(W - 2.6, W - 2.3, 0, 0.3), 24, 30),
        P(s.box(W - 2.6, W, 0, 0.3), 29.7, 30),
        P(s.box(W - 0.3, W, 0, 3.0), 29.7, 30),
        P(s.box(W - 0.3, W, 2.7, 3.0), 24, 30),
    ]
    o = s.box(0, W, 0, D)
    mark = [
        '...######..',
        '...#....#..',
        '.#######.#.',
        '.#.#..#..#.',
        '.#########.',
        '.#..#.#..#.',
        '.#########.',
        '.#.#...#.#.',
        '.#########.',
        '.#..#..#.#.',
        '.#########.',
    ]
    return {'o': [o], 'p': p, 'v': 209, 'g': mark}
