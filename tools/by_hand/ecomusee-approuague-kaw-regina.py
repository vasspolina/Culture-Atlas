"""Écomusée municipal d'Approuague-Kaw, Régina: the two-storey timber Creole house by the river, painted yellow with
blue shutters.

Measured: the plan, from the cadastre in OpenStreetMap (way 308475593, 17 by 11.7 m: the edge of the roof) and the IGN
orthophoto; the walls are set in under the eaves, 14.4 m long by the front photograph (France Guyane television, 2020,
square on: the front is 2.2 times as long as its eaves are high).
Seen: photographs in Petit Futé, France-Guyane and the blog "Guyane : visiter Régina et son écomusée" (the entrance
front from both corners; the road sign "Régina écomusée" carries a drawing of the same house): five bays by three, a
skirt roof round the house between the storeys, a hipped roof with wide eaves and a small lantern on its ridge.
Estimated, by counting the storeys (two of about 3.1 m): the eaves at 6.3 m, the ridge at 9.3 m, the lantern at 10.7 m.
The open machinery shed beside the house is left out.
`along` runs north-north-east along the entrance front, `out` east-south-east, through the house.
"""


def draw(h):
    s = h.site(31)
    part = h.part
    a0, a1, o0, o1 = -7.2, 7.2, -4.3, 4.9
    p = [part(s.box(a0, a1, o0, o1), 0, 6.3),                                   # the house
         part(s.box(a0 - 1.6, a1 + 1.6, o0 - 1.6, o1 + 1.6), 3.1, 3.5, 0.4, 'hipped'),   # the skirt roof between the storeys
         part(s.box(a0 - 1.3, a1 + 1.3, o0 - 1.3, o1 + 1.3), 6.3, 9.3, 3.0, 'hipped'),   # the roof, wide eaves
         part(s.box(-1.7, 1.7, -0.8, 1.4), 8.8, 10.7, 0.8, 'gabled')]           # the lantern on the ridge
    mark = ['....###....',
            '....###....',
            '..#######..',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.']
    return {'o': [s.box(a0, a1, o0, o1)], 'p': p, 'v': 121, 'g': mark}
