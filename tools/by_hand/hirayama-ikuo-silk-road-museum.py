"""Hirayama Ikuo Silk Road Museum, Hokuto (2004): a long bowed hall under one flat roof, above a concrete terrace.

The plan is traced from the aerial picture of Japan's mapping agency; OpenStreetMap's outline has the same shape, 1 to 3 m off.
The agency's lidar ground heights put the road in front at 1040 m and the station side behind at 1044.5 m, so the upper floor,
the wooden deck and the terrace stand 4.5 m above the road (measured from those). The hall's roof at 9.2 m and the lower west
block at 7.4 m are estimated from photographs (museum.or.jp, tanita-hw.co.jp, yamanashi-kankou.jp, artony's blog), which show
the road side, both ends and the deck. The ground is drawn flat at the level of the road, so the deck behind reads as a storey.
`along` runs roughly east (82 degrees), up the road; `out` runs south, to the road.
"""

def draw(h):
    s = h.site(82, 35.879371, 138.359423)
    front = [(-28.5, 34), (-20, 28.6), (-15, 25.6), (-5, 21.5), (2.5, 19.2), (10, 17.6), (18.5, 16.7)]     # the eave on the road
    back = [(18, 5.5), (10, 6), (0, 7.2), (-10, 9), (-20, 11.7), (-30, 15), (-37, 17.5)]                   # the eave on the deck
    p = [
        # The deck and the terrace round the glazed end, a storey above the road.
        h.part(s.ring([(-33, -9.5), (-1.3, -11.2), (-1.3, -5.2), (16, -4.8), (16, 2.5), (26, 3), (25.6, 16.6), (18.5, 17.4), (10, 18.3), (2.5, 19.9), (-5, 22.2),
                       (-12, 25), (-14, 19.5), (-24, 23.5), (-31, 26.4), (-35.6, 17.4), (-32.7, 15.8)]), 0, 4.5),
        h.part(s.ring([(-40.2, -2), (-33, -2.7), (-32.5, 16), (-36.4, 17.3), (-39.5, 7.5)]), 0, 7.4),      # the lower west block
        h.part(s.ring([(-37, 17.5), (-36.2, 17.2), (-27.8, 33.5), (-28.5, 34)]), 0, 8.8),                  # the end wall
        # The upper floor: closed to the west, glass to the east and set further back there.
        h.part(s.ring([(-36.6, 17.8), (-30, 15.6), (-20, 12.3), (-10, 9.6), (-7, 9), (-6, 20.4), (-15.5, 24.2), (-20.6, 27.4), (-28.2, 32.2)]), 4.5, 8.8),
        h.part(s.ring([(-7, 9), (0, 7.8), (10, 6.6), (15.5, 6.3), (15.8, 14.6), (9.6, 15.3), (1.8, 16.9), (-6, 19.2)]), 4.5, 8.8),
        h.part(s.ring(front + back), 8.8, 9.2),                                                            # the roof
    ]
    # The stair from the road to the terrace.
    for i in range(6):
        a = -19 + i * 1.2
        p.append(h.part(s.ring([(a, 25 - i * .5), (a + 1.2, 24.5 - i * .5), (a + 2, 26.6 - i * .5), (a + .8, 27.1 - i * .5)]), 0, round(.65 * (i + 1), 2)))
    o = front + [(25.6, 16.6), (26, 3), (16, 2.5), (16, -4.8), (-1.3, -5.2), (-1.3, -11.2), (-33, -9.5), (-33, -2.7), (-40.2, -2), (-39.5, 7.5), (-36.4, 17.3)]
    mark = ['##.........',
            '#####......',
            '#########..',
            '###########',
            '#####.#.#.#',
            '#####.#.#.#',
            '#.#.#######',
            '#.#.#######']
    return {'o': [s.ring(o)], 'p': p, 'v': 15, 'g': mark}
