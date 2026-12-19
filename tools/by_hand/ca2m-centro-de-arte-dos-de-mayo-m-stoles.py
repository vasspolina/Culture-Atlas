"""CA2M Centro de Arte Dos de Mayo, Avenida de la Constitucion 23, Mostoles (opened May 2008 over La Casona, an old
brick house kept in the ground floor; reworked by Andres Jaque / Office for Political Innovation, 2016-2019, and by
Pedro Pitarch, 2024-2026).

From seven photographs of the avenue front (Wikimedia Commons, "Mostoles - Centro de Arte Dos de Mayo (CA2M) 1-7.jpg"),
the PNOA orthophoto (IGN) and OpenStreetMap's footprint (way 158215045), which the orthophoto confirms. What they show:
a large box faced with frosted glass panels, held in a thick dark metal frame that leans out over the pedestrian
avenue at its two ends; under it the brick ground floor of the old house, with its arched door and barred window, and a
rusted steel block at the south-west corner beside the entrance; a flat roof with terraces behind a parapet. Published:
5,886 m2 of floor (es.wikipedia). Estimated: the ground floor 4.5 m (the old door is about 3 m), the glass box to 18.5 m
(about eleven rows of near-square panels some 1.5 m wide, and level with the six-storey neighbours), the frame to
19.8 m, its overhang about 1.5 m (the frame's top reads in the orthophoto as a pale strip just outside the footprint).
The raised roof square and its height are estimates from the orthophoto. `along` runs up the avenue's north-west side
from the building's south-west front corner (0) to its north-east one (37.2); `out` runs square to it, toward the avenue,
so the building lies at out 0 to -34.4.
"""


def draw(h):
    s = h.site(32.1, 40.3244821, -3.8632669)
    part = h.part
    # The footprint as OpenStreetMap maps it, in along/out.
    plan = [(37.2, 0.0), (0.0, 0.0), (-1.0, -3.5), (2.7, -22.8), (2.0, -23.8), (14.5, -33.8), (28.8, -34.2),
            (33.3, -34.4), (35.2, -17.2)]
    p = []
    # The ground floor: the old house's brick front along the avenue, and the body of the building behind it.
    p.append(part(s.ring(plan), 0, 4.5))
    # The rusted steel block at the south-west corner, by the entrance.
    p.append(part(s.ring([(-1.0, -3.5), (0.0, 0.0), (6.5, 0.6), (6.5, -3.5)]), 0, 4.0))
    # The main body above, to the roof.
    p.append(part(s.ring(plan), 4.5, 18.5))
    # The glass front, pushed out over the avenue, wider as it rises (in three steps).
    for z0, z1, ov in ((4.5, 9.0, 0.6), (9.0, 13.8, 1.1), (13.8, 18.5, 1.5)):
        p.append(part(s.box(-0.6 - ov, 37.2 + ov * 0.8, -1.0, ov), z0, z1))
    # The frame: its ends lean out with the glass, and its top runs round the front as a deep parapet.
    for z0, z1, ov in ((4.5, 9.0, 0.6), (9.0, 13.8, 1.1), (13.8, 18.5, 1.5)):
        p.append(part(s.box(-1.6 - ov, -0.6 - ov, -3.0, ov + 0.3), z0, z1))
        p.append(part(s.box(37.2 + ov * 0.8, 38.2 + ov * 0.8, -3.0, ov + 0.3), z0, z1))
    p.append(part(s.box(-3.1, 39.4, -3.0, 1.8), 18.5, 19.8))
    # The parapet round the rest of the roof, and the raised square in its middle.
    p.append(part(s.ring([(-1.0, -3.0), (2.7, -22.8), (2.0, -23.8), (14.5, -33.8), (28.8, -34.2), (33.3, -34.4),
                          (35.2, -17.2), (36.9, -3.0), (35.0, -3.0), (33.4, -17.4), (31.8, -32.6), (15.2, -32.2),
                          (4.2, -23.4), (2.0, -3.0)]), 18.5, 19.6))
    p.append(part(s.box(12.0, 22.0, -18.0, -8.0), 18.5, 20.0))
    o = s.ring(plan)
    # Its mark: the framed glass box on the low brick floor with its arched door.
    mark = ['###########',
            '#.........#',
            '#.#.#.#.#.#',
            '#.........#',
            '#.#.#.#.#.#',
            '#.........#',
            '###########',
            '.#########.',
            '.##..#.#.#.',
            '.##..#####.']
    # Seen from the avenue: the camera looks north-west at the glass front.
    return {'o': [o], 'p': p, 'v': 302, 'g': mark}
