"""Museo Civico Giovanni Fattori, Livorno: Villa Mimbelli, a tall detached block of three storeys with a balustrade round its low roof, a small
belvedere on top, a columned porch on the short south-west side and a terrace with steps before the three arched doors of the long south-east side.

Measured, from Tuscany's open data: the walls (building survey of 2010, 26.8 by 20.7 m; the 2016 and 2019 aerials lean about 3 m west and agree in size)
and the heights (2021 1 m surface model), counted from the forecourt, 6.4 m above the sea: balustrade 21.4, foot of the belvedere about 23.
The belvedere's plan is from the two aerials, set back for their lean; its middle part, 28 m, from its shadow in 2016 and the surface model.
From photographs seen (the long side straight on, both short sides, three corners): storey lines, porch, canopy, steps; sizes good to about 0.5 m.
Left out: the garden, the lamps, and the Granai, a separate long building in the same park where the museum holds temporary shows.

`along` runs north-east (bearing 61.6), `out` south-east to the forecourt.
"""


def draw(h):
    s = h.site(61.6, 43.5354, 10.305833)
    b, part = s.box, h.part
    a0, a1, o0, o1 = -14, 12.8, -10.3, 10.4
    c = .75                                             # the cornice stands out this far
    p = [part(b(a0, a1, o0, o1), 0, 20.2), part(b(a0 - c, a1 + c, o0 - c, o1 + c), 20.2, 21.4),
         part(b(a0, a1, o0, o1), 21.4, 24.2, 2.8, 'hipped'),
         # belvedere: a raised middle between two small terraces
         part(b(-7.6, 7.4, -2.1, 2), 21.4, 24.4), part(b(-4.2, 2.8, -2.1, 2), 24.4, 27.2), part(b(-4.5, 3.1, -2.4, 2.3), 27.2, 28, .8, 'hipped')]
    # terrace and steps to the forecourt
    p += [part(b(-9.2, 8.5, o1, 12.3), 0, 1.1), part(b(-9.7, 9, o1, 13.3), 0, .5)]
    # porch: steps, pairs of columns, balcony
    p += [part(b(a0 - 3, a0, -5.2, 5.3), 0, 1.1), part(b(a0 - 4, a0, -5.7, 5.8), 0, .5)]
    p += [part(s.circle(a0 - 2.2, o, .36, 12), 1.1, 6.5) for o in (-4.6, -3.4, -1.6, 1.7, 3.5, 4.7)]
    p.append(part(b(a0 - 2.8, a0, -5.2, 5.3), 6.5, 8.2))
    # iron canopy on the north-east side
    p += [part(b(a1, a1 + 3.2, -4.6, 4.6), 5, 5.3)] + [part(b(a1 + 2.8, a1 + 3, o - .1, o + .1), 0, 5) for o in (-4.4, -1.5, 1.5, 4.4)]
    return {'o': [b(a0, a1, o0, o1)], 'p': p, 'v': 5,
            'g': ['....###....',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '###.#.#.###',
                  '#.#.#.#.#.#',
                  '###.#.#.###']}
