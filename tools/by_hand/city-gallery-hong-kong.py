"""City Gallery, Edinburgh Place, Hong Kong: the Planning Department's exhibition building beside City Hall.

A narrow five-storey block along the road: a stone stair tower at the west end, a long glazed box of two storeys hung over
an open ground floor with columns, and a raised metal roof. From photographs on Wikimedia Commons (the west end and road
front from Edinburgh Place, and the whole block from above from the north) and Esri's satellite picture. The outline and
the height of 19.6 m, given here to the tower, are OpenStreetMap's; the other levels are scaled from it on the photograph
of the west end. City Hall's covered walk, which meets the tower, and the plant on the roof are left out.
`along` runs east-south-east with the road (106 degrees), `out` runs south; the road front is at out = -9.
"""


def draw(h):
    s = h.site(106, 22.2826, 114.1621)
    p = [
        # The stair tower, and the west wall behind it.
        h.part(s.box(-14, -9, -7.2, 4.1), 0, 19.6),
        h.part(s.box(-10.4, -9, 4.1, 8.3), 0, 17.4),
        # The ground and first floors, set back behind the columns, with the solid east end.
        h.part(s.box(-9, 32, -4.6, 8.3), 0, 11),
        h.part(s.box(24, 32, -7.7, -4.6), 0, 7),
        # The first-floor terrace along the road.
        h.part(s.box(-9, 32, -8.6, -4.6), 7, 7.8),
        # The glazed box of the upper floors, hung out over the front.
        h.part(s.box(-9, 32, -9.2, 8.3), 11, 17.4),
        # The raised roof over its west part.
        h.part(s.box(-6, 19, -7, 6), 17.4, 18.8),
    ]
    for a in (-3, 4, 11, 18):
        p.append(h.part(s.circle(a, -7.6, 0.4, 12), 0, 7))
    o = s.ring([(-14, -7.7), (32, -7.7), (32, 8.3), (-10.4, 8.3), (-10.4, 4.1), (-14, 4.1)])
    mark = ['.........##',
            '.........##',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '.........##',
            '###########',
            '##..#..#.##',
            '##..#..#.##']
    return {'o': [o], 'p': p, 'v': 165, 'g': mark}
