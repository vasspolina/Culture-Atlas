"""Royal Textile Academy of Bhutan, Chubachu, Thimphu: the Textile Museum with its two square towers and a glazed hall between
them, the long school building behind, and the low east building, around a paved court.

Sources: the academy's own photograph of the whole group from the south-east (rtabhutan.org), a photograph of the museum's
towers from the roundabout (globalinch.org), and Esri World Imagery for the plan, because OpenStreetMap (way 217728797 and
its neighbour) maps the roofs loosely.

Measured from the imagery: the plan of the roofs. Estimated: the walls under them (eaves taken as 1.5 to 2.5 m deep) and
every height, from storeys and people in the photographs (tower eaves 12 m, ridges 14 m; school eaves 10.5 m, ridge 14 m;
east building 8 and 10 m). The ground falls to the south-east below a white terrace wall, which is left out: heights are
from the court. The north side was seen only from above.

`along` runs east at bearing 77 and `out` south, from 27.4791, 89.6360.
"""


def draw(h):
    s = h.site(77, 27.4791, 89.6360)
    part = h.part
    p = []

    def house(a0, a1, o0, o1, eave, ridge, over, shape):
        p.append(part(s.box(a0 + over, a1 - over, o0 + over, o1 - over), 0, eave))
        p.append(part(s.box(a0, a1, o0, o1), eave, ridge, ridge - eave - 0.3, shape))

    # the museum
    house(-41.2, -3.5, -18.6, -11.5, 7.5, 9.6, 1.2, 'hipped')        # north range
    house(-41.2, -30.0, -18.6, 7.5, 7.5, 9.8, 1.2, 'hipped')         # west range, on the road
    house(-45.0, -31.0, 5.0, 20.0, 12.0, 14.2, 2.2, 'gabled')        # south-west tower
    house(-16.6, -2.2, -4.0, 18.8, 12.0, 14.2, 2.2, 'gabled')        # south-east tower
    p.append(part(s.box(-32.8, -14.4, -4.5, 15.5), 0, 9.0))          # the glazed hall between them
    q = part(s.box(-32.8, -14.6, 1.0, 17.8), 9.0, 11.2, 1.8, 'skillion')
    q[5] = 167
    p.append(q)
    p.append(part(s.box(-28.5, -17.0, -4.5, 3.5), 9.0, 12.2))        # the lantern over the hall
    p.append(part(s.box(-30.0, -15.6, -6.0, 5.0), 12.2, 14.0, 1.6, 'hipped'))
    for a in (-29.2, -24.0, -18.8):
        p.append(part(s.box(a - 0.5, a + 0.5, 15.5, 16.5), 0, 9.0))
    # the school
    p.append(part(s.box(-29.5, 52.8, -46.0, -22.5), 0, 10.5))
    p.append(part(s.box(-31.2, 54.5, -48.0, -20.8), 10.5, 14.2, 3.4, 'hipped'))
    for a in (-8.5, 33.5):                                           # the two cross gables of the north side
        p.append(part(s.box(a - 4.5, a + 4.5, -47.4, -34.5), 0, 13.6, 2.6, 'gabled'))
    p.append(part(s.box(-19.0, -8.0, -23.0, -15.5), 0, 9.0, 1.2, 'gabled'))   # link to the museum
    # the east building
    house(33.5, 56.0, -17.5, 16.0, 8.0, 10.4, 2.0, 'gabled')
    return {
        'o': [s.box(-39.8, -4.7, -17.4, 17.8), s.box(-29.5, 52.8, -46.0, -22.5), s.box(35.5, 54.0, -15.5, 14.0)],
        'p': p,
        'v': 335,
        'g': [
            '..#.....#..',
            '#####.#####',
            '.###...###.',
            '.#.#####.#.',
            '.###.#.###.',
            '.#.#.#.#.#.',
            '.###.#.###.',
            '.###.#.###.',
            '###########',
        ],
    }
