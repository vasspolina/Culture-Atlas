"""Museo Correale di Terranova, Sorrento: the Correale family's villa, a plastered block with a double loggia of six arches.

The plan is OpenStreetMap's (ways 749281632, 1089901189 and 749281625), checked against the Esri satellite picture of
November 2025 once its lean is taken off. Seen on the museum's own drone photographs (museocorreale.it), on a square-on
photograph of the street front (tripea.it) and others: two pavilions of three storeys, three bays of arches between them on
two levels with a terrace on top, the upper wall set back behind it, one hipped tile roof over all, and low terraces on both
sides of the front along the street.
Estimated: all heights, scaled from the front photograph with the 17.3 m between the pavilions read on the satellite
picture: first floor 6.6 m, second floor 13.1 m, eaves 18.2 m. The roof's rise (3.7 m) is judged by eye. The low side wing
at the north end is taken from the map at the terrace's height. The square cut in the back slope of the roof is left out.
`along` runs south-south-east down the street front, `out` towards the street; both start near the middle of the house.
"""


def draw(h):
    s = h.site(153.7, 40.628775, 14.380995)
    p = []

    def box(a0, a1, o0, o1, base, top):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def slope(pts, low, high, down):
        q = h.part(s.ring(pts), low, high, high - low, 'skillion')
        q[5] = down % 360
        p.append(q)

    A0, A1, B, F = -20.9, 11.9, -10.1, 8.5      # ends, garden front, pavilion front
    L0, L1, R = -14.0, 3.4, 6.6                  # inner sides of the pavilions, the wall set back between them
    F1, F2, E, T = 6.6, 13.1, 18.2, 21.9         # floors, eaves, ridge
    body = [(A0, B), (A1, B), (A1, F), (L1, F), (L1, R), (L0, R), (L0, F), (A0, F)]
    p.append(h.part(s.ring(body), 0, E - 0.5))
    # The cornice and the hipped roof, its front slope notched over the terrace.
    a0, a1, b, f, l0, l1, r = A0 - .5, A1 + .5, B - .5, F + .5, L0 + .5, L1 - .5, R + .5
    p.append(h.part(s.ring([(a0, b), (a1, b), (a1, f), (l1, f), (l1, r), (l0, r), (l0, f), (a0, f)]), E - 0.5, E))
    m, k0, k1 = (b + f) / 2, a0 + 7.6, a1 - 7.6
    slope([(a0, f), (l0, f), (l0, r), (l1, r), (l1, f), (a1, f), (k1, m), (k0, m)], E, T, 243.7)
    slope([(a0, b), (k0, m), (k1, m), (a1, b)], E, T, 63.7)
    slope([(a0, b), (a0, f), (k0, m)], E, T, 333.7)
    slope([(a1, b), (k1, m), (a1, f)], E, T, 153.7)
    # The double loggia: four piers, two slabs, and round arches in steps.
    P = [(-15.2, -13.8), (-9.2, -7.6), (-3.0, -1.4), (3.2, 4.6)]
    front, back = 9.2, 8.5
    for x0, x1 in P:
        box(x0, x1, back, front, 0, F2)
    for floor, spring in ((F1, 3.8), (F2, 9.9)):
        box(-15.2, 4.6, back, front, floor - 0.6, floor)
        for (_, x0), (x1, _) in zip(P, P[1:]):
            for w, z in ((0.35, 0.9), (1.05, 1.65)):
                box(x0, x0 + w, back, front, spring + z, floor - 0.6)
                box(x1 - w, x1, back, front, spring + z, floor - 0.6)
    box(L0, L1, R, back, F1 - 0.4, F1)
    box(L0, L1, R, back, F2 - 0.4, F2)
    # The low terraces along the street, and the low wing at the north end.
    north = [(-27.2, -6.9), (A0, -6.9), (A0, F), (-15.2, F), (-15.2, 9.6), (-17.0, 11.7), (-27.2, 11.7)]
    south = [(4.6, F), (A1, F), (22.4, F), (22.4, 13.0), (6.4, 13.0), (4.6, 10.2)]
    p.append(h.part(s.ring(north), 0, F1))
    p.append(h.part(s.ring(south), 0, F1))
    outline = [(-27.2, -6.9), (A0, -6.9), (A0, B), (A1, B), (A1, F), (22.4, F), (22.4, 13.0), (6.4, 13.0), (4.6, 10.2),
               (4.6, front), (-15.2, front), (-15.2, 9.6), (-17.0, 11.7), (-27.2, 11.7)]
    # Its mark: the two pavilions and the arches between them.
    mark = ['.#########.',
            '###########',
            '#.#######.#',
            '###########',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###########',
            '###.#.#.###',
            '###.#.#.###']
    # From the street, square to the front.
    return {'o': [s.ring(outline)], 'p': p, 'v': 64, 'g': mark}
