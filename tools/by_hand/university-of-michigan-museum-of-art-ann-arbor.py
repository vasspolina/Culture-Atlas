"""University of Michigan Museum of Art, 525 South State Street, Ann Arbor: Alumni Memorial Hall by Donaldson and Meier, 1908 to
1910 (Bentley Historical Library), and the Maxine and Stuart Frankel Wing by Brad Cloepfil of Allied Works, opened in 2009.

On the south the old hall: a stone block with a porch of four columns to State Street, and at the back a round-ended gallery
between two wings. On the north, three plain modern boxes of different heights round a lower middle.

Measured, from the USGS laser scan of 2016 (USGS_LPC_MI_31Co_Washtenaw_2016_LAS_2019), in metres above the path at the foot of the
west steps: cornice 13.1, parapet 15.3, porch front 16.1, back wings 13 and 14.9, gallery 12.1 with its raised middle 16.2, service
block 6.4; new wing 15.8 on the west, 13.9 in the middle, 17.0 on the east, 15.1 in the arm that reaches the old hall.
The dark slates gave few echoes: the hall's ridge, 18.8, follows from the slopes measured below it. Outline from
OpenStreetMap (way 154202613), which lies 1 to 1.5 m north-west of the scan and was followed; only the hall's south wall is
set 0.9 m further out, as scan and aerial show.
Estimated from photographs: places and thickness of the columns, their top at 10.3, the porch floor 1.4, the
underside of the west box 3 and how far the glass below it stands back.
Left out: wreaths, chimneys, metal fins, roof lights, banners, sculpture.

`along` runs east (bearing 89), `out` runs south.
"""


def draw(h):
    s = h.site(89, 42.275399, -83.739735)
    part, box, ring = h.part, s.box, s.ring

    def round_end(a0, r, c=6.7, m=-3):
        """A gallery from a0 east to a half circle of radius r about (c, m)."""
        import math
        t = [math.radians(-90 + 180 * i / 14) for i in range(15)]
        return ring([(a0, m - r)] + [(c + r * math.cos(x), m + r * math.sin(x)) for x in t] + [(a0, m + r)])

    m = -3.0                       # the middle of the porch
    p = [
        # Alumni Memorial Hall: the front block, its cornice line, parapet and roof.
        part(box(-29.2, -12.6, -20.4, 15.6), 0, 13.1),
        part(box(-28.4, -13.4, -19.6, 14.8), 13.1, 15.3),
        part(box(-28, -13.8, -19.2, 14.4), 15.3, 18.8, 3.5, 'hipped'),
        part(box(-19, -8, -10.4, 8.4), 0, 16.4),
        # Behind it.
        part(box(-12.6, -8, -20, 13.4), 0, 12.2),
        part(box(-8, 6.2, -19.4, -9.6), 0, 14.9, 1.9, 'hipped'),
        part(box(-8, 6.8, 3.6, 13.3), 0, 14.9, 1.9, 'hipped'),
        part(round_end(-8, 7.1), 0, 12.1),
        part(round_end(-8, 5.2), 12.1, 14.2),
        part(round_end(-8, 4), 14.2, 15.2),
        part(round_end(-8, 2.8), 15.2, 16.2),
        part(box(6.7, 13.7, 5.4, 16.8), 0, 6.4),
        # The porch.
        part(box(-33.6, -29.2, m - 8.1, m + 8.1), 0, 1.4),
        part(box(-33.6, -29.2, m - 8.1, m - 6), 1.4, 10.3),
        part(box(-33.6, -29.2, m + 6, m + 8.1), 1.4, 10.3),
        part(box(-33.6, -29.2, m - 8.1, m + 8.1), 10.3, 13.1),
        part(box(-32.4, -28.4, m - 6.2, m + 6.2), 13.1, 14.7),
        part(box(-33.4, -32.4, m - 6.2, m + 6.2), 13.1, 16.1),
        # The steps and the blocks at their ends.
        part(box(-38.4, -33.6, m - 7.8, m - 6.2), 0, 1.35),
        part(box(-38.4, -33.6, m + 6.2, m + 7.8), 0, 1.35),
        part(box(-37.8, -33.6, m - 6.2, m + 6.2), 0, .35),
        part(box(-37, -33.6, m - 6.2, m + 6.2), 0, .7),
        part(box(-36.2, -33.6, m - 6.2, m + 6.2), 0, 1.05),
    ]
    for d in (-3.7, -2.1, 2.1, 3.7):
        p.append(part(s.circle(-32.8, m + d, .55, 12), 1.4, 10.3))
    # The Frankel Wing.
    p += [
        part(box(-13, -3.4, -22.6, -20), 0, 11.4),
        part(box(-15.1, .6, -42.2, -22.6), 0, 15.1),
        part(box(-32.7, -14, -56.7, -41.8), 3, 15.8),
        part(box(-30.2, -14, -54.7, -41.8), 0, 3),
        part(box(-14, -.2, -57, -42.2), 0, 13.9),
        part(box(-.2, 27.5, -57.7, -42.5), 0, 17),
    ]
    outline = ring([(-32.7, -56.7), (-14, -56.7), (-14, -57), (-.2, -57), (-.2, -57.7), (27.5, -57.7), (27.5, -42.5), (.6, -42.5), (.6, -22.6),
                    (-3.4, -22.6), (-3.4, -20), (-8, -20), (-8, -19.4), (6.2, -19.4), (6.2, -10.1), (9.4, -9.6), (12.3, -7.4), (13.8, -3),
                    (12.3, 1.4), (9.4, 3.6), (6.8, 4.1), (6.8, 5.4), (13.7, 5.4), (13.7, 16.8), (6.7, 16.8), (6.7, 13.4), (-12.6, 13.4),
                    (-12.6, 15.6), (-29.2, 15.6), (-29.2, 5.1), (-33.6, 5.1), (-33.6, 4.8), (-38.4, 4.8), (-38.4, -10.8), (-33.6, -10.8),
                    (-33.6, -11.1), (-29.2, -11.1), (-29.2, -20.4), (-13, -20.4), (-13, -22.6), (-15.1, -22.6), (-15.1, -41.8), (-32.7, -41.8)])
    # The porch: attic, cornice, four columns between piers, steps.
    mark = ['..#######..',
            '..#######..',
            '###########',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '.#########.',
            '###########']
    return {'o': [outline], 'p': p, 'v': 65, 'g': mark}
