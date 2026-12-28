"""Musee des Beaux-Arts de Caen, inside the castle walls: opened in 1971, with a new wing by Philippe Dubois of 1994.

A large flat-roofed block of pale stone with three lower blocks stepping down on its south side. Along the west front a
long low wing holds the way in, at the head of a small forecourt, and runs on to the restaurant, which ends in a
curved wall.

Sources: open street photographs from the castle grounds (Panoramax); the museum's own history page (mba.caen.fr) and
Wikipedia's text for the dates; OpenStreetMap's outline from the cadastre; IGN's aerial photograph and LiDAR HD
heights. Measured, to about half a metre: the outline and the flat roofs, taken from the lawn at the entrance (main
block 9.7 m, lower blocks 6.3 to 9.8 m, front wing 4.3 and 5.4 m). The ground rises some 3 m on the rampart side, so the walls
look lower there than drawn. Estimated: the height of the curved wall round the restaurant's terrace. The tiled house at
the north-east corner and the ramparts are not drawn.

Frame: h.site(63.5, 49.186060, -0.361300): `along` runs from the entrance front inwards, `out` runs south-south-east, in metres.
"""


def draw(h):
    s = h.site(63.5, 49.186060, -0.361300)
    P = h.part
    r = s.ring
    curve = [(-42.3, 32.7), (-42.3, 34.4), (-41.8, 37.1), (-40.1, 40.6), (-37.8, 43.9), (-34.8, 46.6), (-32.4, 48.7), (-30.1, 49.9), (-28.7, 50.1), (-21.0, 49.7)]
    inner = [(-21.2, 49.0), (-28.5, 49.4), (-29.8, 49.2), (-32.0, 48.1), (-34.4, 46.0), (-37.2, 43.4), (-39.5, 40.2), (-41.1, 36.9), (-41.6, 34.3), (-41.6, 32.7)]
    cafe = [(-34.4, 30.0), (-34.3, 34.1), (-40.6, 34.1), (-40.6, 32.7)] + curve[:-1] + [(-21.2, 48.3), (-27.5, 43.4), (-27.5, 30.0)]
    p = [
        # main block, and the lower strip on its north-east side
        P(s.box(-29.4, 14.4, -55.7, -18.4), 0, 9.7),
        P(s.box(-29.4, 12.7, -63.3, -55.7), 0, 7.4),
        # lower blocks on the south side
        P(s.box(1.2, 14.5, -18.4, 10.4), 0, 9.8),
        P(s.box(-18.9, 1.2, -18.4, -4.5), 0, 7.4),
        P(s.box(-20.3, 1.2, -4.5, 8.6), 0, 6.4),
        # front wing: the gallery behind, the lower part before it
        P(r([(-24.9, -18.4), (-18.9, -18.4), (-18.9, -4.5), (-20.3, -4.5), (-19.7, 30.0), (-24.9, 30.0)]), 0, 5.4),
        P(r([(-37.0, -4.4), (-24.9, -4.4), (-24.9, 30.0), (-34.4, 30.0), (-34.5, 21.5), (-36.7, 21.5)]), 0, 4.3),
        # restaurant and the curved wall round its terrace
        P(r(cafe), 0, 4.2),
        P(r(curve + inner), 0, 5.2),
    ]
    out = [(-29.4, -63.3), (12.7, -63.3), (12.7, -55.7), (14.4, -55.7), (14.5, 10.4), (1.2, 10.4), (1.2, 8.6), (-20.3, 8.6), (-19.7, 30.0),
           (-27.5, 30.0), (-27.5, 43.4), (-21.2, 48.3), (-21.0, 49.7)] + curve[-2::-1] + [(-40.6, 32.7), (-40.6, 34.1), (-34.3, 34.1), (-34.5, 21.5),
           (-36.7, 21.5), (-37.0, -4.4), (-24.9, -4.4), (-24.9, -18.4), (-29.4, -18.4)]
    return {
        'o': [r(out)],
        'p': p,
        'v': 40,
        'g': [
            '..######...',
            '..######...',
            '..######...',
            '..######...',
            '..########.',
            '..##..####.',
            '######.....',
            '#######....',
            '##.#.######',
            '##.#.######',
            '###########',
        ],
    }
