"""Cité du Train, Mulhouse: the French national railway museum, on rue Alfred de Glehn.

Two halls. The older one stands under four stepped rows of square roof shells, each level along two sides and swept up to
one raised corner, 28 of them; the newer one in front, opened in 2005 (François Seigneur and Sylvie de la Dure, by a forum
post on the opening), is a long box clad and roofed in blocks of colour. A low glazed link joins them, and a round
pavilion with a dome stands at the south-west corner. OpenStreetMap maps the outlines only.

Measured: outlines from OpenStreetMap; every roof and height from IGN's open lidar height model (LiDAR HD), read against
the IGN aerial photograph. Seen in photographs (Wikimedia Commons): the coloured front by the car park. The older hall was
seen only from above. Simplified: each curved shell is drawn as a level square with one sloping corner. Left out: the
shed standing apart to the north, whose use was not established, the rolling stock and the shelters in the yard.

`along` runs north-east with the halls, `out` south-east toward the car park. The front of the older hall is at out = 0.
"""


def draw(h):
    s = h.site(46.9, 47.750556, 7.293889)
    part, box = h.part, s.box
    p = []
    old = [(-91, 11.3), (-91, -4.4), (-84.9, -21.4), (-82.4, -25.2), (-82.4, -28.5), (-76.4, -45.5), (-75, -49.2), (-73.9, -52.4), (-67.9, -69.5),
           (-65.4, -76.6), (-59.3, -93.6), (-58, -97), (36.6, -97), (37.3, -49.3), (61.9, -49.3), (61.9, -25.3), (70.4, -25.3), (70.4, -0.2)]
    new = [(50, 22.1), (50, 65.4), (-67.7, 65.4), (-67.6, 22.1)]
    outline = s.ring(old + [(-40.6, -0.2), (-40.7, 22.1)] + new + [(-67.6, 11.3)])

    # The low strip along the slanting west side, and the block at its foot.
    p.append(part(s.ring([(-91, -4.4), (-84.9, -21.4), (-76.4, -45.5), (-67.9, -69.5), (-58, -97), (-57, -97), (-57, -73), (-66, -73), (-66, -49),
                          (-75, -49), (-75, -25), (-83.6, -25), (-83.6, 0), (-67.6, 0), (-67.6, 11.3), (-91, 11.3)]), 0, 5.4))
    # The four rows of the older hall: a level roof, and one corner of each shell swept up to the north.
    rows = ((-83.6, 70.4, -25.3, -0.2, 9), (-75.1, 61.9, -49.3, -25.3, 8), (-66.5, 37.1, -73.3, -49.3, 6), (-58, 28.6, -97, -73.3, 5))
    for a0, a1, o0, o1, n in rows:
        p.append(part(box(a0, 36.7 if n == 5 else a1, o0, o1), 0, 8.6))
        w = (a1 - a0) / n
        for i in range(n):
            q = part(s.ring([(a0 + i * w + .12 * w, o0), (a0 + (i + 1) * w, o0), (a0 + (i + 1) * w, o1 - .12 * (o1 - o0))]), 8.6, 13.1, 4.5, 'skillion')
            q[5] = (46.9 + 145) % 360     # it falls away from the raised corner, toward the south-south-west
            p.append(q)
    # The glazed link, a very low gable.
    link = part(box(-67.6, -40.6, -0.2, 22.1), 0, 5.6, 1.7, 'gabled')
    link[5] = 46.9
    p.append(link)
    # The coloured hall under a shallow hipped roof.
    p.append(part(s.ring(new), 0, 11.9, 2.0, 'hipped'))
    # The round pavilion: a flat ring, with a drum and dome in the middle.
    p.append(part(s.circle(-85.1, 37.2, 12), 0, 5.9))
    p.append(part(s.circle(-83.4, 36.6, 6.6), 5.9, 12.3, 4.4, 'dome'))

    # Its mark: the raised corners of the roof shells in rows, above the long coloured box.
    mark = ['..#..#..#..',
            '.##.##.##..',
            '#########..',
            '..#..#..#..',
            '.##.##.##.#',
            '###########',
            '...........',
            '##.###.####',
            '####.###.##',
            '#.###.#####']
    # From the car park, looking north-north-west.
    return {'o': [outline, s.circle(-85.1, 37.2, 12)], 'p': p, 'v': 335, 'g': mark}
