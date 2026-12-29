"""Arnot Art Museum, 235 Lake Street, Elmira, New York: the Greek Revival house of John Arnot, 1833, made into a gallery by
Pierce and Bickford and opened in 1913, with a three-storey addition by Graham Gund Associates of the early 1980s
(arnotartmuseum.org; Wikipedia).

The old house is a long brick block under one gabled roof that runs forward over a porch of four tall columns. On its north side
stands a low square gallery with a glazed pyramid roof; behind, a short link leads to the big flat-roofed addition, which steps
down on the south and pushes out two three-cornered bays.

Measured, from the laser scan of 2018 (NY_FEMAR2_Central_5_2018), in metres above the sidewalk of Lake Street: house eaves 10.5,
ridge 12.8; gallery 6.9, its glass roof 8.6; link 9.3; addition 13.2, its lower south side 9.7, a small box behind 4.2; and the plan.
OpenStreetMap's outlines (ways 847354603, 880830023) agree; it lacks the gallery and the link.
Solved from a photograph with the scan's corners: the house front stands 3.1 m behind the roof's edge; column tops 8.6.
Estimated from photographs: porch floor 1.1, steps, thickness of the columns, north bay's depth.
Left out: chimneys, finials, the paved terrace and fence on the south, the open stair on the north, signs.

`along` runs east to Lake Street (bearing 68.7), `out` runs south.
"""


def draw(h):
    s = h.site(68.7, 42.0908, -76.8025)
    part, box, ring = h.part, s.box, s.ring
    p = [
        # The house, and its roof carried over the porch.
        part(box(-15.2, 5.6, -10.9, -.2), 0, 8.6),
        part(box(-15.4, 8.5, -11.1, 0), 8.6, 12.8, 2.3, 'gabled'),
        part(box(5.6, 8.7, -10.9, -.2), 0, 1.1),
        part(box(8.7, 9.1, -10.9, -.2), 0, .8),
        part(box(9.1, 9.5, -10.9, -.2), 0, .5),
        part(box(9.5, 11.6, -10.9, -.2), 0, .25),
        # The bay and the gallery on the north.
        part(box(-2.7, 1.1, -12.3, -10.9), 0, 8.6),
        part(box(-11.8, -1.3, -18.1, -10.9), 0, 6.9),
        part(box(-9.7, -3.1, -16, -11.4), 6.9, 8.6, 1.4, 'hipped'),
        # The link and the addition.
        part(box(-23.3, -15.2, -8.9, -4.9), 0, 9.3),
        part(box(-41, -23.3, -14.1, 0), 0, 13.2),
        part(ring([(-28.2, -14.1), (-25.9, -16.6), (-23.3, -14.1)]), 0, 13.2),
        part(box(-41, -23.3, 0, 2.5), 0, 9.7),
        part(ring([(-37.4, 2.5), (-32.6, 2.5), (-35, 5)]), 0, 9.7),
        part(box(-45.4, -41, -13.2, -10.5), 0, 4.2),
    ]
    for o in (-10.3, -7.15, -3.95, -.8):
        p.append(part(s.circle(7.8, o, .5, 12), 1.1, 8.6))
    outline = ring([(11.6, -.2), (-15.2, -.2), (-15.2, -4.9), (-23.3, -4.9), (-23.3, 2.5), (-32.6, 2.5), (-35, 5), (-37.4, 2.5), (-41, 2.5),
                    (-41, -10.5), (-45.4, -10.5), (-45.4, -13.2), (-41, -13.2), (-41, -14.1), (-28.2, -14.1), (-25.9, -16.6), (-23.3, -14.1),
                    (-23.3, -8.9), (-15.2, -8.9), (-15.2, -10.9), (-11.8, -10.9), (-11.8, -18.1), (-1.3, -18.1), (-1.3, -12.3), (1.1, -12.3),
                    (1.1, -10.9), (11.6, -10.9)])
    # The temple front: pediment, four columns, steps.
    mark = ['.....#.....',
            '...##.##...',
            '.##.....##.',
            '###########',
            '.#.#...#.#.',
            '.#.#...#.#.',
            '.#.#...#.#.',
            '.#.#...#.#.',
            '.#.#...#.#.',
            '.#########.',
            '###########']
    return {'o': [outline], 'p': p, 'v': 285, 'g': mark}
