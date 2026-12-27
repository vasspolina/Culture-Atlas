"""La Maison de l'Art, Boulevard Treich-Laplene, Grand-Bassam: the former post and customs house (1894, by the press).

A three-storey centre, three bays wide under a gable that faces the boulevard, between two long two-storey wings whose
verandas run all round a masonry core, under low gable roofs. From photographs of the street front, both ends and the
corner before the works (Flickr), of the stripped frame and the cores during them (fratmat.info, June 2024), and
Esri's aerial view, taken while the verandas were down. No photograph of the outside after the 2025 opening was found:
the verandas and roofs are drawn as they stood before.
OpenStreetMap outlines only the bare cores and the centre, by their tops in a slanting picture. The building is drawn 3 m
nearer the boulevard than that outline, where the walls meet the ground, with the verandas (about 2.6 m deep) added.
Heights are estimates in proportion to the centre's mapped width (8.4 m).
`along` runs with the boulevard from west to east, from the middle of the front; `out` runs towards the boulevard.
"""


def draw(h):
    k = 111320 * 0.99589
    s = h.site(104.5, h.pin[0] - 8.6 / 111320, h.pin[1] - 2.0 / k)
    part = h.part
    p = [part(s.box(-4.2, 4.2, -14.1, 0), 0, 11.6),                                 # the centre
         part(s.box(-4.9, 4.9, -14.8, 0.8), 11.6, 14.4, 2.7, 'gabled'),
         part(s.box(-4.35, 4.35, -14.1, 0.2), 3.7, 4.1),                            # its two cornices
         part(s.box(-4.35, 4.35, -14.1, 0.2), 7.6, 8.0)]
    F, B = -0.6, -11.0                                                              # the wings' front and back
    for side in (-1, 1):
        def box(a0, a1, o0, o1):
            x, y = sorted((side * a0, side * a1))
            return s.box(x, y, o0, o1)
        p.append(part(box(6.8, 18.2, B + 2.6, F - 2.6), 0, 7.9))                    # the masonry core
        p.append(part(box(4.2, 20.8, B, F), 3.6, 5.0))                              # the upper veranda's floor and rail
        p.append(part(box(4.2, 20.8, B, F), 7.5, 7.9))                              # the beam under the eaves
        for a in (7.6, 10.9, 14.2, 17.5, 20.5):                                     # the posts, front and back
            p.append(part(box(a - 0.25, a + 0.25, F - 0.5, F), 0, 7.5))
            p.append(part(box(a - 0.25, a + 0.25, B, B + 0.5), 0, 7.5))
        for o in (-3.4, -5.8, -8.2):                                                # and at the end
            p.append(part(box(20.3, 20.8, o - 0.25, o + 0.25), 0, 7.5))
        p.append(part(box(4.2, 21.6, B - 0.8, F + 0.7), 7.9, 10.4, 2.4, 'gabled'))
    o = [s.ring([(-20.8, F), (-4.2, F), (-4.2, 0), (4.2, 0), (4.2, F), (20.8, F), (20.8, B), (4.2, B), (4.2, -14.1),
                 (-4.2, -14.1), (-4.2, B), (-20.8, B)])]
    # Its mark: the tall gabled centre between the two wings.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#.#.#...',
            '...#####...',
            '###########',
            '#.##.#.##.#',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#']
    return {'o': o, 'p': p, 'v': 14, 'g': mark}
