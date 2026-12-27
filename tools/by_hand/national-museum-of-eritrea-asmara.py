"""National Museum of Eritrea, Mariam Ghimbi Street, Asmara: since 1997 in the former Comboni Sisters School for Women.

From one photograph of the entrance front (Wikimedia Commons, "Asmara, museo nazionale, ingresso.JPG") and Esri World
Imagery from above. A long brick block of two tall storeys under one low hipped roof of red tiles, with a gabled porch
over a wide arch on the street side and, cut into the back, a bay with a low flat roof. The plan (51.5 by 18.2 m) is
OpenStreetMap's outline, which the roof in the aerial view matches; the bay's place and size are read off that view.
No height is published: the eaves (9.3 m) and the porch (5.4 m, 7.0 m at its ridge) are scaled from the doorway in the
photograph, taken as 3.6 m with its surround; the roof's pitch, the height of the low bay and the porch's place at the
middle of the front are estimates.
`along` runs north up the street, `out` runs east towards it; both start at the middle of the block.
"""


def draw(h):
    s = h.site(6.8, 15.333490, 38.927201)
    part = h.part
    A, B = 25.9, 9.1
    n0, n1, nb = -5.6, 3.3, 1.5       # the bay at the back: from, to, how far in
    EAVE, RIDGE = 9.3, 13.2
    east = 96.8

    def slope(ring, down, base=EAVE, top=RIDGE):
        q = part(s.ring(ring), base, top, top - base, 'skillion')
        q[5] = round(down % 360, 1)
        return q

    # The brick walls round the bay, and the bay's flat roof.
    p = [part(s.ring([(-A, -B), (n0, -B), (n0, nb), (n1, nb), (n1, -B), (A, -B), (A, B), (-A, B)]), 0, EAVE)]
    p.append(part(s.box(n0, n1, -B, nb), 0, 4.5))
    # The tiled roof: the street slope, the back slope on either side of the bay, the two hips.
    a, b = A + 0.5, B + 0.5
    r = a - b
    p.append(slope([(-a, b), (-r, 0), (n0, 0), (n0, nb), (n1, nb), (n1, 0), (r, 0), (a, b)], east))
    p.append(slope([(n1, -b), (a, -b), (r, 0), (n1, 0)], east + 180))
    p.append(slope([(-a, -b), (n0, -b), (n0, 0), (-r, 0)], east + 180))
    p.append(slope([(a, -b), (a, b), (r, 0)], 6.8))
    p.append(slope([(-a, -b), (-a, b), (-r, 0)], 186.8))
    # The porch: two piers, the wall over the arch in three steps, and its gable to the street.
    for d in (-1, 1):
        lo, hi = sorted((d * 2.5, d * 3.2))
        p.append(part(s.box(lo, hi, B, B + 3.2), 0, 5.4))
        lo, hi = sorted((d * 1.6, d * 2.5))
        p.append(part(s.box(lo, hi, B + 2.6, B + 3.2), 4.0, 5.4))
        lo, hi = sorted((0, d * 3.8))
        p.append(slope([(lo, B), (hi, B), (hi, B + 3.9), (lo, B + 3.9)], 6.8 if d > 0 else 186.8, 5.4, 7.0))
    p.append(part(s.box(-1.6, 1.6, B + 2.6, B + 3.2), 4.8, 5.4))
    o = s.ring([(-A, -B), (A, -B), (A, B), (3.2, B), (3.2, B + 3.2), (-3.2, B + 3.2), (-3.2, B), (-A, B)])
    # Its mark: the long roof, the row of windows and the arched porch.
    mark = ['.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####',
            '####...####',
            '#.#.###.#.#',
            '###.#.#.###',
            '###.#.#.###']
    # Seen from the street: the camera looks west.
    return {'o': [o], 'p': p, 'v': 277, 'g': mark}
