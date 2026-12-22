"""Museo de Arte Moderno de Buenos Aires (MAMBA), Avenida San Juan 350, San Telmo.

The former Piccardo tobacco warehouse of 1918: a long two-storey front in red brick, tall piers and deep openings,
under a heavy cornice, on the south side of Avenida San Juan. The museum moved in in 1989; the enlargement donated by
Emilio Ambasz (Spanish Wikipedia) added the planted upper storey that rises back from the cornice as a green slope,
the building's mark from the avenue.

Sources: OpenStreetMap way 239518532 ("Museo de Arte Moderno de Buenos Aires", building:levels 2), about 87 m along the
avenue by 30 m deep with a chamfer at the north-west corner on Defensa; MACBA (way 673011807) adjoins it to the east;
the Commons photograph FachadaModerno.jpg, the avenue front from the north-west (brick piers in about thirteen bays,
the cornice, the planted slope above it, rising over the chamfer too). Published: the footprint (mapped), two brick
storeys. Estimated from the photograph, by the people and the door: the cornice at 13.5 m, the planted slope rising
to about 21 m, and its set-back; the rear (seen in no photograph) is drawn as the same slope.

Frame: the north end of the chamfer on Avenida San Juan; `along` runs east along the avenue front (bearing 86.5),
0 to 81; `out` runs south into the block, 0 to 29.7.
"""


def draw(h):
    s = h.site(86.5, -34.6219644, -58.3711628)
    P = h.part
    # the mapped outline, in the frame
    foot = s.ring([(0, 0), (81.3, -0.4), (80.7, 20.8), (80.4, 29.8), (-6.0, 29.5), (-5.7, 6.5)])
    p = []
    # the brick warehouse, two tall storeys to the top of the cornice
    p.append(P(foot, 0, 12.6))
    # the cornice, standing a little proud of the front
    p.append(P(s.ring([(-0.6, -0.8), (81.3, -1.2), (81.3, 0.6), (0.6, 1.0), (-6.4, 6.9), (-6.8, 6.4)]), 11.8, 13.5))
    p.append(P(foot, 12.6, 13.5))
    # the planted storey: a slope rising back from the cornice on every side, stepped
    steps = [(1.2, 13.5, 15.5), (3.0, 15.5, 17.5), (4.8, 17.5, 19.3), (6.6, 19.3, 21.0)]
    for d, lo, hi in steps:
        p.append(P(s.ring([(d * 0.6, d), (81.3 - d, d - 0.4), (80.4 - d, 29.8 - d), (-6.0 + d, 29.5 - d),
                           (-5.7 + d, 6.5 + d * 0.4)]), lo, hi))
    # plant rooms on the flat top
    p.append(P(s.box(20, 26, 12, 18), 21.0, 23.0))
    p.append(P(s.box(52, 58, 11, 17), 21.0, 23.0))
    # the brick piers of the avenue front, standing forward of the openings
    for i in range(14):
        a = 1.0 + i * 5.95
        p.append(P(s.box(a, a + 1.6, -0.7, 0.3), 0, 11.8))
    return {
        'o': [foot],
        'p': p,
        'v': 160,
        'g': [
            '...........',
            '..#######..',
            '.#########.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
        ],
    }
