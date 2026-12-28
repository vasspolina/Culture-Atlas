"""The Hokkaido Museum of Modern Art: two great stepped roofs that fall away to east and west, and a glazed box between them.

Opened in July 1977 (the record's source); designed by Minoru Ota with a consortium of Hokkaido practices (artscape).
Plan traced on the aerial of Japan's mapping agency, about 2 m south-east of OpenStreetMap's outline. The city's 3D model
(Project PLATEAU, 2020) gives one flat height and a highest point of 19.3 m: that is taken for the tips of the roof beams. The
square-on photograph of the front, scaled to the 29 m width of the box, gives its top 12.7 m and its underside 4.4 m; two
oblique photographs give the roofs a slope of about 25 degrees, so that the west one comes down almost to the ground.
Estimated: the middle block 16 m, the back block 11.5 m and the low annex beside it 4.5 m, from their shadows only.
Left out: the skylight strips, the sculptures, the ramps and the terrace.
`along` runs almost east (bearing 80.1) from the record's pin, `out` runs south to the entrance.
"""


def draw(h):
    s = h.site(80.1, 43.060278, 141.330389)
    p = [
        h.part(s.box(-5.5, 13, -25, 2.5), 0, 16),            # the middle block between the roofs
        h.part(s.box(-5.5, 13, 2.5, 30.5), 0, 12.7),
        h.part(s.box(-13, 17.5, -49.5, -25), 0, 11.5),       # the back block
        h.part(s.box(-32, -18, -45, -22), 0, 4.5),
        # The box over the entrance, on three columns, with a stair coming down each side.
        h.part(s.box(-11.3, 18, 30.5, 40.6), 4.4, 12.7),
        h.part(s.box(-11.3, -5.5, 25, 30.5), 3, 12.7),
        h.part(s.box(13, 18, 25, 30.5), 3, 12.7),
        h.part(s.box(-6.5, 13.2, 25, 33.5), 0, 4.4),
    ]
    for a in (-6.3, 3.4, 13):
        p.append(h.part(s.circle(a, 37.6, 0.8, 12), 0, 4.4))
    # The roofs: a step for each bay, falling outward from the middle.
    def roof(inner, side, bays, bay, south, north):
        for i in range(bays):
            a0, a1 = inner + side * bay * i, inner + side * bay * (i + 1)
            top = 17.7 - 0.46 * bay * (i + 0.35)
            p.append(h.part(s.box(min(a0, a1), max(a0, a1), north, south), 0, round(top, 2)))
    roof(-5.5, -1, 9, 4.05, 24.6, -20)
    roof(14.5, 1, 7, 3.6, 24, -19.5)
    # The six beams on each side, standing over the steps and running on to the ground.
    def beams(outs, a0, high, a1, low, falls):
        for o in outs:
            p.append([[s.box(min(a0, a1), max(a0, a1), o - 0.35, o + 0.35)], 0, high, round(high - low, 2), 'skillion', falls, 0])
    beams((-18, -8.6, 0.9, 4.9, 14.1, 22.9), -3, 19.3, -45, 0.2, 260.1)
    beams((-18.4, -9.1, -0.1, 4.5, 13.2, 22.3), 12.5, 19.3, 49, 2.2, 80.1)
    o = [(-13, -49.5), (17.5, -49.5), (17.5, -25), (13, -25), (13, -19.5), (39.7, -19.5), (39.7, 24), (18, 24), (18, 40.6),
         (-11.3, 40.6), (-11.3, 24.6), (-42, 24.6), (-42, -20), (-32, -20), (-32, -45), (-18, -45), (-18, -22), (-13, -22)]
    mark = ['...#...#...',
            '..#######..',
            '..#######..',
            '.#.#.#.#.#.',
            '##.#.#.#.##',
            '###########',
            '##..#.#..##',
            '###.#.#.###']
    return {'o': [s.ring(o)], 'p': p, 'v': 350, 'g': mark}
