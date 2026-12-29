"""National Museum of the Royal Navy, Portsmouth: the three buildings in the Historic Dockyard that hold its galleries. Storehouse 11
(1763) and Storehouse 10 (1776), by Templar and Parlby, stand in line on the dockyard's main road; the Victory Gallery of 1938 faces
HMS Victory's dock at the north end (names, architects, dates and use: the dockyard property trust's pages, portsmouthhq.org).

The storehouses are long three-storey brick blocks with a pediment in the middle of each front and a flattened roof with steep edges;
Storehouse 10 carries the white clock tower, burnt in the war and built again in 1992. A low glazed link joins the two. The Victory
Gallery is a tall gabled hall under a copper roof between low wings, with a half-round room at the back.

Sources: photographs of the fronts, the clock tower and the dockyard from the air (property trust, stock, Flickr thumbnails), Esri aerial,
Environment Agency 1 m lidar, OpenStreetMap's outlines, which fit the lidar within a metre. Measured in the lidar, above the ground at
each: storehouse eaves 12.6 m, roofs 15.1, link 4.8, clock tower about 25.6; gallery ridge 11.5, eaves 9.7, wings 4.2 to 6.5. Estimated:
the stages of the clock tower (proportions from photographs), width of the pediments, slope of the half-round roof. Left out: Storehouse 9
(let to others), Storehouse 12 (offices and a research room), HMS Victory, the Mary Rose Museum, dormers, weathervane, chimneys.

Frame: h.site(148.5) at 50.8007, -1.1098 for the storehouses and at 50.80145, -1.11065 for the gallery: `along` runs south-south-east
down the main road, `out` west-south-west away from it, in metres.
"""
import math


def draw(h):
    s, g = h.site(148.5, 50.8007, -1.1098), h.site(148.5, 50.80145, -1.11065)
    P, b = h.part, s.box

    def gab(f, a0, a1, o0, o1, eaves, ridge, along=False, base=0):
        q = P(f.box(a0, a1, o0, o1), base, ridge, round(ridge - eaves, 2), 'gabled')
        q[5] = 238.5 if along else 148.5                  # the way the roof slopes
        return q

    p = []
    for a0, a1, mid, hip in ((-73.2, -14.5, -43.8, 1), (.3, 64.5, 32, 0)):
        p.append(P(b(a0, a1, -8.2, 8), 0, 12.6))
        for i, z in ((.9, 13.6), (2.1, 14.5), (3.2, 15.1)):       # the steep edge of the roof; Storehouse 10 has none at its north end
            p.append(P(b(a0 + i * hip, a1 - i, -8.2 + i, 8 - i), 12.6 if i == .9 else p[-1][2], z))
        p.append(gab(s, mid - 6, mid + 6, -8.6, 8.4, 12.6, 14.8))
    p.append(P(b(-14.5, .3, -2, 2.1), 0, 4.8))
    # clock tower
    a, o = 31.6, 0
    p += [P(b(a - 2.6, a + 2.6, o - 2.6, o + 2.6), 15.1, 16.6), P(b(a - 2.2, a + 2.2, o - 2.2, o + 2.2), 16.6, 20.8)]
    p += [P(s.circle(a + 1.55 * x, o + 1.55 * y, .28, 6), 20.8, 22.9) for x, y in ((1, .41), (.41, 1), (-.41, 1), (-1, .41), (-1, -.41), (-.41, -1), (.41, -1), (1, -.41))]
    p += [P(s.circle(a, o, 2, 16), 22.9, 23.5), P(s.circle(a, o, 1.8, 16), 23.5, 25.6, 2.1, 'dome')]
    # Victory Gallery
    f = g.box
    p += [gab(g, -2.8, 11.2, -14.6, 13.4, 9.7, 11.5), gab(g, -.6, 9, -16.6, -14.6, 9.7, 11.2),
          gab(g, -9.3, -2.8, -15.3, -11.3, 4.9, 6.5, True), gab(g, 11.2, 19.4, -15.3, -11.3, 4.9, 6.5, True),
          P(f(-8.8, -2.8, -11.3, 0), 0, 5), P(f(-7.3, -2.8, 0, 13.4), 0, 4.2), P(f(11.2, 18.2, -11.3, 13.4), 0, 4.7), P(f(-7, 5.5, 13.4, 16.4), 0, 3)]

    def half(R):
        return g.ring([(11.6 + R * math.cos(math.radians(t)), 13.4 + R * math.sin(math.radians(t))) for t in range(0, 181, 15)])

    p += [P(half(6.4), 0, 3.6), P(half(5), 3.6, 4.3), P(half(3.2), 4.3, 4.9)]
    og = g.ring([(-9.3, -15.3), (-.6, -15.3), (-.6, -16.6), (9, -16.6), (9, -15.3), (19.4, -15.3), (19.4, -11.3), (18.2, -11.3), (18.2, 13.4), (17.1, 16.6), (14.8, 18.9), (11.6, 19.8),
                 (8.4, 18.9), (6.1, 16.6), (-7, 16.4), (-7.3, 0), (-8.8, 0), (-8.8, -11.3), (-9.3, -11.3)])
    os = s.ring([(-73.2, -8.2), (-14.5, -8.2), (-14.5, -2), (.3, -2), (.3, -8.2), (64.5, -8.2), (64.5, 8), (.3, 8), (.3, 2.1), (-14.5, 2.1), (-14.5, 8), (-73.2, 8)])
    return {'o': [os, og], 'p': p, 'v': 212, 'g': [
        '.....#.....',
        '....###....',
        '....#.#....',
        '....###....',
        '...#####...',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#.#.###.#.#']}
