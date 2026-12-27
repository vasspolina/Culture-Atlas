"""Sint Maarten National Heritage Foundation & Museum, Front Street 7, Philipsburg.

A plain two-storey house in the lane between Front Street and the boardwalk. Sources: OpenStreetMap's
outline, which names it, 15.2 by 9.1 m, with a hipped metal roof; the museum's own site, whose photographs and map show
the entrance in the lane; In Your Pocket's photograph of the front (a white ground floor, a wooden upper floor behind a
railed balcony on brackets); Esri's aerial view, which shows the lane and the ridge running the length of the house.
Measured: the plan. Estimated from the photographs, scaled by the door: the balcony (3 m up, 1.2 m deep), the eaves (5.8 m)
and the ridge (7.6 m). No photograph shows the roof from the ground. The shop on Front Street that carries the same roof
on to the street is another building and is left out.
`along` runs from the sea end towards Front Street; `out` runs from the house into the lane, to the southeast.
"""


def draw(h):
    s = h.site(40.5, 18.0215381, -63.0425884)
    part = h.part
    a0, a1, o0, o1 = -7.7, 7.5, -4.6, 4.5
    p = []
    p.append(part(s.box(a0, a1, o0, o1), 0, 3.0))                                             # the ground floor
    p.append(part(s.box(a0, a1, o0, o1), 3.0, 5.7))                                           # the upper floor
    p.append(part(s.box(a0 - 0.3, a1, o0 - 0.3, o1 + 0.5), 5.7, 7.6, 1.8, 'hipped'))          # the roof
    p.append(part(s.box(a0, a1, o1, o1 + 1.2), 2.85, 3.05))                                   # the balcony
    p.append(part(s.box(a0, a1, o1 + 1.1, o1 + 1.2), 3.95, 4.05))                             # its rail
    n = 12
    for i in range(n + 1):
        a = a0 + 0.05 + (a1 - a0 - 0.1) * i / n
        p.append(part(s.box(a - 0.05, a + 0.05, o1 + 1.1, o1 + 1.2), 3.05, 3.95))
    p.append(part(s.box(0.2, 2.9, o1, o1 + 0.12), 1.9, 2.6))                                  # the sign
    mark = ['...#####...',
            '.#########.',
            '###########',
            '.#.##.##.#.',
            '.#.##.##.#.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '.#.##.#..#.',
            '.####.#..#.',
            '.####.####.']
    return {'o': [s.box(a0, a1, o0, o1)], 'p': p, 'v': 325, 'g': mark}
