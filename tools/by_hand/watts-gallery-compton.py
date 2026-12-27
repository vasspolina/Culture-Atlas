"""Watts Gallery, Compton, near Guildford: a low Arts and Crafts gallery of roughcast and tile, with two gables, each over a
blind brick arch, a row of pointed dormers between them, and arcades out to a range at each end. Christopher Hatton Turnor,
opened in April 1904; extended and restored to 2011 (Wikipedia).

Sources: OpenStreetMap's outline (way 979871617); the Environment Agency's 1 m lidar surface; photographs of the front from
both ends (Flickr 30332124526, 36337047246, 53357144552, 51902280904); Esri's aerial view.
Measured by lidar, above the drive in front: gables 7.1 m, the top-lit gallery behind 7.7 m, west range 6.8 m, east range
7.0 m, flat roofs 6.0 and 3.2 m, chimneys 8.6 to 9.5 m, eaves about 4 m.
Estimated: the dormers, the wall of the front court (3 m) and the terrace along the west side (lidar: about 1 m).
The separate building behind, and Limnerslease and the chapel elsewhere in the village, are left out.
`along` runs down the front to the east-north-east (bearing 72); `out` runs to the drive, south-south-east.
"""
A, O = 72, 162


def draw(h):
    s = h.site(A)
    p = []

    def add(ring, base, top, roof=0, shape='', down=None):
        q = h.part(ring, base, top, roof, shape)
        q[5] = down
        p.append(q)

    # the front: a roof along the back of the court and a gable at each end of it
    add(s.box(-9.4, 10.0, -0.4, 4.2), 0, 7.0, 2.5, 'gabled', O)
    for a in (-7.3, 7.8):
        add(s.box(a - 2.3, a + 2.3, 1.6, 10.3), 0, 7.1, 2.8, 'gabled', A)
        add(s.box(a - 1.35, a + 1.35, 10.3, 10.45), 0, 3.6)                # the blind arch
    add(s.box(-5.0, 5.5, 4.2, 9.7), 0, 3.1)
    add(s.box(-5.0, 5.5, 8.6, 10.0), 2.4, 3.2, 0.7, 'skillion', O)
    for i in range(5):
        a = -3.9 + i * 2.08
        add(s.box(a - 0.95, a + 0.95, 2.4, 4.5), 4.3, 6.3, 1.9, 'gabled', A)   # dormers
    # the top-lit gallery behind
    add(s.box(-9.0, 9.4, -8.3, -0.4), 0, 6.6, 3.0, 'hipped', O)
    add(s.box(-8.2, 7.2, -5.4, -2.0), 4.6, 7.7, 1.6, 'gabled', O)
    # west range and what joins it
    add(s.box(-20.7, -14.4, -15.8, 13.2), 0, 6.8, 3.0, 'hipped', A)
    add(s.ring([(-24.5, -1.6), (-22.6, -1.6), (-22.6, -3.7), (-20.7, -3.7), (-20.7, 13.4), (-24.5, 13.4), (-24.5, 7.9), (-22.7, 7.9), (-22.7, 4.4), (-24.5, 4.4)]), 0, 1.0)
    add(s.box(-14.4, -9.0, -6.8, 2.2), 0, 3.2)
    add(s.box(-14.2, -10.8, -2.2, 0.4), 3.2, 4.3)
    add(s.box(-15.0, -9.2, 2.2, 6.2), 0, 6.0)
    add(s.box(-14.6, -9.5, 6.2, 10.0), 0, 5.3, 2.4, 'skillion', O)         # the west arcade
    # east range and what joins it
    add(s.box(15.9, 22.6, -8.6, 14.6), 0, 7.0, 3.0, 'hipped', A)
    add(s.box(10.4, 15.0, -5.0, 1.0), 0, 6.6, 2.4, 'gabled', A)
    add(s.box(9.4, 12.6, -0.4, 7.0), 0, 4.0)
    add(s.box(12.6, 18.6, 1.0, 6.9), 0, 6.0)
    add(s.box(10.1, 16.6, 6.9, 10.4), 0, 5.4, 2.4, 'skillion', O)          # the east arcade
    for a, o, top in ((-15.4, 2.8, 8.6), (19.6, 1.6, 9.5), (19.0, 9.3, 9.1), (18.8, -4.6, 8.1)):
        add(s.box(a - 0.75, a + 0.75, o - 0.5, o + 0.5), 3.5, top)
    o = [(-20.7, -15.8), (-14.0, -15.8), (-14.0, -6.8), (-9.0, -6.8), (-9.0, -8.3), (11.4, -8.2), (11.4, -4.9), (15.9, -4.9), (15.9, -8.6), (23.3, -8.6),
         (23.3, 15.0), (15.9, 15.0), (15.9, 10.5), (-14.4, 10.5), (-14.4, 13.4), (-24.5, 13.4), (-24.5, 7.9), (-22.7, 7.9), (-22.7, 4.4), (-24.5, 4.4),
         (-24.5, -1.6), (-22.6, -1.6), (-22.6, -3.7), (-20.7, -3.7)]
    mark = ['..#.....#..',
            '.###...###.',
            '###########',
            '#.###.###.#',
            '#..#...#..#',
            '#.#######.#',
            '#.#.....#.#',
            '#.#.....#.#']
    return {'o': [s.ring(o)], 'p': p, 'v': 342, 'g': mark}
