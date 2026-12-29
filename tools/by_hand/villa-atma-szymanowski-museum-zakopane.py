"""Villa Atma (Karol Szymanowski Museum), ul. Kasprusie 19, Zakopane: a timber house in the Zakopane style.

Sources: Poland's open lidar surface (0.5 m cells) for the roofs, the OpenStreetMap outline for the walls, and
photographs of the south front, both ends and the porches (partykula.pl, wideopen.travel, dnidziedzictwa.pl,
myzakopane.pl, ezakopane.pl).
Measured: ridge 7.6 m, eaves 2.6 m, roof edges, the ridge and eaves of the bay, the ridges of the three dormers, the
roof of the west balcony. The mapped outline fits the measured roof, less eaves of about 1.5 m.
Estimated from the photographs: how far the bay and the balcony stand out under trees and eaves, the depth of the
open porch on the south and west, its posts and the balcony floor.
Windows, carving, chimneys and fence are left out. The north side was not seen in a photograph, only from above.

`along` runs along the house towards the east (bearing 83.8), `out` towards the garden in the south.
"""

E, S, W, N = 83.8, 173.8, 263.8, 353.8


def draw(h):
    s = h.site(83.8, 49.292376, 19.948496)
    p = []

    def slope(ring, low, high, down):
        q = h.part(s.ring(ring), low - .12, high, high - low, 'skillion')
        q[5] = down
        p.append(q)

    # ground floor
    p.append(h.part(s.box(-7.6, 9.05, -6.4, 1.3), 0, 2.7))

    # main roof: a gable at each end, standing on a sloping skirt
    a0, a1, n, o = -8.1, 8.9, -7.9, 2.7
    p.append(h.part(s.box(a0, a1, n, o), 2.55, 7.6, 4.95, 'gabled'))
    for a, edge, down in ((a0, -9.6, W), (a1, 10.25, E)):
        d = abs(edge - a)
        top = 2.65 + d * .92
        slope([(edge, n), (edge, o), (a, o - d), (a, n + d)], 2.65, top, down)
        slope([(edge, o), (a, o), (a, o - d)], 2.65, top, S)
        slope([(edge, n), (a, n), (a, n + d)], 2.65, top, N)

    # the two-storey bay on the garden side, with a skirt roof between its floors
    p.append(h.part(s.box(-2.95, .85, -1.0, 3.7), 0, 5.75))
    p.append(h.part(s.box(-3.65, 1.55, 1.8, 4.4), 2.6, 3.6, .9, 'hipped'))
    p.append(h.part(s.box(-3.6, 1.5, -2.6, 4.1), 5.55, 7.5, 1.85, 'gabled'))

    # three dormers
    for c, top in ((-5.5, 6.75), (3.3, 6.8), (6.25, 6.65)):
        p.append(h.part(s.box(c - .85, c + .85, -1.0, 1.2), 3.6, 5.7))
        p.append(h.part(s.box(c - 1.2, c + 1.2, -1.7, 1.6), 5.5, top, top - 5.6, 'gabled'))

    # the balcony in the west gable, under a hipped roof of its own
    p.append(h.part(s.box(-9.2, a0, -4.3, -1.1), 2.9, 4.0))
    for q in (-4.2, -1.2):
        p.append(h.part(s.circle(-9.1, q, .1, 8), 4.0, 5.7))
    slope([(-9.5, -4.8), (-9.5, -.5), (a0, -1.9), (a0, -3.4)], 5.6, 6.9, W)
    slope([(-9.5, -.5), (a0, -.5), (a0, -1.9)], 5.6, 6.9, S)
    slope([(-9.5, -4.8), (a0, -4.8), (a0, -3.4)], 5.6, 6.9, N)

    # the open porch along the south and west: low rail and posts
    p.append(h.part(s.box(-9.2, -2.95, 2.1, 2.3), 0, .9))
    p.append(h.part(s.box(.85, 8.7, 2.1, 2.3), 0, .9))
    p.append(h.part(s.box(-9.2, -9.0, .2, 2.3), 0, .9))
    for a, q in ((-9.1, 2.2), (-9.1, .3), (-9.1, -2.6), (-9.1, -7.2), (4.9, 2.2), (8.6, 2.2)):
        p.append(h.part(s.circle(a, q, .11, 8), 0, 2.7))

    outline = [(-9.6, n), (10.25, n), (10.25, o), (1.55, o), (1.55, 4.4), (-3.65, 4.4), (-3.65, o), (-9.6, o)]
    return {
        'o': [s.ring(outline)],
        'p': p,
        'v': 340,
        'g': ['...#.......',
              '..###..####',
              '.#########.',
              '#####.#.#.#',
              '#.#.#######',
              '#####.#.###',
              '###########',
              '#.#.#######',
              '#.#.#.#.#.#',
              '###########'],
    }
