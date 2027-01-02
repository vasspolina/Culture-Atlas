"""Museo Paparella Treccia Devlet, Pescara: Villa Urania, a small villa on one floor with a portico of four columns
carrying a terrace, and a narrow upper floor under a gable, like a temple set on the house.

Plan: the region's building survey (Regione Abruzzo, 1:5,000, stereo survey of 2001 to 2005), 15 by 15 m. It agrees with
the region's aerials of 2010, 2018 and 2022, which show the roofs: a low hipped roof round three sides, the gabled roof
of the upper floor running from front to back, a flat terrace in a notch at the rear. OpenStreetMap's outline is about
2 m too narrow and 1 m off. Heights were solved from one front photograph with the survey's width as the scale: eaves
5.2 m, terrace 5.5 m, eaves of the upper floor 8.5 m, ridge 10 m (give or take half a metre). The survey gives the house
a single height of 7.5 m, which lies between the two roofs. Photographs seen: the front and the east corner (the
museum's own site, usalavaligia.com, Ilpomeriggio). Estimated: the slope of the low roof, the height of the rear terrace
and the depth of the portico (2 m). Left out: balustrades, urns, statue, mouldings.
`along` runs north-east along the front; `out` runs south-east, towards the garden gate.
"""
B = 48


def draw(h):
    s = h.site(B, 42.472541, 14.208315)
    part = h.part

    def lean(pts, low, high, turn):        # a roof plane falling towards B + turn
        q = part(s.ring(pts), low, high, round(high - low, 2), 'skillion')
        q[5] = (B + turn) % 360
        return q

    a0, a1, o0, o1 = -7.7, 7.1, -10.5, 4.0          # the walls
    u0, u1, n = -3.35, 2.75, -6.6                     # the upper floor, and the notch behind it
    E0, E1, F0, F1 = a0 - .4, a1 + .4, o0 - .4, o1 + .4
    e, t = 5.2, 6.5
    left, right = u0 - E0, E1 - u1
    p = [part(s.box(a0, a1, o0, o1), 0, e),
         # the low roof round the sides
         lean([(E0, F0), (u0, F0 + left), (u0, F1 - left), (E0, F1)], e, t, 180),
         lean([(E0, F1), (u0, F1 - left), (u0, F1)], e, t, 90),
         lean([(E0, F0), (u0, F0 + left), (u0, F0)], e, t, 270),
         lean([(E1, F0), (u1, F0 + right), (u1, F1 - right), (E1, F1)], e, t, 0),
         lean([(E1, F1), (u1, F1 - right), (u1, F1)], e, t, 90),
         lean([(E1, F0), (u1, F0 + right), (u1, F0)], e, t, 270),
         # the upper floor
         part(s.box(u0, u1, n, o1), e, 8.5),
         part(s.box(u0 - .3, u1 + .3, n - .2, o1 + .4), 8.4, 10, 1.5, 'gabled'),
         # the portico: floor, columns, terrace
         part(s.box(-3.5, 2.9, o1, o1 + 2.3), 0, .7),
         part(s.box(-3.7, 3.1, o1, o1 + 2.5), 4.5, 5.5)]
    for a in (-3.15, -1.25, .65, 2.55):
        p.append(part(s.circle(a, o1 + 1.95, .22, 12), .7, 4.5))
    # steps up to the portico at its side
    for k in range(3):
        p.append(part(s.box(2.9, 4.2 - .4 * k, o1 + .2, o1 + 1.9), 0, .2 * (k + 1)))
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#.#.#...',
            '..#######..',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the gate, a little from the east.
    return {'o': [s.box(a0, a1, o0, o1)], 'p': p, 'v': 330, 'g': mark}
