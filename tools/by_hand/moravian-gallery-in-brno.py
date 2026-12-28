"""Prazak Palace, Brno: the Moravian Gallery's house for modern and contemporary art on Husova street, at the address and pin
of the record. A square-cut four-storey town palace with a deep bracketed cornice, a low metal roof on all four sides and a
glazed well sunk in the top.

Measured: the plan, from OpenStreetMap, which fits the Czech state aerial; the heights, from the state's 0.5 m surface model
(CUZK) less the terrain: cornice 19.6 m above Husova street, inner edge of the roof 22.8, glass roof 23.5. Seen in photographs:
the south front and the Husova side, from both corners. The ground falls about 5.5 m to the street behind (east), which is not drawn.
Left out: the cornice brackets, the attic lettering, roof windows. The gallery's other houses (Museum of Applied Arts,
Governor's Palace, Jurkovic House) stand elsewhere and are not in this drawing.

`along` runs east-north-east with the south front (bearing 77.2); `out` runs south. 0 is the pavement on Husova street.
"""


def draw(h):
    s = h.site(77.2, 49.195508, 16.604365)
    p = [h.part(s.box(-15, 21, -7.9, 16.9), 0, 18.6), h.part(s.box(-16, 22, -8.9, 17.9), 18.6, 19.6)]
    # The roof: four slopes up to the rim of the well, then the floor of the well and the hipped glass in it.
    A, B = (-16, 22, -8.9, 17.9), (-9.2, 15.4, -1, 10.6)
    c = lambda q: [(q[0], q[2]), (q[1], q[2]), (q[1], q[3]), (q[0], q[3])]
    a, b = c(A), c(B)
    for i, face in enumerate((347.2, 77.2, 167.2, 257.2)):
        j = (i + 1) % 4
        p.append([[s.ring([a[i], a[j], b[j], b[i]])], 19.6, 22.8, 3.2, 'skillion', face, 0])
    p.append(h.part(s.box(*B), 19.6, 22.4))
    p.append(h.part(s.box(-6.5, 12, 1.6, 8.2), 22.4, 23.5, 1.1, 'hipped'))
    # Its mark: the wide cornice, four rows of windows.
    mark = ['..#######..',
            '###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.']
    # From the corner of Husova street and the south front.
    return {'o': [s.box(-15, 21, -7.9, 16.9)], 'p': p, 'v': 18, 'g': mark}
