"""198 Contemporary Arts and Learning, 198 Railton Road, London: a row of 1960s concrete shop units kept as the ground
floor, with two timber-framed storeys added on top by the architects CarverHaggard, completed 2021 (optoppen.org).

A dark first floor stands flush over the shopfronts, with a rounded back corner over the lane; a white top floor is set
back from every side, with a lower white block on the rear wing.

Sources: the architects' street elevation, a section, photographs of the street front, both ends and the back, the outline
on OpenStreetMap. Measured: the outline; the old roof, 3.4 m above the pavement (Environment Agency lidar, flown before the
new floors), which agrees with the elevation when that is scaled to the mapped 16.6 m front. Read off the elevation: 6.3 m
to the top of the dark floor, 8.8 m to the top. Estimated: how far the top floor stands back, and its rear block (8.2 m).

`along` runs down Railton Road (south-south-east) with the front, `out` away from the street, in metres from the north corner.
"""


def draw(h):
    s = h.site(159.6, 51.454064, -0.103845)
    P, b, r = h.part, s.box, s.ring
    o = [(0, 0), (16.6, 0), (16.6, 8.2), (12.8, 8.3), (12.8, 15), (7.9, 15), (7.9, 10), (1.8, 10), (1.05, 9.7), (.45, 9), (.1, 8.2), (0, 7.2)]
    low = [(0, .35)] + [(16.6, .35)] + o[2:]
    p = [P(r(low), 0, 2.45)]
    for a in (0, 5.4, 10.9, 16.3):                        # piers between the shopfronts
        p.append(P(b(a, a + .3, 0, .4), 0, 2.45))
    p += [P(r(o), 2.45, 6.3), P(b(.6, 16, 1.4, 8), 6.3, 8.8), P(b(8.5, 12.2, 8, 13.6), 6.3, 8.2)]
    return {'o': [r(o)], 'p': p, 'v': 235, 'g': [
        '.#########.',
        '.#.#.#.#.#.',
        '###########',
        '###########',
        '##.##.##.##',
        '##.##.##.##',
        '###########',
        '#..#...#..#',
        '#..#...#..#']}
