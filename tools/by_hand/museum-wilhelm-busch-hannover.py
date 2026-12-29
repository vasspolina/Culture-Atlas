"""Museum Wilhelm Busch, Georgengarten 1, Hanover: the Georgenpalais of 1780 to 1782, a two-storey country house under a hipped roof with a
three-sided bay to the garden, and the two lower wings that Georg Ludwig Friedrich Laves added in 1826 (the east wing rebuilt after 1949).

Measured: plans from Lower Saxony's open building model (LoD2); eaves, ridges, bay roof and the terrace at the door from the state's 1 m
laser surface (main house eaves 10.8 m and ridge 15.4 m, wings 6.7 m and 9.7 m), dormers placed from the state aerial.
Seen: the whole entrance front, the garden front from both ends, and the west end. Estimated: size of the dormers, the steps before
the terrace. The low glazed annex at the east end is known only from above and from its measured height (4.5 m).
Chimneys, flagpole, lamps, the coat of arms and the door's small pediment are left out. Dates: Hanover's tourism pages.
Level 0 is the drive in front, 51.0 m above sea.

`along` runs with the entrance front (bearing 105.7), `out` runs south to the garden; the entrance faces north.
"""


def draw(h):
    s = h.site(105.7, 52.38425, 9.70778)
    b, r, part = s.box, s.ring, h.part

    def roof(ring, base, top, rise, shape, d):
        q = part(ring, base, top, rise, shape)
        q[5] = d % 360
        return q
    north, south = 15.7, 195.7

    p = [part(b(-17.8, 13.95, -5.1, 6.4), 0, 10.8), roof(b(-18.1, 14.25, -5.4, 6.8), 10.8, 15.4, 4.6, 'hipped', south)]
    # wings; their roofs run on into the taller house
    p += [part(b(-41.2, -17.8, -5.2, 6.2), 0, 6.8), roof(b(-41.4, -11.8, -5.05, 6.35), 6.8, 9.7, 2.9, 'hipped', south),
          part(b(13.95, 37.4, -4.9, 6.3), 0, 6.8), roof(b(8, 37.6, -5.05, 6.35), 6.8, 9.7, 2.9, 'hipped', south)]
    # the bay on the garden side
    k = [(-6.8, 6.4), (-3.9, 10.2), (.1, 10.2), (3.0, 6.4)]
    top = (-1.9, 4.6)
    p.append(part(r(k), 0, 10.7))
    for i, d in ((0, 52.7), (1, 0), (2, -52.7)):
        p.append(roof(r([k[i], k[i + 1], top]), 10.7, 13.7, 3.0, 'skillion', south + d))

    def dormer(x, y0, y1, base, high):
        p.append(roof(b(x - .75, x + .75, y0, y1), base, high, .6, 'gabled', 105.7))
    for x in (-9.8, -5.7, 1.9, 5.4):
        dormer(x, -4.3, -1.4, 11.0, 13.3)
    for x in (-35.5, -29.3, -23.4, 19.6, 25.5, 31.4):
        dormer(x, -3.9, -.9, 6.9, 9.2)
    for x in (-35.3, -29.6, -24.5, 19.8, 30.8):
        dormer(x, 2.2, 5.2, 6.9, 9.2)
    # terrace at the door, with a step in front and a ramp at each end
    p += [part(b(-8.2, 4.4, -9.8, -5.1), 0, .95), part(b(-8.2, 4.4, -10.5, -9.8), 0, .5),
          roof(b(-13, -8.2, -8.6, -5.5), 0, .95, .9, 'skillion', 285.7), roof(b(4.4, 9.2, -8.6, -5.5), 0, .95, .9, 'skillion', 105.7)]
    p.append(roof(b(37.4, 44.8, -1.9, 3.7), 0, 4.8, .9, 'gabled', south))
    mark = ['...........',
            '...........',
            '...#####...',
            '..#######..',
            '..#.#.#.#..',
            '###########',
            '#.#######.#',
            '###.#.#.###',
            '#.###.###.#',
            '#####.#####',
            '...........']
    o = [b(-41.2, 37.4, -5.1, 6.3), r(k)]
    # From the lawn on the entrance side, a little from the west.
    return {'o': o, 'p': p, 'v': 182, 'g': mark}
