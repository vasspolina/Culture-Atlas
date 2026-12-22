"""Ploshchad Mira Museum Centre, Ploshchad Mira 1, Krasnoyarsk: the former Krasnoyarsk branch of the Central Lenin Museum
(A. S. Demirkhanov, with A. Bakusov, V. Korotkov and V. Rivin; begun 1982, opened 17 April 1987).

Russian Wikipedia describes two unequal polyhedra joined by a gallery, plus an engineering block, faced in brown
granite: 66,951 m3, 10,404 m2. Those are the only published figures. Everything else is estimated from two
Wikimedia Commons photographs and from Esri satellite imagery (zoom 18). The photographs are
"Krasnoyarsk_cultural_and_historical_center.jpg" (the entrance front up the great stair, from the southwest) and
"Krasnoyarsk_Dubrovinsky_Street_2020-08-18_07-09-19_ShiftN.jpg" (from across the Yenisei).
The main block is an octagon with canted corners. It has a recessed, glazed base about 12 m high and a cantilevered
brown body to about 28 m. A set-back top box reaches about 38 m. Two tower piers, about 30 m, stand at its west and
east sides. A glazed gallery links it to the smaller block to the northeast, about 19 m. Heights are scaled from
the storeys of the glazed base. OpenStreetMap's one outline (way 60219534) traces only part of the roof, so the
footprint is drawn from the imagery. Only the smaller block's place is taken from that outline.
`along` runs east, `out` runs south; the origin is the middle of the main block.
"""


def draw(h):
    s = h.site(90, 56.010792, 92.893556)
    part = h.part

    def octagon(a0, a1, o0, o1, c):
        return s.ring([(a0 + c, o0), (a1 - c, o0), (a1, o0 + c), (a1, o1 - c), (a1 - c, o1), (a0 + c, o1), (a0, o1 - c), (a0, o0 + c)])

    p = []
    # The main block: a glazed base set in under the cantilever, the brown body, the set-back top box.
    p.append(part(octagon(-27, 26, -23, 32, 10), 0, 12.0))
    p.append(part(octagon(-31, 30, -27, 36, 13), 12.0, 28.0))
    p.append(part(octagon(-16, 21, -24, -5, 5), 28.0, 38.0))
    # The tower piers at the west and east sides, their tops just above the body, about 30 m.
    p.append(part(s.box(-35, -24, -10, 10), 0, 30.0))
    p.append(part(s.box(24, 34, -6, 20), 0, 30.0))
    # The low wing and terrace walls on the southwest, at the head of the great stair.
    p.append(part(s.box(-40, -12, 30, 44), 0, 5.0))
    p.append(part(s.box(-12, 14, 36, 44), 0, 3.0))
    # The glazed gallery to the second block.
    p.append(part(s.box(18, 30, -36, -20), 0, 12.0))
    # The second, smaller block (OpenStreetMap's rectangle) and its plant on the roof.
    p.append(part(s.box(26, 53, -63, -34), 0, 19.0))
    p.append(part(s.box(33, 46, -55, -42), 19.0, 22.0))
    outline = octagon(-40, 33, -27, 44, 12)
    a = s.box(26, 53, -63, -34)
    mark = ['....#####..',
            '....#####..',
            '#.#########',
            '#.#########',
            '#.########.',
            '#.########.',
            '#..#.##.#..',
            '#..#.##.#..',
            '###########',
            '###########']
    # Seen up the great stair from the southwest, as in the entrance photograph.
    return {'o': [outline, a], 'p': p, 'v': 40, 'g': mark}
