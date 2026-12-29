"""Lighthouse, Poole's Centre for the Arts: opened as Poole Arts Centre in April 1978, reopened as Lighthouse in
October 2002 after a rebuilding that put the lit entrance panel on the front.

One large block: the concert hall under a shallow curved roof in the middle, the theatre with its fly tower on the
west, and across the south a long front to Kingland Road whose upper floors, solid panels between upright window
strips, stand out over a ground floor on square piers. The entrance panel rises above the parapet.
Measured: the outline (OpenStreetMap, matching the aerial photograph) and all roof levels (Environment Agency 1 m
lidar), from the pavement at the front; the ground is about 2.5 m higher at the back, which the model does not show.
Read off photographs: the panel, the window strips and the overhang. The other three sides are known from above only.

`along` runs east with the front and `out` south towards the road, in metres.
"""


def draw(h):
    s = h.site(86.5, 50.71860, -1.97754)
    part = h.part
    OVER, FRONT = 3.4, 14.0

    def box(a0, a1, o0, o1, base, top):
        return part(s.box(a0, a1, o0, o1), base, top)

    p = [
        # The south range: ground floor set back, upper floors over it.
        box(-38.0, 33.8, 22.5, 29.2, 0, OVER),
        box(-38.8, 34.6, 22.5, 30.0, OVER, FRONT - .3),
        # West block, fly tower, the lower north-west corner.
        box(-38.8, -20.5, -1.0, 22.5, 0, 16.4),
        box(-38.8, -14.5, -14.0, -1.0, 0, 21.4),
        box(-37.0, -16.5, -11.5, -3.0, 21.4, 22.6),
        box(-28.5, -15.7, -23.2, -14.0, 0, 8.2),
        # Back stage range and its stair.
        box(-15.7, 21.1, -32.0, -23.5, 0, 13.1),
        box(15.8, 21.1, -34.0, -29.0, 0, 13.6),
        # The east side.
        box(21.1, 34.4, 13.5, 22.5, 0, FRONT),
        box(21.1, 34.4, .5, 13.5, 0, 8.7),
        box(21.1, 34.4, -20.0, .5, 0, 7.2),
        box(29.0, 34.4, -11.0, .5, 7.2, 8.1),
    ]
    # The concert hall: its roof falls gently to the south and further to the north.
    edges = [(-23.5, 14.8), (-21.0, 16.2), (-18.5, 17.2), (-15.5, 17.9), (-12.5, 18.6), (-9.0, 19.3), (-5.0, 19.9),
             (-1.0, 20.4), (10.0, 20.2), (14.0, 19.9), (17.0, 19.5), (20.0, 19.1), (22.8, None)]
    for (o0, z), (o1, _) in zip(edges, edges[1:]):
        p.append(box(-20.5 if o0 >= -1 else -14.5, 21.1, o0, o1, 0, z))
    # Solid panels of the front, with the window strips left between them.
    solid = [(-38.8, -34.6), (-32.4, -29.9), (-27.8, -25.3), (-23.2, -.6)]
    solid += [(1.4 + 4.5 * i, 3.9 + 4.5 * i) for i in range(4)] + [(19.4, 34.6)]
    p += [box(a, b, 30.0, 30.6, OVER, FRONT) for a, b in solid]
    p += [box(-38.8, -38.2, 22.5, 30.0, FRONT - .3, FRONT), box(34.0, 34.6, 22.5, 30.0, FRONT - .3, FRONT)]
    # Piers of the ground floor.
    p += [box(a, a + .7, 29.4, 30.1, 0, OVER) for a in [-38.4 + 4.24 * i for i in range(18)]]
    # The entrance panel with its canopy and projecting head.
    p += [box(-20.6, -2.6, 30.6, 31.4, OVER, 15.6), box(-21.4, -1.8, 30.6, 32.4, 15.6, 17.8),
          box(-20.6, -2.6, 30.6, 33.0, OVER - .5, OVER + .7)]
    mark = ['...........',
            '...#####...',
            '...#####...',
            '...#.#.#...',
            '####.#.####',
            '#.#######.#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#.#######.#',
            '###########',
            '#.#.#.#.#.#']
    outline = [(-38.8, 30.7), (34.6, 30.5), (34.4, -20.5), (21.2, -20.5), (21.1, -33.4), (15.8, -33.3), (15.8, -32.0),
               (-15.7, -32.0), (-15.7, -23.2), (-39.0, -23.1)]
    # From across Kingland Road.
    return {'o': [s.ring(outline)], 'p': p, 'v': 18, 'g': mark}
