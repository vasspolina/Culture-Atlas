"""Lusaka National Museum, Nasser Road at Independence Avenue, Lusaka (opened 1996).

From photographs of the south front with "LUSAKA NATIONAL MUSEUM" lettered over its doors and the freedom statue
before it (Alamy/Xinhua 2025, Alchetron, Real Journey Travels, Infobwana and others) and Esri's aerial view. A square
box: a blank upper storey, with a middle third of tall fins, overhangs a glazed ground floor that stands back behind
columns on a low plinth with wide steps; a square rooflight rises a little from the middle of the roof.

Plan: OpenStreetMap's named outline (way 288801150), 49 m square, which the aerial view bears out (taken from the
south-west, so the roof lies 2 m off the walls); the rooflight, 24 m square, is from the aerial view. Height: the
front is 49 m wide and 0.285 times as tall in two square-on photographs, so 14 m above the forecourt: plinth about
1.6 m (ten steps), ground floor to 5.6 m, upper storey above. The rooflight shows only as a low shape over the roofline in one
distant photograph: its 2.5 m is an estimate. Whether the ground floor stands back on the north side too is not in
any photograph.
`along` runs east with the front, `out` south towards the forecourt and the statue.
"""


def draw(h):
    s = h.site(81)
    part = h.part
    A0, A1, O0, O1 = -19.0, 29.5, -35.0, 13.5
    p = [
        part(s.box(A0, A1, O0, O1), 0, 1.6),                            # plinth
        part(s.box(-3, 13.5, O1, O1 + 4.5), 0, 0.8),                    # steps
        part(s.box(-3, 13.5, O1, O1 + 2.2), 0.8, 1.6),
        part(s.box(A0 + 3, A1 - 3, O0 + 3, O1 - 3), 1.6, 5.6),          # glazed ground floor
        part(s.box(A0, A1, O0, O1), 5.6, 14.0),                         # the upper storey
    ]
    n = 8
    for i in range(n + 1):
        a = A0 + 0.6 + (A1 - A0 - 1.2) * i / n
        p.append(part(s.box(a - 0.3, a + 0.3, O1 - 0.9, O1 - 0.3), 1.6, 5.6))
    ca, co = (A0 + A1) / 2, (O0 + O1) / 2
    p.append(part(s.box(ca - 12, ca + 12, co - 12, co + 12), 14.0, 15.3))
    p.append(part(s.box(ca - 10.5, ca + 10.5, co - 10.5, co + 10.5), 15.3, 16.5))
    mark = ['###########',
            '###########',
            '####.#.####',
            '####.#.####',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [s.box(A0, A1, O0, O1)], 'p': p, 'v': 351, 'g': mark}
