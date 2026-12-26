"""Centro Cultural Gabriela Mistral (GAM), Avenida Libertador Bernardo O'Higgins 227, Santiago: the 1972 UNCTAD III hall
rebuilt by Cristian Fernandez Arquitectos and Lateral Arquitectura & Diseno.

The roof's outline is OpenStreetMap's, which an aerial photograph (Esri World Imagery) agrees with. What stands under it
is measured from the architects' own drawings on ArchDaily (the Alameda and Villavicencio elevations, the section through
the plaza, the plans of the second and third floors), scaled by the roof's mapped depth, and checked against
the photographs published with them (from the Alameda, the north-west corner and the north). The heights are read off
those drawings, so they are good to about half a metre; the shape of the concrete chimney's base is simplified.
Left out: the tower behind, which is not the centre's, and the great hall at the east end, whose works were stopped in
April 2026 with the building unfinished; the roof ends where the aerial shows it ending.
`along` runs with the Alameda (bearing 50.8, north-east) from the roof's west end, `out` runs from the roof's back edge
to the avenue.
"""


def draw(h):
    s = h.site(50.8, -33.439461, -70.64056)
    k = 1.03     # the drawings' numbers below were read at a roof 47.6 m deep; the mapped roof averages 49 m

    def ring(pts):
        return s.ring([(a * k, o * k) for a, o in pts])

    def box(a0, a1, o0, o1):
        return ring([(a0, o0), (a1, o0), (a1, o1), (a0, o1)])

    def part(r, base, top):
        return h.part(r, round(base * k, 1), round(top * k, 1))

    roof = s.ring([(0, 0), (111.2, -2.7), (114.1, -1.8), (118, -2.9), (118.1, -1.2), (121.9, -1.3), (121.9, -3), (128.6, -3.1),
                   (128.6, -1), (130.6, -1.1), (130.6, -3.2), (133.6, -3.3), (133.7, -0.6), (137, -0.6), (136.9, -3.4),
                   (141, -3.5), (141.1, -0.4), (143, -0.5), (143, -3.5), (148.7, -3.7), (148.9, -0.2), (152.1, -0.3),
                   (149, 47.7), (143.9, 47.9), (143.8, 45.1), (142, 45.2), (142.2, 47.9), (138.2, 48), (138.1, 45.9),
                   (134.5, 46), (134.5, 48.1), (131.3, 48.1), (131.3, 46.1), (129.5, 46.1), (129.5, 48.2), (122.7, 48.3),
                   (122.6, 46.7), (119.1, 46.7), (119.2, 48.4), (112.3, 48.6), (0, 51.1)])
    p = [part(roof, 14.0, 18.0),
         # The helicopter deck on the roof.
         part(box(88.5, 100, 3, 14.5), 18.0, 19.2)]
    # The concrete columns that carry the roof, in two rows.
    for a in (4.7, 25.7, 46.4, 67.2, 101.8, 122.7, 143.5):
        for o in (5.6, 42.2):
            p.append(part(box(a - 1, a + 1, o - 1, o + 1), 0, 14.0))
    p += [
        # West building: a set-back foot, the rusted-steel body, the glazed floor under the roof.
        part(ring([(3.5, 9), (32, 9), (44, 9), (49, 42.5), (2, 42.5)]), 0, 3.3),
        part(ring([(4.5, 9), (33.5, 9), (34.5, 7), (43, 7), (43.5, 14), (50, 43.8), (3.5, 43.8)]), 3.3, 10.8),
        part(ring([(7, 11), (33, 11), (36, 40), (7, 40)]), 10.8, 14.0),
        part(box(11.7, 20.8, 40, 45.6), 6.2, 13.1),
        part(box(39.3, 49.2, 36, 45.6), 3.3, 12.2),
        # The white box at its north-west corner.
        part(box(2.2, 9, 8, 17), 3.3, 12.5),
        # Middle building.
        part(ring([(73, 9), (104, 9), (114, 12), (119, 42), (67.5, 42)]), 0, 3.4),
        part(ring([(72.5, 6.5), (104, 6.5), (104, 11.4), (115, 10), (120, 43.8), (65.5, 43.8), (67.5, 28)]), 3.4, 11.0),
        part(ring([(75, 10), (103, 10), (106, 40), (71, 40)]), 11.0, 14.0),
        part(box(74, 85.7, 40, 44.6), 0, 7.0),
        part(box(102.8, 112, 38, 45.6), 3.4, 12.0),
        # Its two windows that stand out over the back court.
        part(box(74, 81, 4.8, 9), 5.2, 11.0),
        part(box(83.5, 90.6, 4.8, 9), 5.2, 11.0),
        # The free-standing concrete chimney by the north-west corner, its spreading base and the arm to the building.
        part(box(-5.8, -2.8, 7.3, 10.3), 0, 3.0),
        part(ring([(-8.8, 6), (-6.8, 4.3), (-1.8, 4.3), (0.2, 6), (0.2, 11.6), (-1.8, 13.3), (-6.8, 13.3), (-8.8, 11.6)]), 3.0, 5.0),
        part(box(-6.2, -2.4, 6.9, 10.7), 5.0, 12.8),
        part(box(-1.8, 3.5, 11, 13), 5.0, 7.0),
    ]
    # The long roof on its columns, two buildings under it and the plaza between them.
    mark = ['###########',
            '###########',
            '.#...#...#.',
            '.###.#.###.',
            '.###.#.###.',
            '.###.#.###.',
            '.#...#...#.',
            '###########']
    return {'o': [roof], 'p': p, 'v': 321, 'g': mark}
