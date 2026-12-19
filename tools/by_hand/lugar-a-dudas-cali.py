"""Lugar a Dudas, Calle 15 Norte 8N-41, barrio Granada, Cali: a house of about 1940 by the architect Gerardo Posada,
one of a pair of twin villas built at the same time for two owners; Oscar Munoz's art space since 2005.

The record's pin (3.4568, -76.5332, on the Avenida Sexta) is some 270 m south-east of the house, and OpenStreetMap maps
no building here. Sources: the city's heritage inventory, which lists the pair as BICM2-24 "Casas Barrio Granada"
(Calle 15N 8N-39 and 8N-41): the 2009 update sheet (photographs of both street fronts, "1 y garage" storeys, the
roof over the garage of no. 8N-41 that the city asked to remove) and the 2014 sheet BICM2-24.1 (history, the
description: square pillars without architrave, a frieze with triglyphs and cornice, a mixtilinear pediment with small
pilasters on the axes of the porch pillars, a balustraded porch and terrace; and a 1:2,000 plan in the Cali urban grid,
EPSG:6249, which places the two lots on the south-west side of Calle 15N, 34 to 57 m north-west of the Avenida 8N, 23 m
wide in all and 42 m deep). Esri and Bing aerial views agree with that plan (the neighbour's white roof on the west
lot line, tiled roofs over most of the lot, a flat terrace at the front corner of the twin). Lugar a Dudas gives its
address as 8N-41 and runs "La Vitrina", the window on the street: the white house of the pair, the north-west lot, with
its stair beside the twin's in the middle of the pair and the glass-fronted former garage, under its terrace, on the
west. The yellow twin (no. 8N-39, a kindergarten in 2014) is a separate property and is not drawn.

Published: the lot (from the plan, about 11.6 m by 42 m), one storey on a raised floor over the garage. Estimated from
the photographs: the garage block 3.0 m with its balustrade to 3.9 m, the porch floor 2.2 m above the street, the
pillars to 5.8 m, the entablature to 6.6 m, the pediment's shoulders to 8.2 m and its centre to 9.6 m, the house under
a tiled gable to 8.0 m, the covered rear rooms at 4.5 m, the depth built (to 38 m). `along` runs south-east (bearing
126) along the street front from the north-west corner of the lot; `out` runs south-west into the lot, so the property
line on the street is at out 0 and the lot line shared with the twin at along 11.55.
"""


def draw(h):
    s = h.site(126, 3.4592018, -76.5339834)
    part = h.part
    p = []
    W = 11.55                               # the lot's width; the twin begins at along W
    # The house under its tiled gable, ridge running back from the street, the pediment on its front end.
    p.append(part(s.box(0, W, 9.0, 24.0), 0, 8.0, 1.6, 'gabled'))
    # The covered rear rooms and patios, and the room behind the terrace on the west.
    p.append(part(s.box(0, W, 24.0, 38.0), 0, 4.5))
    p.append(part(s.box(0, 4.6, 6.4, 9.0), 0, 5.8))
    # The former garage under the terrace, glass-fronted on the street: La Vitrina.
    p.append(part(s.box(0, 4.6, 0.2, 6.4), 0, 3.0))
    # The terrace balustrade on its roof, front and east side.
    p.append(part(s.box(0, 4.6, 0.2, 0.5), 3.0, 3.9))
    p.append(part(s.box(4.3, 4.6, 0.5, 6.4), 3.0, 3.9))
    # The awning over the terrace (the "roof over the garage"), on two posts at the front.
    p.append(part(s.box(0, 4.6, 0.6, 6.4), 5.0, 5.15))
    for a in (0.2, 4.2):
        p.append(part(s.box(a, a + 0.12, 0.6, 0.72), 3.9, 5.0))
    # The porch: its raised floor, four square pillars, the entablature with frieze and cornice.
    p.append(part(s.box(4.6, W, 6.0, 9.0), 0, 2.2))
    for a in (4.9, 6.85, 8.8, 10.75):
        p.append(part(s.box(a, a + 0.45, 6.05, 6.5), 2.2, 5.8))
    p.append(part(s.box(4.6, W, 5.9, 9.0), 5.8, 6.6))
    # The porch balustrade either side of the stair head.
    p.append(part(s.box(4.6, 8.4, 6.0, 6.3), 2.2, 3.1))
    # The mixtilinear pediment over the porch: shoulders between the end pilasters, the raised middle with its panel.
    p.append(part(s.box(5.1, 11.2, 6.1, 6.45), 6.6, 8.2))
    p.append(part(s.box(6.85, 9.25, 6.1, 6.45), 8.2, 9.6))
    for a in (4.9, 10.75):
        p.append(part(s.box(a, a + 0.45, 6.05, 6.5), 6.6, 8.6))
    # The stair from the street to the porch, beside the twin's, in four flights of steps.
    for i in range(4):
        o0 = 1.0 + 1.25 * i
        p.append(part(s.box(8.6, 11.3, o0, 6.0), 0, 0.55 * (i + 1)))
    # The stair's parapet wall on the west, curving down to the gate.
    p.append(part(s.box(8.4, 8.6, 1.0, 6.0), 0, 3.0))
    # The ground it covers: the house to the covered rear rooms, the rear yard left open.
    o = s.box(0, W, 0.2, 38.0)
    # Its mark: the street front, the pediment over the porch pillars, the stair at the left, the terrace with its
    # balustrade over the glass vitrine at the right.
    mark = ['....###....',
            '..#######..',
            '.#########.',
            '.#.#..#.#..',
            '.#.#..#.#..',
            '.#.#..#.#..',
            '.##########',
            '.#.....#.#.',
            '..#....####',
            '...#...#..#',
            '....#..####']
    # Seen from Calle 15N, looking south-west at the street front.
    return {'o': [o], 'p': p, 'v': 216, 'g': mark}
