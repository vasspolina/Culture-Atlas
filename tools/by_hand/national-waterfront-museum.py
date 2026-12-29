"""National Waterfront Museum, Museum Square, Swansea: a listed dock warehouse of red brick beside the South Dock and the
galleries of slate and glass by Wilkinson Eyre, opened together in October 2005.

The warehouse is a long gabled range with a narrower gabled range at its west end, a canopy on that end, and a deck under
a flat glass canopy on the quay. The new galleries are four flat-roofed halls set in a fan, each higher and standing
further out than the last towards the east. Glass faces the city, under roofs that oversail it; long slate walls face
the garden, raised over a set-back ground floor, with plant enclosures behind them; a low glass link joins the two parts.

Measured: plan from OpenStreetMap (way 74352584), which fits the aerial photograph; heights from the Welsh Government's
1 m lidar surface, above the quay (6.6 m above sea): warehouse eaves 8 m, ridge 14.8 m, west range 12.9 m; halls 8.4, 9.5,
10.7 and 11.8 m, plant 11 to 14.3 m, garden walls 8.9, 11.2 and 12.4 m, link 7.9 m, quay deck 4.7 m, its canopy 7.6 m.
Estimated from photographs: the set-back ground floors, the depth of the roof overhangs, the columns.
Seen: the east gable, the west ends of both parts, the garden side from the east, the deck. The glass city side is known
from one close view and from the air.

`along` runs along the dock, east-north-east (bearing 70); `out` runs south-south-east, across the warehouse to the dock.
"""


def draw(h):
    s = h.site(70, 51.6164, -3.9389)
    part, box, ring = h.part, s.box, s.ring
    p = []

    def roof(r, base, top, rise, shape, to=None, across=0):
        p.append([[r], base, top, rise, shape, to, across])

    # The warehouse, its west range, the canopy on the west end.
    roof(box(-13.9, 66.5, -4.2, 17.5), 0, 14.8, 6.8, 'gabled')
    roof(box(-33.5, -13.9, 1.9, 17.6), 0, 12.9, 5, 'gabled', 70)
    roof(box(-37.4, -33.5, 3.5, 16.8), 4.1, 5.4, 1, 'skillion', 250)
    p += [part(box(-37.2, -36.8, o, o + .4), 0, 4.1) for o in (3.7, 9.9, 16.2)]
    # The quay side: rooms under the deck, and the canopy over it.
    p.append(part(ring([(-4.1, 17.5), (24.7, 17.5), (26.1, 22.5), (-2.8, 22.7)]), 0, 4.7))
    p.append(part(box(0, 18.5, 17.5, 24.6), 7.2, 7.6))
    p += [part(box(a, a + .4, 21.8, 22.2), 4.7, 7.2) for a in (1.2, 9, 17)]
    # The glass link.
    p.append(part(ring([(-9, -13), (6.8, -16.5), (10.1, -4.2), (-7.4, -4.2)]), 0, 7.9))

    # The four halls: glass walls set back from the roof's edge on the city side, the roof slabs over them.
    halls = [
        (8.4, [(-28, -30.4), (-16.6, -30.8), (-12, -18), (-25.9, -13)], [(-29.2, -31.8), (-16.8, -32), (-12, -18), (-26.6, -13)]),
        (9.5, [(-16.6, -32.2), (-3.4, -33.8), (3, -21), (-12, -18)], [(-17.3, -33.6), (-2.6, -35.3), (3, -21), (-12, -18)]),
        (10.7, [(-3, -35.8), (13.6, -40.4), (22, -29), (3, -22)], [(-3.6, -37.2), (14.4, -42), (22, -29), (3, -22)]),
        (11.8, [(14, -43), (41, -55.2), (49.4, -41.5), (28, -32), (22, -31)],
         [(13, -44.1), (41.9, -57), (51.2, -41.8), (28, -32), (22, -31)])]
    for z, wall, slab in halls:
        p.append(part(ring(wall), 0, z - .6))
        p.append(part(ring(slab), z - .6, z))

    # The slate walls to the garden, over a set-back ground floor on columns.
    def slate(a, b, depth, top, under, posts, inset=1.7):
        (a0, o0), (a1, o1) = a, b
        n = ((a1 - a0) ** 2 + (o1 - o0) ** 2) ** .5
        ux, uy = (a1 - a0) / n, (o1 - o0) / n
        q = lambda t, d: (a0 + ux * t + uy * d, o0 + uy * t - ux * d)
        p.append(part(ring([q(0, 0), q(n, 0), q(n, depth), q(0, depth)]), under, top))
        if under:
            p.append(part(ring([q(0, inset), q(n - inset, inset), q(n - inset, depth), q(0, depth)]), 0, under))
            for i in range(posts):
                t = .4 + (n - .8) * i / (posts - 1)
                p.append(part(ring([q(t - .2, .2), q(t + .2, .2), q(t + .2, .6), q(t - .2, .6)]), 0, under))
    slate((-26, -11.7), (9.2, -18.4), 3, 8.9, 0, 0)
    slate((9.2, -19.8), (30.6, -25.5), 5, 11.2, 2.9, 4)
    slate((28.6, -28.3), (53.2, -39.4), 5, 12.4, 2.9, 5)
    # Plant enclosures on the roofs, behind the slate walls.
    for z, r in ((10.8, [(-23.5, -14.8), (-10, -18.4), (-9, -15.6), (-23, -13.2)]),
                 (11.9, [(-10, -18.4), (3, -24.6), (8.4, -20.6), (-9, -15.6)]),
                 (13, [(4.5, -26.2), (20.5, -33.2), (24.4, -27.5), (9.4, -22.6)]),
                 (14.3, [(26.4, -36), (39, -47), (43.4, -42.8), (33.6, -32.2), (28.6, -32.2)])):
        p.append(part(ring(r), 8, z))
    # The low block at the east end and the entrance canopy on the city side.
    p.append(part(ring([(45.4, -50.6), (51.7, -57.1), (58.6, -49.8), (50, -43.5)]), 0, 4.6))
    p.append(part(box(-16.5, -4.5, -39.6, -33.8), 3.3, 3.7))
    p += [part(box(a, a + .3, -39.2, -38.9), 0, 3.3) for a in (-16, -5.3)]

    outline = ring([(-25.9, -11.7), (-29.2, -31.8), (-17.3, -33.6), (-3.6, -37.2), (13, -44.1), (41.9, -57), (45.4, -51.3),
                    (51.7, -57.1), (58.6, -49.8), (50.5, -43.8), (53.2, -39.4), (28.9, -28.4), (30.7, -25.5), (9.4, -19.8),
                    (6.8, -16.5), (10.1, -4.2), (66.5, -4.2), (66.5, 17.5), (24.7, 17.5), (26.1, 22.5), (-2.8, 22.7),
                    (-4.1, 17.6), (-37.4, 16.8), (-37.4, 3.5), (-33.5, 1.9), (-13.9, 1.9), (-13.9, -4.2), (-7.4, -4.2),
                    (-9, -13)])
    # The warehouse gable with its arches, and the slate hall over its open ground floor.
    mark = ['...........',
            '..#........',
            '.###...####',
            '#######.###',
            '###########',
            '###.###...#',
            '#######.###',
            '#.#.#.#.###',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [outline], 'p': p, 'v': 285, 'g': mark}
