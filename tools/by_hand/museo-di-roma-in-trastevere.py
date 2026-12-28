"""Museo di Roma in Trastevere, Piazza Sant'Egidio 1B: the former convent of Sant'Egidio, ranges round a square court beside the church.

Measured: the plan and the heights above the piazza, from the City of Rome's building volumes (front and court ranges 11.9 m, west range of the court
7.7 m, west block 16.0 m); OpenStreetMap and the region's 1:5,000 map agree to 0.5 m. Roof directions: state aerials of 2014 and 2020 and an Esri
picture (the front range falls to the piazza from a ridge about 5 m behind it, the north range falls to the court, the south one to Via della Paglia's
side, its west end is a roof terrace). Estimated: roof rises (about 1.5 to 2.4 m), the terrace's parapet, the front steps (scaled from the front's
height in photographs). Seen from the ground: the piazza front and the wall beside the church; the court is under trees even from above. Left out: the
church and the low red wing between it and the museum, which the map gives to the church; chimneys, trees, garden walls.

`along` runs out of the front, east-north-east, `out` along the front to the south, from 41.88986, 12.46882.
"""


def draw(h):
    s = h.site(69.5, 41.88986, 12.46882)
    part, box, r = h.part, s.box, s.ring

    def tilt(ring, top, rise, falls, base=0):
        q = part(ring, base, top, rise, 'skillion')
        q[5] = falls
        return q
    east, south, west = 69.5, 159.5, 249.5
    p = [tilt(r([(14.0, -19.4), (18.9, -19.4), (19.1, 21.5), (14.0, 14.4)]), 13.4, 1.5, east),       # front range
         tilt(r([(11.4, -9.2), (14.0, -9.2), (14.0, 14.4), (11.8, 14.4)]), 13.4, 0.8, west),         # its slope to the court
         tilt(r([(-9.7, -19.3), (14.0, -19.4), (14.0, -9.2), (-9.7, -9.1)]), 13.4, 2.4, south),      # north range
         tilt(r([(2.6, 14.4), (14.0, 14.4), (19.1, 21.5), (2.7, 22.7)]), 13.4, 1.5, south),          # south range
         part(r([(-8.4, 12.0), (11.8, 12.3), (11.8, 14.4), (-8.4, 14.4)]), 0, 11.0),                 # lower strip on the court
         part(r([(-8.4, 14.4), (2.6, 14.4), (2.6, 21.8), (-8.5, 23.5)]), 0, 11.6),                   # roof terrace and its parapet
         part(r([(-8.4, 14.4), (2.6, 14.4), (2.6, 14.9), (-8.4, 14.9)]), 11.6, 12.5),
         part(r([(-8.4, 14.4), (-7.9, 14.4), (-8.0, 23.4), (-8.5, 23.5)]), 11.6, 12.5),
         part(r([(-8.5, 23.0), (2.6, 21.3), (2.6, 21.8), (-8.5, 23.5)]), 11.6, 12.5),
         part(r([(-8.7, -9.1), (-5.4, -9.0), (-4.0, 11.9), (-8.3, 12.1)]), 0, 7.7),                  # west range of the court
         tilt(r([(-29.8, -15.8), (-28.7, -20.8), (-20.0, -20.1), (-20.0, -14.5)]), 17.2, 1.2, south),    # west block
         tilt(r([(-20.0, -20.1), (-9.6, -19.3), (-9.8, -12.8), (-20.0, -12.7)]), 17.4, 1.4, south),
         part(box(-23.1, -9.7, -14.4, -9.1), 0, 13.1, 1.2, 'hipped')]
    # front steps: two flights up to the door
    p.append(part(box(18.9, 20.3, -11.2, -8.8), 0, 1.5))
    for i in range(4):
        t = round(1.2 - 0.3 * i, 1)
        p.append(part(box(18.9, 20.3, -12.0 - 0.8 * i, -11.2 - 0.8 * i), 0, t))
        p.append(part(box(18.9, 20.3, -8.8 + 0.8 * i, -8.0 + 0.8 * i), 0, t))
    o = [r([(18.9, -19.4), (19.1, 21.5), (2.7, 22.7), (-8.5, 23.5), (-8.3, 12.1), (-8.7, -9.1), (-23.1, -9.1), (-23.1, -14.5), (-29.8, -15.8),
            (-28.7, -20.8), (-9.6, -19.3)]),
         r([(-5.4, -9.0), (11.4, -9.2), (11.8, 12.3), (-4.0, 11.9)])]
    mark = ['.........#.',
            '..########.',
            '###########',
            '###########',
            '#.#.#.##.##',
            '#######.###',
            '###########',
            '#.#.##.#.##',
            '#.#.##.#.##',
            '#####...###',
            '####.....##']
    # From Piazza Sant'Egidio, north-east of the front, where the church stands on the right.
    return {'o': o, 'p': p, 'v': 225, 'g': mark}
