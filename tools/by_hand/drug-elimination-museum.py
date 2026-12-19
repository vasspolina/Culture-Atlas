"""Drug Elimination Museum, corner of Kyandaw Road and Hanthawady Road, Kamayut, Yangon (opened June 2001; architect not
published).

Sources: OpenStreetMap's footprint (way 247753889, named "Drug Eliminating Museum"), which is right: an 82.8 m by
50.1 m block with a 20.4 m wide, 17 m deep porch on its south-south-east front; and three photographs on yangongui.de
(the front seen square on across the forecourt fountain, the porch seen close up, and the front with its west end seen
across the garden). Published: three storeys, a tiered roof after pagoda architecture, a porch on Roman Doric columns.
Every height is estimated from the square-on photograph, scaled by the mapped 82.8 m width: walls about 15 m to the
eaves; a lower hipped roof tier to about 20 m, set in from the two end bays; a band of clerestory windows; an upper
hipped tier about 37 m wide to about 24.5 m. On the front, a rounded bay about 21 m wide rises a little above the eaves
under a front-facing gable (about 23 m); in front of it stands the porch, a pointed gable on six columns (about 14 m).
`along` runs with the front from its west corner (south-west on the map) to its east; `out` runs away from the front,
toward the forecourt: the front wall is at out = 0, the back at out = -50, the porch reaches out = 17.
"""
import math


def draw(h):
    s = h.site(74.5, 16.8154086, 96.1310963)
    part = h.part
    W, D = 82.8, 50.1
    p = []
    # The three storeys over the whole footprint, with the end bays capped flat behind a cornice.
    p.append(part(s.box(0, W, -D, 0), 0, 15.0))
    p.append(part(s.box(0, 8, -D, 0), 15.0, 15.8))
    p.append(part(s.box(W - 8, W, -D, 0), 15.0, 15.8))
    # The lower roof tier, hipped, between the end bays; the clerestory band stands out of it.
    p.append(part(s.box(3.5, W - 3.5, -D - 0.5, 0.8), 15.0, 20.0, 5.0, 'hipped'))
    p.append(part(s.box(23.0, 59.8, -36.0, -14.0), 17.0, 21.5))
    # The upper tier: a low hipped roof with a slight overhang.
    p.append(part(s.box(22.2, 60.6, -37.0, -13.0), 21.5, 24.5, 3.0, 'hipped'))
    # The rounded bay at the middle of the front, and the front-facing gable over it.
    c = 40.8
    bay = [(c + 10.2 * math.cos(math.radians(a)), 7.0 * math.sin(math.radians(a))) for a in range(0, 181, 15)]
    p.append(part(s.ring(bay + [(c - 10.2, -2.0), (c + 10.2, -2.0)]), 0, 17.5))
    p.append(part(s.box(c - 6.5, c + 6.5, -14.0, 5.5), 17.5, 22.8, 5.3, 'gabled'))
    # The porch: six columns (four at the front, two behind) under a gable that faces the forecourt.
    for a, o in ((c - 8.4, 16.2), (c - 4.2, 16.2), (c + 4.2, 16.2), (c + 8.4, 16.2), (c - 4.2, 10.5), (c + 4.2, 10.5)):
        p.append(part(s.circle(a, o, 0.55, 12), 0, 9.0))
    porch = part(s.box(c - 9.6, c + 9.6, 6.0, 17.0), 9.0, 14.0, 5.0, 'gabled')
    porch[6] = 1                  # the ridge runs out from the front, across the porch's long side
    p.append(porch)
    # The ground it covers, as OpenStreetMap outlines it.
    o = [[96.1310963, 16.8154086], [96.1309662, 16.8158415], [96.1317126, 16.8160471], [96.1318445, 16.8156084],
         [96.1315574, 16.8155294], [96.1316006, 16.8153855], [96.1314163, 16.8153347], [96.1313713, 16.8154843],
         [96.1310963, 16.8154086]]
    # Its mark: the two roof tiers over the long front, the pointed porch gable in the middle.
    mark = ['...#####...',
            '..#######..',
            '.....#.....',
            '.####.####.',
            '####...####',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the forecourt: the front faces south-south-east, so the camera looks north-north-west.
    return {'o': [o], 'p': p, 'v': 344, 'g': mark}
