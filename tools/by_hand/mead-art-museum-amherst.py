"""Mead Art Museum (the Mead Art Building), Amherst College, Amherst, Massachusetts, opened in 1949 and named for William
Rutherford Mead of McKim, Mead and White (Wikipedia). The building also holds the college's Stirn Auditorium.

A low brick building with flat roofs round a shallow forecourt: a higher gallery in the middle, a stone entrance with a flat
gable, a wing on either hand, and the auditorium at the south end, lower on the slope.

Measured, from the USGS laser scan of 2015 (USGS_LPC_MA_ME_MA_QL1_UTM18_L1_2015_LAS_2018), in metres above the path at the entrance:
wings 4.8, middle gallery 7.9, entrance 6.5 to 7.0, east bay 4.6, auditorium roof 1.3 and the strip beside it .4. Outline
from OpenStreetMap (way 217241847), which agrees with scan and aerial.
The ground falls away behind: on the east and round the auditorium it lies 3.5 to 4 m lower, so walls there are really taller
than drawn; the drawing keeps the level of the entrance throughout.
Left out: the Stearns Steeple in the forecourt (the tower of a church pulled down, not part of the museum), roof lights, reliefs.

`along` runs east (bearing 90), `out` runs south.
"""


def draw(h):
    s = h.site(90, 42.3709, -72.5155)
    part, box, ring = h.part, s.box, s.ring
    p = [
        # The north wing.
        part(box(-20.2, -11.3, -31.7, -25.6), 0, 4.8),
        part(box(-20.2, 9.4, -25.6, -19.4), 0, 4.8),
        part(box(-16.4, 9.4, -19.4, -12.4), 0, 4.8),
        # The middle: corridor on the court, high gallery, entrance, bay on the east.
        part(box(-4.6, -.4, -12.4, 14.6), 0, 4.8),
        part(box(-.4, 10.3, -12.6, 15.3), 0, 7.9),
        part(box(-5.4, 2, -1.5, 3.9), 0, 7, .5, 'gabled'),
        part(box(10.3, 11.4, -3.2, 4.2), 0, 4.6),
        # The south wing.
        part(box(-15.5, 10, 14.6, 27.4), 0, 4.8),
        part(box(-19.3, -10, 22, 33.5), 0, 4.8),
        # The auditorium.
        part(ring([(-10, 27.4), (2.6, 27.4), (4.7, 43.4), (-1, 44.3), (-7, 44.2), (-11.6, 43.4), (-10, 33.5)]), 0, 1.3),
        part(ring([(-18.1, 33.5), (-10, 33.5), (-11.3, 41.3), (-18, 41.1)]), 0, .4),
    ]
    outline = ring([(-20.2, -31.7), (-11.3, -31.7), (-11.3, -25.6), (9.4, -25.6), (9.4, -12.6), (10.3, -12.6), (10.3, -3.2), (11.4, -3.2),
                    (11.4, 4.2), (10.3, 4.2), (10, 27.4), (2.6, 27.4), (4.7, 43.4), (-1, 44.3), (-7, 44.2), (-11.6, 43.4), (-11.3, 41.3),
                    (-18, 41.1), (-18.1, 33.5), (-19.3, 33.5), (-19.3, 22), (-15.5, 22), (-15.5, 14.6), (-4.6, 14.6), (-4.6, 3.9), (-5.4, 3.9),
                    (-5.4, -1.5), (-4.6, -1.5), (-4.6, -12.4), (-16.4, -12.4), (-16.4, -19.4), (-20.2, -19.4)])
    # The high gallery behind, the gabled entrance, the two wings.
    mark = ['..#######..',
            '..#..#..#..',
            '..#.###.#..',
            '####...####',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '####.#.####']
    return {'o': [outline], 'p': p, 'v': 75, 'g': mark}
