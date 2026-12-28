"""Atelier-Museu Julio Pomar, Rua do Vale 7, Lisbon: an old warehouse remodelled by Alvaro Siza Vieira, open since 5 April 2013.

A plain white hall under one tiled gable along the street, with Siza's enclosed stair climbing its south end over the entrance yard,
the arched yard gate beside it and a lower office wing at the back.
Plan: the architect's first-floor plan (Divisare), scaled by the floor area written on it and set on OpenStreetMap's outline, which it
fits to about 1 m; the levels on it put the gallery floor 4 m above the yard. Heights are estimated from there and from Joao Morgado's
photographs: eaves 7.2 m, ridge 10.4 m, lift end of the stair 9.4 m, gate 5.6 m. The street climbs to the north; the drawing is level.
`along` runs almost north up the street (bearing 353.2), `out` runs almost east to the street, from 38.711284 N, 9.150449 W.
"""

WEST = 263.2      # the way the back wing's roof falls


def draw(h):
    s = h.site(353.2, 38.71128425, -9.15044915)
    p = [h.part(s.ring([(-11.3, 9.7), (11.9, 9.7), (10.2, -4.8), (-10.2, -4.8)]), 0, 10.4, 3.2, 'gabled')]
    # The office wing, its roof running on from the hall's back eaves
    q = h.part(s.box(2.7, 10.2, -9.9, -4.8), 0, 7.2, 1.5, 'skillion')
    q[5] = WEST
    p.append(q)
    # The stair: the lift end stands on the ground, the flights rise clear of the yard towards the street
    p.append(h.part(s.box(-12.8, -10.2, -4.8, -1), 0, 9.4))
    n = 6
    for i in range(n):
        o0, o1 = -1 + 8 * i / n, -1 + 8 * (i + 1) / n
        p.append(h.part(s.box(-12.9, -10.7, o0, o1), round(.3 + 3.6 * i / n, 2), 6.1 if i < 3 else (6.5 if i == 3 else 7)))
    # The yard gate: two piers and the wall over the opening
    p += [h.part(s.box(-15.9, -15.2, 9.1, 9.7), 0, 5.6), h.part(s.box(-12.1, -11.3, 9.1, 9.7), 0, 5.6), h.part(s.box(-15.2, -12.1, 9.1, 9.7), 4.2, 5.6)]

    o = [(-11.3, 9.7), (11.9, 9.7), (10.2, -4.8), (10.2, -9.9), (2.7, -9.9), (2.7, -4.8), (-12.8, -4.8), (-12.9, 7), (-11.3, 7)]
    # The hall's end and the stair climbing to the street, over the yard.
    mark = ['...#.......',
            '..###......',
            '#######....',
            '#########..',
            '###########',
            '##########.',
            '########...',
            '######.....',
            '####.......',
            '###........']
    return {'o': [s.ring(o)], 'p': p, 'v': 315, 'g': mark}
