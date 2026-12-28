"""Homma Museum of Art, Sakata: the concrete exhibition hall (1968) and, across the garden, the old villa Seienkaku (1813).

The hall is known from its front court, from the north: a tent of concrete whose two roof slopes sweep up to a pair of upright
walls that stand apart along the ridge, the east slope long, the west one short, both reaching out past the walls as deep eaves.
The villa is a two-storey hall with a hipped roof and a one-storey hipped wing toward the pond; the rest is low.
Positions: the aerial of Japan's mapping agency for the hall, OpenStreetMap for the villa, whose roofs are half hidden by trees.
Heights are estimated from photographs (artscape for the hall, Wikimedia Commons for the villa), with doors about 2.2 m high:
hall 13.8 m to the wall tips, eaves 5 to 6 m; villa 8.8 m. The backs of both were seen only from above, and how the villa's low
western rooms are roofed is a guess. Left out: brackets under the eaves, the steps, the garden.
Hall: `along` runs with its front (bearing 101, about east), `out` away from the court. Villa: the same at bearing 107.5.
"""


def draw(h):
    s = h.site(101, 38.92338943, 139.84205627)
    p = []

    def slope(a0, a1, o0, o1, base, z0, z1):
        """A strip of building from a0 to a1 whose roof runs from height z0 at a0 to z1 at a1."""
        p.append([[s.box(a0, a1, o0, o1)], base, max(z0, z1), round(abs(z1 - z0), 2), 'skillion', 101 if z0 > z1 else 281, 0])

    def strip(a0, a1, z0, z1):
        """The same strip as a wall-high body and, in front of it, the roof's edge reaching out over the court."""
        slope(a0, a1, -6.2, 13, 0, z0, z1)
        slope(a0, a1, -7.5, -6.2, round(min(z0, z1) - .6, 1), z0, z1)

    # The west slope: eave, then the sweep up to the ridge wall.
    slope(-14.6, -11.5, -7.5, 13.5, 5.2, 5.8, 7.4)
    strip(-11.5, -8.5, 7.4, 9.1)
    strip(-8.5, -6.2, 9.1, 10.8)
    strip(-6.2, -5, 10.8, 12.5)
    # The two upright walls and the lower roof between them.
    for a in (-5, -1):
        p.append(h.part(s.box(a, a + .7, -6.2, 13), 0, 13.8))
        p.append(h.part(s.box(a, a + .7, -8, -6.2), 10.6, 13.8))
        p.append(h.part(s.box(a, a + .7, 13, 14), 10.6, 13.8))
    p.append(h.part(s.box(-4.3, -1, -6.2, 12), 0, 11.3))
    # The east slope.
    strip(-.3, 1, 12.5, 10.8)
    strip(1, 5, 10.8, 9.1)
    strip(5, 14.5, 9.1, 6.7)
    slope(14.5, 18.5, -7.5, 12, 5, 6.7, 5.7)
    # The canopy over the door.
    p.append(h.part(s.box(1.5, 14, -9.3, -6.2), 4, 4.9))

    t = h.site(107.5, 38.92355, 139.8410)

    def house(a0, a1, o0, o1, eave, ridge, shape='hipped'):
        p.append(h.part(t.box(a0, a1, o0, o1), 0, ridge, round(ridge - eave, 1), shape))

    house(.5, 7.4, -18.1, -6.5, 6.3, 8.8)
    house(7.4, 14.6, -7.2, -2.8, 3.6, 5.6)
    house(-4.5, 9.3, -6.5, -.4, 3.4, 5.6)
    house(1, 7.3, -.4, 7.1, 3.2, 5)
    house(-7.6, .5, -11.6, -6.5, 3.2, 4.8)
    o1 = s.box(-14.6, 18.5, -8, 14)
    o2 = t.ring([(.5, -18.1), (7.4, -18.1), (7.4, -7.2), (14.6, -7.2), (14.6, -2.8), (9.3, -2.8), (9.3, -.4), (7.3, -.4), (7.3, 7.1),
                 (1, 7.1), (1, -.4), (-4.5, -.4), (-4.5, -6.5), (-7.6, -6.5), (-7.6, -11.6), (.5, -11.6)])
    # The hall from its court: the two upright walls and the slopes that fall away from them.
    mark = ['.....#.#...',
            '.....#.#...',
            '....#####..',
            '...#######.',
            '..#########',
            '##.######.#',
            '...######..',
            '...#..###..',
            '...#..###..']
    return {'o': [o1, o2], 'p': p, 'v': 191, 'g': mark}
