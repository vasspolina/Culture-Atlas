"""Chateau des Allymes, above Amberieu-en-Bugey: a castle of the early 14th century, its curtain walls and roofs restored
from 1847 on.

A walled court with a square keep at the south-west corner and a round tower at the opposite one; a tiled wall-walk roof
runs round the four walls, a lean-to stands against the south wall, and a long ruined wall leads north to a roofless
round tower.

Sources: drone photographs from above, from the west and from the north, and one inside the court (Ain and Jura tourist
offices); web summaries for the dates; IGN's aerial photograph and LiDAR HD heights, from which the plan is taken
(OpenStreetMap maps no outline). Measured, to about half a metre: the plan, keep eaves 22.4 m and apex 28 m above the
court, round tower eaves 19.8 m and apex 25.5 m, walls 14 to 15 m, the ruined wall and its tower. The ground falls away
outside: zero is taken 2.5 m below the court, about the foot of the keep, so the court is drawn as a low platform, and the
outer tower, whose foot is lower still, stands about 4 m short. Estimated: the turret and lean-to against the keep.

Frame: h.site(105) at the pin, in the court: `along` runs east-south-east, `out` south-south-west, in metres.
"""


def draw(h):
    s = h.site(105)
    P = h.part

    def lean(ring, base, top, roof, down):
        q = P(ring, base, top, roof, 'skillion')
        q[5] = down
        return q

    east, south, west, north = 105, 195, 285, 15
    p = [
        P(s.ring([(-21.0, -13.5), (3.0, -13.5), (9.0, -5.0), (8.0, 19.0), (-11.0, 19.0), (-21.0, 9.0)]), 0, 2.5),
        # curtain walls, their roofs falling to the court
        lean(s.box(-23.6, 5.0, -16.1, -13.2), 0, 16.8, 1.4, south),
        lean(s.box(-23.6, -20.8, -13.2, 8.2), 0, 16.3, 1.4, east),
        lean(s.ring([(8.9, -5.5), (12.0, -5.5), (10.5, 21.0), (7.6, 21.0)]), 0, 17.5, 1.6, west),
        lean(s.box(-15.3, 7.6, 18.2, 21.2), 0, 17.6, 1.8, north),
        # lean-to outside the south wall
        lean(s.box(-14.4, 10.3, 21.2, 28.4), 0, 9.5, 4.2, south),
        # keep, with the turret and lean-to at its foot
        P(s.box(-28.4, -15.3, 8.2, 20.7), 0, 30.4, 5.5, 'pyramidal'),
        lean(s.box(-15.3, -10.3, 9.6, 18.4), 0, 16.8, 3.0, east),
        P(s.circle(-13.4, 9.8, 2.3, 20), 0, 15.6),
        # round tower
        P(s.circle(9.3, -10.8, 6.5, 40), 0, 22.3),
        P(s.circle(9.3, -10.8, 6.9, 40), 22.3, 28.0, 5.7, 'cone'),
        # covered stair up to it
        lean(s.box(-7.5, 3.6, -13.2, -11.5), 2.5, 9.5, 6.4, west),
        # the ruined outer wall and its tower
        P(s.ring([(2.0, -26.0), (3.6, -26.0), (4.6, -16.0), (3.0, -16.0)]), 0, 8.0),
        P(s.ring([(-0.4, -48.0), (1.2, -48.0), (3.6, -26.0), (2.0, -26.0)]), 0, 9.0),
        P(s.ring([(-3.4, -76.0), (-1.8, -76.0), (1.2, -48.0), (-0.4, -48.0)]), 0, 7.6),
        P(s.ring([(-7.2, -116.0), (-5.6, -116.0), (-1.8, -76.0), (-3.4, -76.0)]), 0, 7.2),
        P(s.circle(-8.0, -119.5, 4.6, 32), 0, 10.3),
    ]
    return {
        'o': [s.ring([(-28.4, 8.2), (-23.6, 8.2), (-23.6, -16.1), (3.0, -16.1), (-3.0, -76.0), (-6.5, -115.0), (-12.0, -117.5),
                      (-12.4, -121.0), (-8.0, -124.1), (-3.6, -121.0), (-4.0, -117.5), (-5.6, -115.0), (-1.4, -76.0), (4.6, -16.0),
                      (9.3, -17.5), (14.0, -15.6), (16.0, -10.8), (12.0, -4.8), (10.3, 28.4), (-14.4, 28.4), (-15.3, 20.7),
                      (-28.4, 20.7)])],
        'p': p,
        'v': 100,
        'g': [
            '.......#...',
            '......###..',
            '.....#####.',
            '..#...###..',
            '.###..#.#..',
            '.###..###..',
            '#########..',
            '#########..',
            '#########..',
            '#########..',
        ],
    }
