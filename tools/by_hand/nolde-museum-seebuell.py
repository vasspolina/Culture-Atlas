"""Nolde Museum Seebüll, Seebüll 31, Neukirchen: the brick house and studio Emil Nolde built to his own design from 1927, with the tall picture hall
of 1937 at its north-east end and a three-cornered room under a low copper roof on each long side; and, about 90 m south-west of it, the
Forum, the visitor building with the biographical exhibition, a two-storey glass box under a projecting flat roof.

Measured: plans, the state's open 20 cm aerial (OpenStreetMap's outlines lie 3 m off); heights, the state's open 20 cm surface model of 2024. The
house, above the top of its mound, itself about 3 m high: hall 8.4 m, older half 6.7 with its raised lights 7.6, three-cornered rooms 3.8 to
5.3. The Forum, above the forecourt: roof 6.3, lights 7.2 and 8.7, low wing 3.4, porch 2.8.
Seen: all sides of the house, and the entrance side and both ends of the Forum. Estimated: how far the Forum's roof projects (1.3 m).
Left out: the mound, chimneys, the recessed entrance of the house, the office building, the greenhouses and the garden house. Dates: the museum's own pages.

In the house `along` runs north-east to the picture hall (bearing 41); in the Forum it runs south-east (bearing 124), `out` to the entrance side.
"""


def draw(h):
    part = h.part
    s = h.site(41, 54.88404, 8.77358)
    r, b = s.ring, s.box

    def tilt(ring, base, top, rise, falls):
        q = part(ring, base, top, rise, 'skillion')
        q[5] = round(falls % 360, 1)
        return q
    p = [part(b(-11.4, -1.6, -4.5, 4.4), 0, 6.7), part(b(-7.3, -1.6, -2.7, 2.4), 6.7, 7.6)]
    hall = part(b(-1.6, 10.2, -4.5, 3.8), 0, 8.4, 0.4, 'gabled')
    hall[5] = 131
    p += [hall, tilt(b(10.2, 12.5, -4.5, 3.8), 0, 8.2, 1.5, 41)]
    # the three-cornered rooms: each roof is two planes rising to the middle of the house wall
    p += [tilt(r([(-11.0, -4.5), (-6.9, -8.8), (-6.8, -4.5)]), 0, 5.3, 1.5, 41 - 133.6),
          tilt(r([(-2.4, -4.5), (-6.9, -8.8), (-6.8, -4.5)]), 0, 5.3, 1.5, 41 - 46.3),
          tilt(r([(-10.8, 4.4), (-6.4, 8.9), (-6.4, 4.4)]), 0, 5.3, 1.5, 41 + 134.4),
          tilt(r([(-2.0, 4.4), (-6.4, 8.9), (-6.4, 4.4)]), 0, 5.3, 1.5, 41 + 45.6)]
    o = [r([(-11.4, -4.5), (-11.0, -4.5), (-6.9, -8.8), (-2.4, -4.5), (12.5, -4.5), (12.5, 3.8), (-1.6, 3.8), (-2.0, 4.4), (-6.4, 8.9), (-10.8, 4.4),
            (-11.4, 4.4)])]
    # Forum
    f = h.site(124, 54.88354, 8.77228)
    b = f.box
    p += [part(b(-14.4, 20.9, -3.6, 14.0), 0, 5.7), part(b(-15.7, 22.2, -3.6, 15.3), 5.7, 6.3),
          part(b(-9.9, 7.0, -2.2, 14.2), 6.3, 7.2), part(b(-11.8, 16.0, 4.2, 9.6), 6.3, 8.7),
          part(b(-9.2, 3.6, -10.8, -3.6), 0, 3.4), part(b(3.6, 7.0, -10.8, -3.6), 0, 4.1),
          part(b(11.6, 15.9, 14.0, 18.4), 0, 2.8)]
    o.append(f.ring([(-15.7, -3.6), (-9.2, -3.6), (-9.2, -10.8), (7.0, -10.8), (7.0, -3.6), (22.2, -3.6), (22.2, 15.3), (15.9, 15.3), (15.9, 18.4),
                     (11.6, 18.4), (11.6, 15.3), (-15.7, 15.3)]))
    mark = ['......#####',
            '......#...#',
            '###########',
            '#.#.#######',
            '###########',
            '#######.###',
            '##...##.###',
            '#.....#.###',
            '#######.###']
    # From the garden side: the house ahead on the right, the Forum on the left.
    return {'o': o, 'p': p, 'v': 335, 'g': mark}
