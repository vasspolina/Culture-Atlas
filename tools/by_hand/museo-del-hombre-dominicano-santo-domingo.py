"""Museo del Hombre Dominicano, Plaza de la Cultura, Santo Domingo. José Antonio Caro Álvarez, opened 12 October 1973
(EcuRed); four floors (El Caribe).

Measured: the plan, from OpenStreetMap, which matches the roof in Esri World Imagery (66 x 49 m with notched corners);
the rows of rooflights and the roof strips, from the same imagery. From photographs (Flickr, Wikimedia Commons, two
adjoining sides and the entrance portico): the white top floor carried out over tall piers, rounded bays between the
piers on the floor below it, a two-storey glazed portico at the bottom, plain full-height blocks in the corners.
Estimated: all heights, from the storeys, the people-sized statue and the shadow; the pier spacing. The bays are seen on
two sides only and are drawn alike on all four.
`along` runs with the long sides (bearing 74), `out` runs to its right, south-southeast, both from the pin.
"""


def draw(h):
    s = h.site(74.4)
    part, box = h.part, s.box
    outline = s.ring([(-22.5, -24.6), (23.3, -24.5), (23.3, -19.1), (29.6, -19.1), (29.6, -12.2), (33.2, -12.2), (33.1, 12.6),
                      (29.2, 12.6), (29.2, 17), (22.2, 17), (22.2, 24.3), (-25.1, 24.2), (-25.1, 19.5), (-29.2, 19.5),
                      (-29.2, 10.8), (-33.2, 10.8), (-33.1, -12.6), (-30, -12.6), (-30, -17.7), (-22.5, -17.7)])
    p = [part(box(-26, 26, -18, 18), 0, 7.6),                                  # glazed hall behind the piers
         part(box(-29.5, 29.5, -11.5, 10.5), 0, 7.6),
         part(box(-22.5, 22.5, -21.6, 21.4), 7.6, 12),                         # third floor, set back
         part(box(-30.2, 30.2, -12, 10.8), 7.6, 12),
         part(outline, 12, 16.6)]                                              # the overhanging top floor
    # Plain blocks in the four corners, from the ground up.
    for a0, a1, o0, o1 in ((23.3, 29.6, -19.1, -12.2), (22.2, 29.2, 12.6, 17), (-29.2, -25.1, 10.8, 19.5), (-30, -22.5, -17.7, -12.6)):
        p.append(part(box(a0, a1, o0, o1), 0, 17.2))
    # Piers and rounded bays: the long sides, then the short ones.
    n = 7
    for o0, o1, oc in ((-24.2, -21.4, -21.9), (21.2, 23.9, 21.7)):
        a0, a1 = (-22, 22.8) if o0 < 0 else (-24.6, 21.7)
        st = (a1 - a0 - .9) / n
        for i in range(n + 1):
            p.append(part(box(a0 + i * st, a0 + i * st + .9, o0, o1), 0, 12))
        for i in range(n):
            p.append(part(s.circle(a0 + .45 + (i + .5) * st, oc, 1.9, 16), 8.4, 11.4))
    n = 4
    for a0, a1, ac in ((-32.8, -30, -30.5), (30, 32.8, 30.5)):
        o0, o1 = (-12.4, 10.6) if a0 < 0 else (-12, 12.4)
        st = (o1 - o0 - .9) / n
        for i in range(n + 1):
            p.append(part(box(a0, a1, o0 + i * st, o0 + i * st + .9), 0, 12))
        for i in range(n):
            p.append(part(s.circle(ac, o0 + .45 + (i + .5) * st, 1.9, 16), 8.4, 11.4))
    # On the roof: the wall between the strips, plant, four rows of rooflights, the light scoop on the east.
    p.append(part(box(-22, 23, -15.6, -15), 16.6, 17.2))
    p.append(part(box(-22.5, -17.5, -12.5, -6), 16.6, 18))
    p.append(part(box(-22.5, -14, 4, 12), 16.6, 17.8))
    for a in (-9, -2.8, 3.4, 9.6):
        p.append(part(box(a, a + 1.6, -9, 1), 16.6, 17.2))
    p.append(part(box(24.5, 32.6, 4.5, 11), 16.6, 18.2, 1.4, 'hipped'))
    mark = ['###########',
            '#.##.##.###',
            '###########',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.']
    return {'o': [outline], 'p': p, 'v': 205, 'g': mark}
