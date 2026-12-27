"""Cornwall Museum and Art Gallery (the Royal Cornwall Museum), River Street, Truro: the granite savings bank of 1845 with
its pediment and porch, the museum's top-lit hall behind it, and the Baptist chapel of 1848 next door, joined by a foyer
in 1998. Philip Sambell designed the bank and the chapel (Wikipedia; Historic England list entry 1201526).

Sources: OpenStreetMap's outlines (ways 1041725039 and 1041736508); the Environment Agency's 1 m lidar surface; photographs
of the front (Flickr 26191628321, 50444332298, 51568109221) and of the chapel (50445021396); Esri's aerial view.
Measured by lidar, above River Street: bank cornice 10.3 m, its ridge 12.3 m, hall ridge 16.5 m, side roofs 13.5 and
15 m, chapel ridge 12.7 m and eaves 9.6 m, foyer 9 m. The ground behind is 2 m higher than the street.
Estimated from the photographs: the porch (5.3 m), pilasters and chimneys.
OpenStreetMap turns this block about 4 degrees from the lidar; the mapped outline is kept, so that it meets its neighbours.
`along` runs up River Street to the east (bearing 95.8); `out` runs to the street, south.
"""
A, O = 95.8, 185.8


def draw(h):
    s = h.site(A)
    p = []

    def add(ring, base, top, roof=0, shape='', down=None):
        q = h.part(ring, base, top, roof, shape)
        q[5] = down
        p.append(q)

    # the bank
    add(s.box(-13.1, 7.0, -2.0, 5.3), 0, 10.1)
    add(s.box(-13.4, 7.3, -2.0, 5.65), 9.7, 10.3)                          # cornice
    add(s.box(-12.9, 6.8, -1.6, 4.4), 10.3, 12.2, 1.9, 'hipped', O)
    add(s.box(-9.6, 3.5, 1.0, 5.5), 10.3, 12.6, 2.3, 'gabled', A)          # pediment over the middle
    for i in range(6):
        a = -12.4 + i * 3.74
        add(s.box(a - 0.45, a + 0.45, 5.3, 5.55), 0, 9.0)                  # pilasters
    c = -3.05
    add(s.box(c - 2.0, c + 2.0, 5.3, 7.4), 0, 0.7)                         # porch
    for a in (c - 1.3, c + 1.3):
        add(s.circle(a, 6.8, 0.38, 12), 0.7, 4.3)
    add(s.box(c - 1.8, c + 1.8, 5.3, 7.3), 4.3, 5.1)
    add(s.box(c - 2.1, c + 2.1, 5.3, 7.6), 5.1, 5.5)
    add(s.box(-17.2, -13.1, -2.5, 3.5), 0, 9.3)                            # the set-back bays to the west
    for a in (-12.3, 6.2):
        add(s.box(a - 0.5, a + 0.5, 0.2, 1.7), 10.3, 13.9)                 # chimneys
    # the hall and the galleries on both sides of it
    add(s.box(-19.0, 5.0, -23.9, -2.0), 0, 11.8)
    add(s.box(5.0, 11.8, -26.5, -2.7), 0, 12.0)
    add(s.box(11.8, 13.5, -24.5, -9.4), 0, 12.0)
    add(s.box(-8.9, 3.9, -24.2, -2.0), 11.8, 16.6, 4.7, 'gabled', A)
    add(s.box(-17.6, -9.4, -22.5, -3.6), 11.8, 13.6, 1.8, 'hipped', A)
    add(s.box(4.6, 13.2, -26.5, -3.4), 12.0, 15.1, 3.1, 'hipped', A)
    add(s.box(-16.9, -10.7, -29.0, -23.9), 0, 12.0)
    add(s.box(-10.7, 5.0, -27.6, -23.9), 0, 10.4)
    add(s.box(13.5, 15.3, -24.1, -9.4), 0, 10.3)
    # the foyer and the chapel
    add(s.box(7.0, 17.6, -2.7, 3.3), 0, 9.0)
    add(s.box(11.8, 17.6, -9.4, -2.7), 0, 8.6)
    add(s.ring([(17.6, -9.4), (15.3, -9.4), (15.3, -24.6), (29.6, -24.6), (29.8, -16.1), (28.9, -16.1), (29.2, 3.3), (17.6, 3.4)]), 0, 9.7)
    add(s.box(17.3, 29.5, 2.6, 3.7), 9.2, 9.8)
    add(s.box(17.3, 29.5, -24.4, 3.6), 9.8, 12.7, 2.9, 'gabled', A)
    for a in (17.9, 21.6, 25.2, 28.9):
        add(s.box(a - 0.35, a + 0.35, 3.3, 3.6), 0, 9.2)
    o = [(7.0, 5.3), (-13.1, 5.3), (-13.1, 3.5), (-17.2, 3.5), (-17.2, -2.5), (-19.0, -2.5), (-19.0, -23.9), (-16.9, -23.9), (-16.9, -29.1), (-10.6, -29.1),
         (-10.7, -27.6), (13.5, -27.6), (13.5, -25.5), (29.8, -25.8), (30.0, -16.1), (28.8, -16.1), (29.2, 3.3), (7.0, 3.7)]
    mark = ['....#......',
            '..#####....',
            '#########..',
            '#########.#',
            '#.#.#.#.###',
            '#.#.#.#.#.#',
            '###...###.#',
            '#.#.#.#.###',
            '#.#.#.#.#.#']
    return {'o': [s.ring(o)], 'p': p, 'v': 5, 'g': mark}
