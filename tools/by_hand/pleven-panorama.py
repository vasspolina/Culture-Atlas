"""Pleven Panorama ("Pleven Epopee 1877"), Skobelev Park: architects Ivo Petrov and Plamena Tsacheva, built in 1977 and
opened on 10 December that year, a hundred years after the siege. The body is meant to look lifted on four bayonets; its
three smooth rings stand for the three assaults and the fluted one below for the siege.

Published: 47 m to the top (OpenStreetMap), which the photographs show to be the tips of the masts. Scaled from
photographs of the entrance front, the back and one side, against the mapped width of 48.6 m: bayonets 41 m, drum 33 m,
the skirt from 8 to 14 m, the glazed front 37 m. The radii of the drum and its shallow roof come from the same
photographs and from above (Esri World Imagery). OpenStreetMap's circle (way 76430489) was traced from the leaning drum;
here the building stands in the middle of the round path about it, some 8 m south of that circle, to within about 4 m.

`along` runs down the axis from the back to the entrance (bearing 83), `out` runs south, from the middle of the drum.
"""
import math


def draw(h):
    s = h.site(83, 43.3987329, 24.6061943)
    b, part = s.box, h.part

    def drum(r, z0, z1):
        return part(s.circle(0, 0, r, 40), z0, z1)

    p = [
        drum(26, 0, 1.2),               # the low round terrace
        drum(18.5, 0, 9),               # the set-back base
        drum(21.5, 7.6, 8.6), drum(23.6, 8.6, 9.6),
        drum(24.3, 9.6, 12), drum(23.9, 12, 14),        # the fluted ring
        drum(21.8, 14, 15.4),           # the dark slot over it
        drum(23.2, 15.4, 18.8), drum(22.8, 18.8, 22),
        drum(21.9, 22, 22.5),
        drum(22.4, 22.5, 25.4), drum(22, 25.4, 28.2),
        drum(21, 28.2, 28.7),
        drum(21.5, 28.7, 31), drum(21, 31, 32),
        part(s.circle(0, 0, 17.6, 40), 32, 33.6, 1.6, 'cone'),
        part(s.arc(0, 0, 19.6, 20.9, 0, 180), 32, 33),
        part(s.arc(0, 0, 19.6, 20.9, 180, 360), 32, 33),
    ]
    # The piers in the dark slot.
    for i in range(24):
        t = math.radians(7.5 + 15 * i)
        a, o = 22.7 * math.cos(t), 22.7 * math.sin(t)
        if abs(o) > 11:
            p.append(part(s.circle(a, o, .7, 4), 14, 15.4))
    # The four bayonets, two at each end: a tall inner blade, a thinner outer one, the red panel set back between them.
    # They lean in as they rise.
    for e in (1, -1):
        def bx(a0, a1, o0, o1):
            return b(min(e * a0, e * a1), max(e * a0, e * a1), min(o0, o1), max(o0, o1))
        for q in (1, -1):
            for z0, z1, a1, i, w in ((0, 14, 28, 4.9, 11.3), (14, 28, 26.8, 4.4, 10.7), (28, 40, 25.7, 3.9, 10.1)):
                top = 41 if z1 == 40 else z1
                p.append(part(bx(15.5, a1, q * i, q * (i + 1.9)), z0, top))
                p.append(part(bx(17, a1 - 1.2, q * (i + 1.9), q * (w - .9)), z0, z1 - (.8 if z1 == 40 else 0)))
                p.append(part(bx(17, a1 - .3, q * (w - .9), q * w), z0, z1))
    # The entrance: the wall of glass, leaning back, and the red frame round the doors.
    for z0, z1, a1, w in ((0, 14, 25.6, 4.9), (14, 28, 24.6, 4.4), (28, 37, 23.6, 3.9)):
        p.append(part(b(15, a1, -w, w), z0, z1))
    p.append(part(b(25, 28.6, -4.9, 4.9), 0, 5.2))
    # The back: a plain red wall, its foot canted out over the door, and two concrete beams above.
    p.append(part(b(-24, -15, -4.9, 4.9), 0, 4.6))
    for z0, z1, a1, w in ((4.6, 7, 27, 4.9), (7, 14, 25.6, 4.9), (14, 28, 24.6, 4.4), (28, 31.5, 23.6, 3.9)):
        p.append(part(b(-a1, -15, -w, w), z0, z1))
    p.append(part(b(-24.6, -21.5, -3.9, 3.9), 32.3, 33.9))
    p.append(part(b(-24.6, -21.5, -3.9, 3.9), 35, 36.6))
    # The masts.
    for q in (-5, 5):
        p.append(part(s.circle(20, q, .25, 6), 41, 47))

    outline = [s.circle(0, 0, 26, 48), b(20, 28.6, -11.3, 11.3), b(-28, -20, -11.3, 11.3)]
    # The entrance front: bayonets either side of the glass, the ringed drum behind.
    mark = ['...#...#...',
            '..##...##..',
            '..#######..',
            '.###.#.###.',
            '.###.#.###.',
            '...#.#.#...',
            '####.#.####',
            '####.#.####',
            '####.#.####',
            '.#########.',
            '..##...##..']
    return {'o': outline, 'p': p, 'v': 263, 'g': mark}
