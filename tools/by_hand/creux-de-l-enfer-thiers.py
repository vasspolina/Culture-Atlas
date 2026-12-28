"""Le Creux de l'enfer, Thiers: an art centre in two old cutlery works above the river Durolle, the Usine du Creux de l'Enfer
and, since June 2025, the Usine du May beside it, joined by a covered footbridge.

The first is a many-sided block built over the river, flat-roofed behind a parapet, with a sloping glazed pavilion added on
its terrace; the second a long straight brick and stone block, also flat behind a parapet, higher on the rock.

Sources: photographs from the south, from the bridge and from upstream (Auvergne tourist office, taken after the works); the
art centre's press file, read in a search summary, for the joining of the two; OpenStreetMap's outlines (from the cadastre);
IGN's aerial photograph (after the works) and LiDAR HD heights (before them). Measured, to about a metre: the outlines and
the two flat roofs, 18.6 m and 21.6 m above the river's edge under the first building. The road is about 10 m up and the rock
under the Usine du May about 6 m, so on the flat map its walls are drawn that much too deep. Estimated: the height of the
pavilion and the footbridge, their place on the roof (from the aerial, about 1.5 m), the parapets.

Frame: h.site(126) at the pin, in the first building: `along` runs south-east, `out` south-west, in metres.
"""


def draw(h):
    s = h.site(126)
    P = h.part

    def wall(a, b, base, top, t=0.5):
        """A parapet along the edge a to b, on its inner side (the ring runs anticlockwise in along, out)."""
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = (dx * dx + dy * dy) ** .5
        nx, ny = -dy / d * t, dx / d * t
        return P(s.ring([a, b, (b[0] + nx, b[1] + ny), (a[0] + nx, a[1] + ny)]), base, top)

    creux = [(-9.7, -5.6), (3.4, -7.4), (11.3, -9.7), (11.9, -1.8), (-0.7, 7.1), (-12.9, 3.4)]
    may = [(20.9, -36.0), (29.2, -30.1), (19.3, -9.7), (11.3, -13.0)]
    pavilion = P(s.ring([(1.5, -0.8), (5.8, -0.4), (10.2, -8.8), (5.4, -7.8)]), 18.6, 22.2, 1.4, 'skillion')
    pavilion[5] = 36
    p = [
        P(s.ring(creux), 0, 18.6),
        P(s.ring([(-9.7, -5.6), (-14.0, -7.6), (-13.5, -11.4), (-7.2, -15.6), (-5.4, -15.3), (-1.6, -14.3), (-2.5, -9.0),
                  (3.4, -7.4)]), 0, 18.6),
        wall(creux[2], creux[3], 18.6, 19.7),
        wall(creux[3], creux[4], 18.6, 19.7),
        wall(creux[4], creux[5], 18.6, 19.7),
        wall(creux[5], creux[0], 18.6, 19.7),
        pavilion,
        P(s.ring([(7.2, -8.2), (10.2, -8.8), (11.8, -13.4), (9.2, -13.6)]), 18.6, 20.9),
        # Usine du May
        P(s.ring(may), 0, 21.6),
        P(s.ring([(3.1, -15.2), (11.3, -13.0), (12.7, -16.6), (11.9, -16.8), (4.9, -21.6)]), 0, 21.3),
        wall(may[0], may[1], 21.6, 22.7),
        wall(may[1], may[2], 21.6, 22.7),
        wall(may[2], may[3], 21.6, 22.7),
        wall(may[3], may[0], 21.6, 22.7),
        P(s.ring([(18.0, -25.2), (21.2, -23.8), (19.4, -20.2), (16.4, -21.4)]), 21.6, 24.5),
    ]
    return {
        'o': [s.ring(creux[1:] + [(-9.7, -5.6), (-14.0, -7.6), (-13.5, -11.4), (-7.2, -15.6), (-5.4, -15.3), (-1.6, -14.3), (-2.5, -9.0)]),
              s.ring([(3.1, -15.2), (11.3, -13.0), (19.3, -9.7), (29.2, -30.1), (20.9, -36.0), (11.9, -16.8), (4.9, -21.6)])],
        'p': p,
        'v': 28,
        'g': [
            '......#####',
            '......#.#.#',
            '#.###.#####',
            '#######.#.#',
            '#.#.#.#####',
            '#######.#.#',
            '#.#.#.#####',
            '#######....',
            '#.###.#....',
            '##...##....',
            '#.....#....',
        ],
    }
