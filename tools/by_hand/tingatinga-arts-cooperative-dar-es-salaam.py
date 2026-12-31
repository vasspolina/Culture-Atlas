"""Tingatinga Arts Cooperative Society, Morogoro Stores, Oyster Bay, Dar es Salaam: a low white-walled house, the gallery
and shop, with four hipped roofs set square to each other, each with a small open gable at the top of its slope, and a
recessed porch on two posts facing the yard where the painters lay out their work.

Which building: OpenStreetMap puts the cooperative's name on the stalls 58 m to the east, but the photographs of the
front, with the painted sign "Welcome Tingatinga Arts Co-operative Society", fit the house at the west end of the yard
(way 362827759): green roofs with a red shed at their south-east corner in the satellite pictures of 2017 and 2019, grey
roofs after 2021, as in the older and the newer photographs, and the block of flats close behind on the south.

Measured: the outline from OpenStreetMap, the roofs from dated Esri pictures. Read from photographs of the yard front by a
person at the porch: eaves 3.1 m, top of the small gables about 6 m, the porch and its posts. The back two roofs and the
lean-to on the street side are known only from above and take the front's heights. The painters' open sheds in the yard
are left out.
Measured from the house, not from the record's pin. `along` runs 80 degrees, east to the yard; `out` runs south.
"""


def draw(h):
    s = h.site(80, -6.7684, 39.27358)
    part, box = h.part, s.box
    p = []
    W, M, E, N, C, S = -9, .2, 9.3, -10, -.6, 9.2      # west, middle, east; north, middle, south
    # The walls, with the porch cut into the yard front.
    p.append(part(s.ring([(W, N), (E - .4, N), (E - .4, -3.2), (6.6, -3.2), (6.6, 2.2), (E - .4, 2.2), (E - .4, S), (W, S)]), 0, 3.1))
    for o in (1.0, -1.6):
        p.append(part(box(8.6, 8.9, o - .15, o + .15), 0, 3.1))
    # Four hipped roofs, each with a small gable breaking out of its slope; the ridges turn by a quarter from one to the next.
    for a0, a1, o0, o1, east in ((M, E, C, S, 1), (M, E, N, C, 0), (W, M, N, C, 1), (W, M, C, S, 0)):
        p.append(part(box(a0, a1, o0, o1), 3.0, 5.9, 2.8, 'hipped'))
        a, o = (a0 + a1) / 2, (o0 + o1) / 2
        x, y = (2.9, 1.9) if east else (1.9, 2.9)
        p.append(part(box(a - x, a + x, o - y, o + y), 4.6, 6.0, 1.3, 'gabled'))
    # The lean-to along the street.
    q = s.slope([(-13, N), (-13, S)], [(W, N), (W, S)], 2.4, 3.1)
    p.append(q)
    p.append(part(box(-12.8, W, N, S), 0, 2.4))
    mark = ['...........',
            '..#.....#..',
            '.###...###.',
            '#####.#####',
            '###########',
            '#.#######.#',
            '#...#.#...#',
            '#...#.#...#',
            '###########']
    return {'o': [box(-13, E, N, S)], 'p': p, 'v': 260, 'g': mark}
