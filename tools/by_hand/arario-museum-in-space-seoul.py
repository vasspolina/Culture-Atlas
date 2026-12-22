"""Arario Museum in Space, 83 Yulgok-ro, Wonseo-dong, Jongno-gu, Seoul: the former Space Group building (Kim Swoo-geun,
1971 to 1977; registered cultural heritage no. 586), a museum since 2014, with the glass building beside it (Jang
Se-yang, 1997), a relocated hanok between them, and at the back the dark brick block of the 1980s that now holds Arario
Gallery Seoul (refitted by Schemata Architects, 2024).

The complex stands on the north side of Yulgok-ro, between the Hyundai Engineering & Construction tower to the west and
the wall of Changdeokgung to the east, set back behind a planted forecourt. Kim's building is the long ivy-covered
block of dark brick along the west side, lower at its south end on Yulgok-ro and higher behind; the glass building is
the narrow box on the east side, turned a little to the north-north-west; the hanok sits low in the court between
them; the gallery block closes the north side and is the tallest, with a set-back top. Sources: OpenStreetMap
(the brick block mapped at 11 m, the glass part at 16 m, the hanok at 4 m with a gable, the gallery at six levels),
an aerial view of the complex from the south published by Seoul's media hub (2014, credited to Arario Gallery),
a photograph of the gallery block from the east (Dezeen, 2024) and Esri satellite imagery.

Published: the brick building runs from a basement to a fifth floor (its triangular stair); the gallery block has four
floors and a basement. Plan positions are the mapped outlines, which sit on the satellite image. Estimated from the
photographs: the brick block 10.5 m at its south end and 14 m behind, with a stair head to 16 m; the glass building
16 m (as mapped); the gallery block 18 m with its top floor set back to 20.5 m; the hanok 4 m with a 1.5 m roof,
its ranges simplified to an L; plant on the glass roof 1.5 m; the gallery's stair shaft to 21.5 m.

The frame has bearing 0 at the pin: `along` runs north, `out` runs east. Yulgok-ro's kerb is at about along = -34.
The pin stands on the hanok in the court; Kim's building is about 19 m to its west-north-west.
"""

V = 0


def draw(h):
    s = h.site(0)

    def ring(pts):              # points written as (east, north)
        return s.ring([(n, e) for e, n in pts])

    P = h.part
    parts = []

    # Kim Swoo-geun's brick building, along the west side: lower south end, higher body behind
    parts.append(P(ring([(-19.5, -4.1), (-11.2, -4.0), (-11.3, 7.0), (-19.6, 7.0)]), 0, 10.5))
    parts.append(P(ring([(-19.6, 7.0), (-8.1, 7.0), (-8.3, 24.2), (-13.5, 23.9), (-13.7, 27.5), (-19.9, 27.3)]), 0, 14))
    parts.append(P(ring([(-19.7, 14.0), (-15.0, 14.0), (-15.0, 20.0), (-19.7, 20.0)]), 14, 16))   # stair head
    parts.append(P(ring([(-19.5, 7.0), (-15.5, 7.0), (-15.5, 10.0), (-19.5, 10.0)]), 10.5, 12))     # front parapet step

    # the hanok in the court: an L of two tiled ranges
    parts.append(P(ring([(-2.7, 5.1), (-1.5, -4.0), (1.4, -3.6), (0.3, 5.5)]), 0, 4, 1.5, 'gabled'))
    parts.append(P(ring([(-1.5, -4.0), (4.9, -3.2), (4.5, -0.1), (-1.9, -0.9)]), 0, 4, 1.5, 'gabled'))
    parts.append(P(ring([(0.3, 2.6), (3.1, 2.9), (2.7, 5.8), (0.0, 5.5)]), 0, 3.5, 1.2, 'gabled'))

    # Jang Se-yang's glass building, on the east side
    parts.append(P(ring([(-2.6, 17.4), (0.4, 7.2), (2.3, 7.6), (5.9, -3.6), (10.8, -2.1), (4.3, 19.5)]), 0, 16))
    parts.append(P(ring([(2.6, 4.0), (6.4, 5.2), (5.4, 8.6), (1.6, 7.4)]), 16, 17.5))     # roof plant
    parts.append(P(ring([(0.8, 10.0), (4.6, 11.2), (3.6, 14.6), (-0.2, 13.4)]), 16, 17.5))

    # the 1980s gallery block across the north side, with a set-back top floor
    gallery = [(-8.3, 26.3), (-6.0, 16.5), (-2.6, 17.4), (4.3, 19.5), (3.9, 20.9), (9.7, 22.5), (8.0, 29.1),
               (-4.4, 26.2), (-4.8, 27.3)]
    parts.append(P(ring(gallery), 0, 18))
    parts.append(P(ring([(-3.0, 19.5), (7.5, 22.6), (6.6, 26.6), (-4.0, 23.8)]), 18, 20.5))
    parts.append(P(ring([(7.5, 22.6), (9.7, 22.5), (8.9, 25.8), (6.9, 25.2)]), 18, 21.5))   # stair shaft on the palace side

    outline = [
        ring([(-19.5, -4.1), (-11.2, -4.0), (-11.3, 7.0), (-8.1, 7.0), (-8.3, 24.2), (-13.5, 23.9),
              (-13.7, 27.5), (-19.9, 27.3)]),
        ring([(-8.3, 26.3), (-6.0, 16.5), (-2.6, 17.4), (0.4, 7.2), (2.3, 7.6), (5.9, -3.6), (10.8, -2.1),
              (4.3, 19.5), (3.9, 20.9), (9.7, 22.5), (8.0, 29.1), (-4.4, 26.2), (-4.8, 27.3)]),
        ring([(-2.7, 5.1), (-1.5, -4.0), (4.9, -3.2), (4.5, -0.1), (1.2, -0.5), (0.9, 2.7), (3.1, 2.9),
              (2.7, 5.8)]),
    ]

    # the ivy-covered brick front stepping up behind, the glass box to its right
    g = [
        '...........',
        '.......###.',
        '..##...###.',
        '..##..#.#.#',
        '#####.#####',
        '#.#.#.#.#.#',
        '#####.#####',
        '#.#.#.#.#.#',
        '#####.#####',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': outline, 'p': parts, 'v': V, 'g': g}
