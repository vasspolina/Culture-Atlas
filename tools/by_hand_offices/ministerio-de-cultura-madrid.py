"""Casa de las Siete Chimeneas, Plaza del Rey 1, Madrid (Antonio Sillero, 1570s; tower and west part of the 1880s), and the office
building behind it: the Ministry of Culture.

The plans are OpenStreetMap's (ways 179677457 and 263325613). Photographs: Wikimedia Commons, "Casa de las Siete Chimeneas", from
the corner of Calle de las Infantas; an aerial photograph for the roofs and for the office building's terraces. The house has two
tall storeys over a basement and seven round chimneys behind its south eaves; the tower beside it has a gallery of arches under a
hipped roof and a small spire; five old columns stand on a low wall before the door.
Estimated: all heights, from the photographs (house 11 m to the eaves, tower 18.4 m); the office building's five storeys are counted
on the side the photograph shows, and its steps back are read from the aerial.
`along` runs north and `out` east from the pin the address was first given, across the square.
"""


def draw(h):
    s, part, p = h.site(0, 40.420163, -3.695692), h.part, []
    def floors(ring, lo, hi, n):
        for i in range(n):
            p.append(part(ring, round(lo + (hi - lo) * i / n, 1), round(lo + (hi - lo) * (i + 1) / n, 1)))
    # The house and its seven chimneys.
    house = s.ring([(-1.6, -59.8), (13.7, -58.8), (15.3, -81.4), (-0.1, -82.5)])
    eaves = s.ring([(-2.2, -59.2), (14.2, -58.2), (15.9, -81.4), (-0.7, -82.5)])
    p += [part(house, 0, 1.6), part(house, 1.6, 6.4), part(house, 6.4, 10.4), part(eaves, 10.4, 11), part(eaves, 11, 14.6, 3.6, 'hipped')]
    for i in range(7):
        o = -61.8 - i * 3.1
        p.append(part(s.circle(2.4 + i * 0.2, o, 0.5, 12), 11.4, 14.4))
        p.append(part(s.circle(2.4 + i * 0.2, o, 0.7, 12), 14.4, 14.9))
    # The part west of it, and the tower on the street corner.
    west = s.ring([(5.6, -94.2), (22.7, -93.1), (21.9, -80.9), (5.2, -82.1)])
    p += [part(west, 0, 6.4), part(west, 6.4, 12.6), part(west, 12.6, 15.8, 3.2, 'hipped')]
    t = lambda d: s.ring([(-7.7 - d, -83.1 + d), (-6.8 - d, -95.1 - d), (5.6 + d, -94.2 - d), (5.2 + d, -82.1 + d)])
    p += [part(t(0), 0, 7.0), part(t(0), 7.0, 14.4), part(t(0.5), 14.4, 15.0), part(t(-0.3), 15.0, 18.0), part(t(0.6), 18.0, 18.4), part(t(0.6), 18.4, 20.8, 2.4, 'hipped')]
    # The gallery: dark arches between piers, on the two sides that face the streets.
    for i in range(5):
        o = -93.2 + i * 2.2
        p.append([[s.box(-7.5, -6.5, o, o + 1.3)], 15.4, 17.6, 0.65, 'round', None, 1])
    p += [part(s.box(-2.4, -0.6, -89.6, -87.8), 19.6, 23.0), part(s.box(-2.2, -0.8, -89.4, -88.0), 23.0, 27.4, 4.4, 'pyramidal')]
    # The five columns on their low wall.
    p.append(part(s.box(-7.4, -5.8, -78.5, -63.5), 0, 1.0))
    for i in range(5):
        p.append(part(s.circle(-6.6, -77.4 + i * 3.2, 0.4, 12), 1.0, 5.4))
        p.append(part(s.box(-7.15, -6.05, -77.95 + i * 3.2, -76.85 + i * 3.2), 5.4, 5.8))
    # The office building: a planted terrace on the square, five storeys behind it, two more set back under a dark roof.
    p.append(part(s.box(29.9, 38, -80.5, -41), 0, 4.2))
    floors(s.box(38, 68, -82, -41), 0, 17.5, 5)
    floors(s.ring([(23, -93), (75, -87.8), (75, -82), (23, -80.9)]), 0, 14, 4)
    floors(s.box(30, 68, -41, -31.4), 0, 14, 4)
    p.append(part(s.box(40.5, 65.5, -80.5, -42), 17.5, 22.5, 4.2, 'mansard'))
    p.append(part(s.box(75, 82.5, -87.5, -72), 0, 4.2))
    north = s.ring([(82.5, -86.4), (103.9, -84.6), (103.1, -57.3), (82.7, -57.9)])
    floors(north, 0, 15.2, 4)
    p.append(part(north, 15.2, 18.6, 3.4, 'mansard'))
    mark = ['..#........',
            '.###.......',
            '#####.#.#.#',
            '#.#.#######',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '##.##.#.#.#',
            '##.########']
    whole = s.ring([(-7.7, -83.1), (0, -82.5), (-1.6, -59.8), (13.7, -58.8), (15.3, -81.4), (21.9, -80.9), (22.7, -93.1), (-6.8, -95.1)])
    office = s.ring([(22.7, -93.1), (103.9, -84.6), (103.1, -57.3), (82.7, -57.9), (82.4, -70.2), (68, -70), (68.3, -31.4), (29.9, -30.5), (30, -80.5), (21.9, -80.9)])
    return {'o': [whole, office], 'p': p, 'v': 325, 'g': mark}
