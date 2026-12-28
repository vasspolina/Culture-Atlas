"""Utsukushi-ga-hara Open-Air Museum (1981): the entrance building, a white hall under a red hipped roof with a lookout tower.

The museum is a park on a plateau. This is the building at its gate, with the museum's name over the door, its first gallery, and
the bridge from its upper floor to the sculptures. The six-sided Gallery II that OpenStreetMap still maps at the record's old
point is left out: the museum's site (utsukushi-oam.jp/mp/gallery2kaitai) gives its demolition as 1 September to 3 November 2025.
The children's gallery and the Venus castle, about 160 and 400 m to the west, are not drawn either.
The plan follows OpenStreetMap's outline and the aerial picture of Japan's mapping agency. Photographs on tame2712.seesaa.net,
tabiinfo.net, ppap.kinto-jp.com and ablinker.com show the car park side and the south-west side; the slope side is known from
one distant view. No height is published. Estimated from doors and cars in them: front storey 5 m, eaves 7 m, ridge 10 m,
gallery 7.6 m, tower 14.5 m.
`along` runs north-north-east (32 degrees), along the front; `out` runs east-south-east, away from the car park.
"""

def draw(h):
    s = h.site(32, 36.2307, 138.14035)
    roof = h.part(s.box(2.3, 22.4, -12, 17), 6.8, 10, 3, 'gabled')
    roof[5] = 32                                                                 # its ridge runs away from the front
    p = [
        h.part(s.box(-12.4, 32, -28.6, -7), 0, 5),                               # the front storey, with a terrace on it
        h.part(s.box(32, 38.1, -28.6, -2.4), 0, 3.6),                            # the deck at its north end
        h.part(s.box(-3.8, 31.2, -20.4, -8.4), 5, 7),                            # the upper hall
        h.part(s.box(-5.4, 32.8, -22, -6.8), 6.8, 10, 3, 'hipped'),
        h.part(s.box(3.4, 21.4, -8.4, 16.4), 0, 6.9),                            # the wing behind
        roof,
        h.part(s.box(-14.6, 3.4, -9.3, 11), 0, 5),                               # the flat roofs round the tower
        h.part(s.box(-38.8, 3, 11, 25.2), 0, 7.6),                               # the first gallery
        h.part(s.box(3, 12.6, 16.4, 27), 0, 5.6),
        h.part(s.box(-8.2, -2.6, 3.4, 9), 5, 11),                                # the tower
        h.part(s.box(-9, -1.8, 2.6, 9.8), 10.9, 14.5, 3.4, 'pyramidal'),
        h.part(s.box(-42, -14.6, 3.6, 7.4), 4.3, 5),                             # the bridge to the park
        h.part(s.box(-39.6, -22, -9.2, -3), 0, 2.8),                             # the open shelter beside it
        h.part(s.box(-40.4, -21.2, -10, -2.2), 2.7, 4.6, 1.7, 'hipped'),
    ]
    for a in (-41, -32, -23):
        p.append(h.part(s.box(a, a + .8, 5, 6), 0, 4.3))
    o = [(-12.4, -28.6), (38.1, -28.6), (38.1, -2.4), (32, -2.4), (32, -7), (22.4, -7), (22.4, 17), (12.6, 17), (12.6, 27), (3, 27), (3, 25.2), (-38.8, 25.2), (-38.8, 11), (-14.6, 11), (-14.6, 7.4),
         (-42, 7.4), (-42, 3.6), (-14.6, 3.6), (-14.6, -9.3), (-12.4, -9.3)]
    mark = ['........#..',
            '.......###.',
            '.######.#..',
            '#########..',
            '#.#.#.#.#..',
            '###########',
            '###...#####',
            '###...#####']
    return {'o': [s.ring(o), s.box(-40.4, -21.2, -10, -2.2)], 'p': p, 'v': 95, 'g': mark}
