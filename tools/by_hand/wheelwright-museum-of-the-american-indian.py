"""Wheelwright Museum of the American Indian, Santa Fe: William Penhallow Henderson's eight-sided building of 1937,
shaped after a Navajo hooghan, with its tall door block facing east over a brick terrace, and the stuccoed wing
added to its south-west in 2015 (Studio Southwest Architects).

The plan is OpenStreetMap's outline (the way tagged with Henderson's name), checked against the Esri aerial picture;
the brick terrace east of the door, which that outline includes, is left out as open ground. No heights are
published and no laser scan covers the hill. Heights are read from photographs by the entrance doors (2.3 m): Alamy
and newmexico.org views of the door block from the terrace (6 m, the eight walls 5.3 m, the pale roof rising about
2.5 m behind them), the museum's own aerial view, and the architects' pictures of the new wing (its tall window
gives about 5.5 m). The link between the two and the wing's south tip are estimates.
`along` runs east (bearing 90), `out` runs south.
"""
import math


def draw(h):
    s = h.site(90, 35.6625, -105.9274)
    part = h.part
    c = (-20.7, 2.8)

    def oct(r):
        return s.ring([(c[0] + r * math.cos(math.radians(22.5 + 45 * k)), c[1] + r * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)])
    wing = [(-44.3, 5.0), (-44.3, 11.4), (-38.9, 23.2), (-35.1, 26.8), (-25.5, 25.5), (-20.9, 20.7), (-23.8, 17.9), (-22.0, 13.8),
            (-24.7, 12.6), (-24.7, 9.0), (-34.8, 9.0), (-34.8, 5.1)]
    tip = [(-35.1, 26.8), (-36.2, 27.9), (-28.8, 34.9), (-22.6, 28.4), (-25.5, 25.5)]
    p = [
        # The hooghan: eight walls, the pale roof rising inside them.
        part(oct(7.2), 0, 5.3),
        part(oct(6.2), 5.3, 7.8, 2.5, 'pyramidal'),
        # The door block on the east side.
        part(s.box(-14.6, -9.8, 0.9, 4.7), 0, 6.0),
        # The link to the west and the wing of 2015.
        part(s.box(-34.8, -26.5, 0.3, 9.0), 0, 5.0),
        part(s.ring(wing), 0, 5.5),
        part(s.ring(tip), 0, 4.0),
    ]
    outline = s.ring([(-34.8, 0.3), (-28.8, 0.3), (-25.0, -3.6), (-16.4, -3.6), (-14.0, 0.9), (-9.8, 0.9), (-9.8, 4.7), (-14.0, 4.7),
                      (-16.4, 9.0), (-24.7, 9.0), (-24.7, 12.6), (-22.0, 13.8), (-23.8, 17.9), (-20.9, 20.7), (-25.5, 25.5), (-22.6, 28.4),
                      (-28.8, 34.9), (-36.2, 27.9), (-35.1, 26.8), (-38.9, 23.2), (-44.3, 11.4), (-44.3, 5.0), (-34.8, 5.1)])
    # The eight-sided house with its roof, the tall door block in front.
    mark = ['...........',
            '...........',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '.###...###.',
            '.###.#.###.',
            '.###.#.###.',
            '.###.#.###.',
            '.###.#.###.']
    return {'o': [outline], 'p': p, 'v': 270, 'g': mark}
