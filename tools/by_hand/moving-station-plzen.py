"""Moving Station, Plzen: the Art Nouveau station building of Plzen-Jizni Predmesti (1904-05), since the 2000s the cultural centre
of the Johan association (movingstation.eu; journals.muni.cz).

It stands down between the tracks. A tall hall faces the road bridge with a big arched gable between two blocky corner
pieces, its door at the level of the bridge; a long two-storey wing under a tiled roof runs back along the platforms,
ends in a slightly higher cross roof, and has platform roofs on both sides and round the far end.

Measured: the plan (OpenStreetMap way 43698893) and the roofs, the platform roofs and the level of the bridge (CUZK 0.5 m
surface model and open aerial). Zero is the track level; the forecourt at the door is 7.3 m higher and is not drawn, as it
belongs to the bridge. From one photograph of the front, scaled by the width of the hall: the cornice, the corner pieces
and the steps of the arch. Estimated: the thickness of the platform roofs; their posts are left out, as no photograph
found shows them. Left out: the winged wheel on the gable, dormers, the glass canopy over the door.

`along` runs north along the front (bearing 14); `out` runs toward the bridge, to the east-south-east.
"""


def draw(h):
    s = h.site(14, 49.74039, 13.36638)
    b, part = s.box, h.part
    p = [part(b(-3.9, 9.9, 12.5, 26.0), 0, 17.3),                              # the hall
         [[b(-3.9, 9.9, 12.5, 25.4)], 17.3, 19.9, 2.6, 'gabled', 14, 0],       # its roof, the ridge toward the bridge
         part(b(-4.9, 10.9, 12.3, 26.9), 15.9, 16.6)]                          # the wide cornice
    # The front above the cornice: two corner pieces and the arch in slices.
    p += [part(b(a, a + 2.4, 24.3, 26.3), 16.6, 19.1) for a in (-3.2, 6.8)]
    p += [part(b(3 - w, 3 + w, 25.3, 26.1), lo, hi) for w, lo, hi in
          ((3.9, 16.6, 17.9), (3.4, 17.9, 18.6), (2.8, 18.6, 19.2), (2.2, 19.2, 19.6), (1.6, 19.6, 20.0), (1.1, 20.0, 20.7))]
    p += [part(b(-2.7, 9.3, -25.9, 12.5), 0, 14.1, 2.6, 'gabled'),             # the long wing
          part(b(-3.1, 9.7, -26.2, -16.6), 0, 14.9, 3.3, 'pyramidal')]         # its far end
    # The platform roofs, as one band round three sides.
    p.append([[s.ring([(-8.3, 25), (-3, 25), (-3, -26.2), (9.5, -26.2), (9.5, 11.5), (14.8, 11.5), (14.8, -31.8), (-8.3, -31.8)])], 4.3, 4.8, 0, '', None, 0])
    outline = s.ring([(-3.9, 26.0), (9.9, 26.0), (9.9, 12.5), (9.3, 12.5), (9.4, -26.0), (-2.6, -26.2), (-2.6, 12.5), (-3.9, 12.5)])
    # Its mark: the arched gable between the corner pieces, the great window, the door.
    mark = ['....###....',
            '...#####...',
            '##.#...#.##',
            '####...####',
            '###########',
            '.#########.',
            '.##.....##.',
            '.##.....##.',
            '.#########.',
            '.##.#.#.##.',
            '.##.#.#.##.']
    # From the bridge, a little from the right, so that the wing behind shows too.
    return {'o': [outline], 'p': p, 'v': 262, 'g': mark}
