"""Brouwersgracht 276, Amsterdam: the former weights and measures office (national monument 822), now the Mondriaan Fonds.

Plan: OpenStreetMap's outline, 20.5 by 31 m. Heights: the Dutch survey 3D BAG (pand 0363100012173474): eaves at 6.0 m, ridge at
10.5 m, a front range 12.8 m deep and a wing 10 m wide along the southeast side under hipped roofs, the front one with
a flat top 3 m wide, the rest at 3.9 m.
The front is from a photograph (Commons, "Amsterdam Brouwersgracht 276"): one tall storey, a door at each end and five windows
between them in white surrounds, a cornice, a parapet solid at the ends and the middle and open between, and the arms with two lions.
Estimated from that photograph: the widths and heights within the front.
`along` runs northwest with the canal from the southeast corner, `out` runs into the building.
"""


def draw(h):
    s = h.site(312.4, 52.382908, 4.884654)
    part, box = h.part, s.box
    W, D, F, eave, ridge = 20.5, 30.8, 12.8, 6.0, 10.5
    p = [part(s.ring([(0, 0), (W, 0), (W, F), (9.9, F), (9.9, D), (0, D)]), 0, eave),
         part(box(9.9, W, F, D), 0, 3.9),
         part(box(5, 15.5, 5, 7.9), eave, ridge)]
    # The roof, plane by plane as surveyed: each falls towards the bearing given, from the flat top or the wing's ridge.
    for ring, falls in (([(0, 0), (W, 0), (15.5, 5), (5, 5)], 222.4),
                        ([(W, 0), (W, F), (15.5, 7.9), (15.5, 5)], 312.4),
                        ([(W, F), (9.9, F), (5, 7.9), (15.5, 7.9)], 42.4),
                        ([(0, 0), (5, 5), (5, 25.9), (0, D)], 132.4),
                        ([(9.9, F), (9.9, D), (5, 25.9), (5, 7.9)], 312.4),
                        ([(0, D), (5, 25.9), (9.9, D)], 42.4)):
        q = part(s.ring(ring), eave, ridge, ridge - eave, 'skillion')
        q[5] = falls
        p.append(q)
    end, bay = 3.9, (W - 7.8) / 5
    p.append(part(box(end, W - end, -0.12, 0), 0, 1.2))                      # the plinth
    for a in (0, W - end):
        p.append(part(box(a, a + end, -0.2, 0), 0, 5.0))                     # the end bays stand forward
    def surround(mid, wide, low, top, at):
        for x in (mid - wide / 2 - 0.35, mid + wide / 2):
            p.append(part(box(x, x + 0.35, at - 0.2, at), low, top))
        p.append(part(box(mid - wide / 2 - 0.5, mid + wide / 2 + 0.5, at - 0.25, at), top, top + 0.4))
    for i in range(5):
        surround(end + bay * (i + 0.5), 1.2, 1.2, 4.2, 0)
    for mid in (end / 2, W - end / 2):
        surround(mid, 1.8, 0, 4.3, -0.2)
    p.append(part(box(0, W, -0.3, 0), 5.0, 5.6))                             # the white band and the cornice
    p.append(part(box(0, W, -0.75, 0.2), 5.6, eave))
    # The parapet.
    lo, hi, c = eave, 7.1, W / 2
    for a, b in ((0, end), (c - 1.9, c + 1.9), (W - end, W)):
        p.append(part(box(a, b, -0.3, 0), lo, hi))
    for a, b in ((end, c - 1.9), (c + 1.9, W - end)):
        p.append(part(box(a, b, -0.3, 0), lo, lo + 0.2))
        p.append(part(box(a, b, -0.3, 0), hi - 0.2, hi))
        n = 5
        for i in range(1, n):
            x = a + (b - a) * i / n
            p.append(part(box(x - 0.08, x + 0.08, -0.22, -0.08), lo + 0.2, hi - 0.2))
    # The arms: a shield under a crown between two lions.
    p.append(part(box(c - 1.2, c + 1.2, -0.4, 0.1), hi, hi + 0.2))
    p.append(part(box(c - 0.35, c + 0.35, -0.35, 0), hi + 0.2, hi + 1.1))
    p.append(part(s.circle(c, -0.17, 0.3, 10), hi + 1.1, hi + 1.5))
    for e in (-1, 1):
        x = c + e * 0.75
        p.append(part(box(x - 0.25, x + 0.25, -0.35, 0), hi + 0.2, hi + 1.0))
        p.append(part(s.circle(x - e * 0.1, -0.17, 0.25, 8), hi + 1.0, hi + 1.4))
    mark = ['....###....',
            '...#####...',
            '###########',
            '#.#.###.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#######.#']
    return {'o': h.mapped['o'], 'p': p, 'v': 22, 'g': mark}
