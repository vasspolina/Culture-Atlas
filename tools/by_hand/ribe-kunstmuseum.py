"""Ribe Kunstmuseum: the red brick villa between Sct. Nicolaj Gade and the museum garden, with curled gables.

Measured: the plan, OpenStreetMap's outline (37 x 12.7 m); the lower north-western part and the three cross gables are placed from
Esri's aerial and the photographs. Read off square-on photographs of the street front (vestermarkribe.dk) and the garden front
(vadehavskysten.dk) against the 27.4 m length of the main part: eaves 6.8 m, ridge 11 m (allowing for its distance), street
gables 11.3 m, garden gable 12.9 m, lower part 5.7 and 9.7 m. The curled gables are drawn as stepped shapes; obelisks, balls,
chimneys, the door frame and the glass strip along the ridge are left out. The garden wall is not drawn.
`along` runs down the street to the south-east (bearing 136.6), `out` to the garden, south-west.
"""


def draw(h):
    B = 136.6
    s = h.site(B, 55.329218, 8.767522)
    p = []
    o0, o1, W, D, E = -10.2, 2.5, -15.7, -6, 21.4
    m = (o0 + o1) / 2

    def plane(a0, a1, q0, q1, base, top, drop, down):
        q = h.part(s.box(a0, a1, q0, q1), base, top, drop, 'skillion')
        q[5] = round(down % 360, 1)
        p.append(q)

    def roof(a0, a1, eave, ridge):
        p.append(h.part(s.box(a0, a1, o0, o1), 0, eave))
        plane(a0, a1, o0, m, eave, ridge, ridge - eave, B - 90)
        plane(a0, a1, m, o1, eave, ridge, ridge - eave, B + 90)
    roof(D, E, 6.8, 11)
    roof(W, D, 5.7, 9.7)
    # End gables: each step is (half width, from, to).
    for a0, a1, k in ((E - .5, E, 0), (D - .1, D + .4, 0), (W, W + .5, -1.2)):
        for w, z0, z1 in ((6.35, 0, 8), (5.7, 8, 8.7), (4.2, 8.7, 9.9), (3.2, 9.9, 10.7), (2.1, 10.7, 11.5), (.9, 11.5, 12.1)):
            p.append(h.part(s.box(a0, a1, m - w, m + w), z0 if z0 == 0 else z0 + k, z1 + k))
    # Two gables on the street with small roofs running back to the ridge.
    for c in (0, 11.3):
        for w, z0, z1 in ((1.6, 6.8, 9.2), (1.3, 9.2, 9.9), (.8, 9.9, 10.7), (.45, 10.7, 11.3)):
            p.append(h.part(s.box(c - w, c + w, o0, o0 + .4), z0, z1))
        plane(c - 1.6, c, o0 + .4, m, 6.8, 10.1, 1.4, B + 180)
        plane(c, c + 1.6, o0 + .4, m, 6.8, 10.1, 1.4, B)
    # The big gable on the garden with its cross roof.
    c = 8
    for w, z0, z1 in ((3.3, 0, 9.4), (4.5, 6.8, 8), (3.9, 8, 8.7), (2.9, 9.4, 9.9), (2.3, 9.9, 10.7), (1.7, 10.7, 11.6), (1, 11.6, 12.3), (.6, 12.3, 12.9)):
        p.append(h.part(s.box(c - w, c + w, o1 - .3, o1 + .2), z0, z1))
    plane(c - 4.2, c, m, o1 - .3, 6.8, 11, 4.2, B + 180)
    plane(c, c + 4.2, m, o1 - .3, 6.8, 11, 4.2, B)
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '#..#####..#',
            '##.#.#.#.##',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#']
    # From the garden, looking north-east at the big gable.
    return {'o': [s.box(W, E, o0, o1)], 'p': p, 'v': 40, 'g': mark}
