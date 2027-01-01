"""Mukalla Museum, in the Qu'aiti sultans' palace (Qasr al-Mu'in), Mukalla, built about 1925 to 1929.

From a drone photograph of the whole compound taken from the bay (hadhramaut.org, January 2025), ground photographs
of the palace's south and east fronts (the east one carries the museum's sign over its steps: Wikivoyage, South24,
Independent Arabia, Crater Sky), one from the garden on the north (hbdd.fr) and OpenStreetMap's outline (way
173342348, "Al-Mukalla Museum", traced in 2011 from 0.4 m satellite imagery; Esri's own view is too coarse here to
add anything but the compound's place between the khor and the bay).

The palace proper is the eastern block, 33 by 27 m: two storeys of arches and verandas with a third storey standing
back behind roof terraces, and a square tower with a pyramid roof at each corner, tall ones at the south-east and
north-west, small ones at the south-west and north-east. A two-storey link joins it to the western wing: a white
three-storey block towards the bay and lower ranges behind it.

Heights are read from the south front photograph, scaled by the mapped 33 m: verandas 10.6 m, third storey 15.9 m,
tall towers 19.3 m to the eaves and 22.7 m to the point, small ones 14.7 and 17.5 m. Estimated from the drone
photograph: the western block's 14 m, its rear ranges' 9 m, and how far the third storey stands back. That the
north-west tower is a tall one rests on one drone view of the north front.
`along` runs east-south-east with the compound, `out` south-south-west towards the bay.
"""


def draw(h):
    s = h.site(114.5)
    part = h.part
    A0, A1, O0, O1 = 25.2, 58.1, -22.0, 5.3
    p = [
        part(s.box(A0, A1, O0, O1), 0, 10.6),                          # the palace: two storeys of verandas
        part(s.box(A0 + 4, A1 - 4, O0 + 4, O1 - 4), 10.6, 15.9),       # the third storey behind its terraces
        part(s.box(-0.8, A0, -6.7, 5.2), 0, 10.0),                     # the link
        part(s.box(-14.8, -0.1, -0.8, 21.4), 0, 14.0),                 # the western block
        part(s.box(-8.1, -0.7, -22.2, -0.8), 0, 9.0),                  # and the ranges behind it
        part(s.box(-0.7, 9.7, -22.1, -12.7), 0, 9.0),
    ]
    for a, o, eave, roof in ((A1 - 5, O1 - 5, 19.3, 3.4), (A0, O0, 19.3, 3.4), (A0, O1 - 4.5, 14.7, 2.8), (A1 - 4.5, O0, 14.7, 2.8)):
        w = 5 if eave > 15 else 4.5
        p.append(part(s.box(a, a + w, o, o + w), 0, eave))
        p.append(part(s.box(a - 0.3, a + w + 0.3, o - 0.3, o + w + 0.3), eave, eave + roof, roof, 'pyramidal'))
    o = s.ring([(58.1, -22.0), (58.1, 5.3), (-0.1, 5.2), (-0.1, 21.4), (-14.8, 21.4), (-14.8, -0.8), (-8.1, -0.8),
                (-8.1, -22.2), (9.7, -22.1), (9.7, -12.7), (-0.7, -12.7), (-0.8, -6.7), (25.2, -6.7), (25.2, -22.0)])
    mark = ['.........#.',
            '........###',
            '.#......###',
            '###.#######',
            '###########',
            '###########',
            '#.#.#.#.###',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.###']
    return {'o': [o], 'p': p, 'v': 315, 'g': mark}
