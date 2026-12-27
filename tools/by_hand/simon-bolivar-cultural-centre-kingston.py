"""Simón Bolívar Cultural Centre, 10-12 North Parade, Kingston. Built by the Urban Development Corporation, handed to the
Institute of Jamaica on 2 April 2015 (Jamaica Information Service). Architect not found.

Measured: the plan, from Esri World Imagery (a front block 16 x 13 m and a rear wing 10 x 14 m along Church Street), moved
1.6 m west and 2.2 m north, which is how far that image lies from OpenStreetMap's buildings here. From a photograph of the
built front (Gleaner, amjamin.blogspot.com) and the design view from the corner (hi-architecture.blogspot.com): the thick
curved metal eave carried on four tall round columns, louvres behind them, the plain wall with Bolívar on horseback on the
left, the wavy canopy over the entrance, the brick terrace wall with its piers, and the steps.
Estimated: all heights, from people on the terrace. The Church Street side is known from the design view only; the back was
not seen.
`along` runs with the North Parade front (bearing 95), `out` runs to its right, south, towards the street.
"""


def draw(h):
    f = h.site(95, 17.9723461, -76.7917776)
    lon, lat = f.at(-1.6, -2.2)
    s = h.site(95, lat, lon)
    part, box = h.part, s.box
    t = 1.4                                                              # the terrace
    p = [part(box(-7, 9.4, -3, 5.6), 0, 9.4),                            # front block
         part(box(-7, -2.2, 5.6, 8), 0, 9.4),                            # plain wall with the horseman
         part(box(-7, 9.6, 5.6, 12.6), 0, t),                            # terrace
         part(box(9.4, 9.9, -3, 12.6), 0, 2.8),                          # brick base on Church Street
         part(box(-1, 8.6, -17.6, -3.4), 0, 8),                          # rear wing
         part(box(.8, 8.7, -17.8, -3.4), 8, 8.6),
         part(box(8.2, 9.4, -4.6, -3), 0, 8.4)]                          # stair window between the two
    # The roof: a deep eave, rounded underneath, in three steps.
    for g, z0, z1 in ((-.5, 9.4, 9.8), (.1, 9.8, 10.4), (-.2, 10.4, 10.8)):
        p.append(part(box(-7.4 - g, 9.8 + g, -3.4 - g, 9 + g), z0, z1))
    # Columns, and the louvres behind them.
    for a in (-.6, 2.4, 5.4, 8.4):
        p.append(part(s.circle(a, 8, .38, 12), t, 9.4))
    for i in range(5):
        z = 5.4 + i * .72
        p.append(part(box(-2.2, 9.2, 6.6, 6.9), z, z + .3))
    # The wavy canopy: strips that rise and fall along the front.
    for a, z in ((-3, 4.7), (-1.2, 4.55), (.6, 4.4), (2.4, 4.45), (4.2, 4.65), (6, 4.85), (7.8, 4.8)):
        p.append(part(box(a, a + 1.8, 5.6, 10.2), z, z + .5))
    # Terrace wall with brick piers; the gate and steps in the middle.
    piers = (-7, -4.6, -1.8, .4, 2.8, 5.2, 7.4, 9)
    for i, a in enumerate(piers):
        p.append(part(box(a, a + .8, 12.2, 13), 0, 4.1, .4, 'pyramidal'))
        if i < 7 and i not in (2, 3):
            p.append(part(box(a + .8, piers[i + 1], 12.4, 12.8), 0, 2.4))
    for i in range(4):
        p.append(part(box(-3.6, 9.4, 13, 16.6 - i * .9), i * .35, (i + 1) * .35))
    outline = s.ring([(-7, -3), (-1, -3), (-1, -17.6), (8.6, -17.6), (8.6, -3), (9.9, -3), (9.9, 12.8), (-7, 12.8)])
    mark = ['###########',
            '###########',
            '###.#.#.#.#',
            '####.#.#.##',
            '###.#.#.#.#',
            '###########',
            '###.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 25, 'g': mark}
