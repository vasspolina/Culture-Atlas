"""Jonas Mekas Visual Arts Center, Malunu g. 8, Vilnius: a one-storey plastered house along the street under a tiled
gabled roof, with a wide cross gable over the front.

Only the street house is drawn. The dwelling joined to its back is a separate building in the city's topographic plan.
Sources: OpenStreetMap (way 194602058, one outline for the house and the dwelling); the city's plan
(atviras.vplanas.lt), probed point by point for the line between them and the back wall; three photographs, from above,
along the street and at the door (walkablevilnius.com); Esri's aerial.
Heights: no open survey of Lithuania gives them, so they were solved from those three photographs together, on the
plan's corners, above the pavement at the door: eaves 3.5, ridge 6.7, cross gable 6.6; the door comes out 2.1 high, as a
door should. Error about 0.4 m. The street falls about 0.6 m to the north-west end, which a flat map cannot show.
Estimated: the back slope, not seen in any photograph, and the single slope over the narrow south-east end, whose
outline stops at the ridge.

`along` runs south-south-east with the street (bearing 155.9) from the record's pin; `out` runs away from the street.
"""


def draw(h):
    s = h.site(155.9, 54.681125, 25.294425)
    o = [(-16.7, -9.3), (2.6, -9.1), (2.2, -4.5), (-1.1, -4.5), (-1.9, 0.4), (-11.6, -0.2), (-17.4, -1.1)]
    p = [h.part(s.ring(o), 0, 3.5),
         h.part(s.box(-17.2, -1.4, -9.6, 0.6), 3.4, 6.7, 3.3, 'gabled'),
         # the narrow end: the street slope only, falling to the street
         [[s.box(-1.4, 2.8, -9.6, -4.5)], 3.4, 6.7, 3.3, 'skillion', 155.9 - 90, 0],
         [[s.box(-10.8, -2.6, -9.6, -4.4)], 3.4, 6.6, 3.2, 'gabled', None, 1]]
    return {'o': [s.ring(o)], 'p': p, 'v': 215, 'g': [
        '....#......',
        '...###.....',
        '..##.##....',
        '.###.######',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#.#########']}
