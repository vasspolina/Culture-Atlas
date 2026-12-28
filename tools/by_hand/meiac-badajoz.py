"""Museo Extremeno e Iberoamericano de Arte Contemporaneo (MEIAC), Badajoz: a windowless-looking brick drum under a
low metal dome, by Jose Antonio Galea, who was given the work in 1989 and kept the panoptic form of the prison that
stood here; opened on 9 May 1995.

A covered walk runs south from the drum, between two pools, to a square brick block (the museum's library) with a
ring wall round a glass roof light. Long low glass roofs on both sides of the drum light the rooms under the terrace.

Sources: photographs on Wikimedia Commons ("Badajoz - Museo Extremeno e Iberoamericano de Arte Contemporaneo (MEIAC) 1",
the same title "2", and "MEIAC (art museum)"); the IGN's aerial photograph (PNOA); the Spanish Catastro's building
parts; the IGN's lidar surface model. Measured: the drum's two circles and the block's sides (Catastro), the drum's wall
17 m, the top of the dome 25.5 m, the block 12.7 m and its ring 16.5 m (lidar, 2.5 m cells). Estimated: the covered
walk (its place from the aerial, its height from the photograph) and the low glass roofs' heights.

Frame: h.site(90) at the pin: `along` runs east, `out` runs south, in metres.
"""


def draw(h):
    s = h.site(90)
    P = h.part
    a, o = -23.2, 8.8          # centre of the drum
    c, d = -26.6, 79.0         # centre of the ring on the library's roof
    p = [
        P(s.circle(a, o, 14.8, 48), 0, 17),
        P(s.circle(a, o, 10.4), 17, 18.2),
        P(s.circle(a, o, 11.0, 40), 18.2, 25, 6.8, 'dome'),
        P(s.circle(a, o, 2.6, 16), 24.4, 25.6),
        # covered walk: a wall, and a roof reaching out on both sides of it
        P(s.box(-24.3, -23.5, 25.0, 66.0), 0, 3.8),
        P(s.box(-26.4, -21.4, 23.0, 66.5), 3.8, 4.3),
        # the library block
        P(s.box(-36.2, -13.4, 68.4, 91.0), 0, 12.7),
        P(s.arc(c, d, 7.0, 7.6, 0, 180), 12.7, 16.5),
        P(s.arc(c, d, 7.0, 7.6, 180, 360), 12.7, 16.5),
        P(s.box(c - 4.9, c + 4.9, d - 4.9, d + 4.9), 12.7, 15.2, 2.2, 'pyramidal'),
    ]
    # low glass roofs beside the drum, each a long run with a return at both ends
    for x0, x1, r0, r1 in ((-46.3, -42.5, -42.5, -37.5), (-3.8, 0.0, -9.0, -3.8)):
        p.append(P(s.box(x0, x1, -6.5, 23.8), 0, 2.6, 1.8, 'hipped'))
        p.append(P(s.box(r0, r1, -6.5, -2.5), 0, 2.6, 1.8, 'hipped'))
        p.append(P(s.box(r0, r1, 20.0, 23.8), 0, 2.6, 1.8, 'hipped'))
    return {
        'o': [s.circle(a, o, 14.8, 48), s.box(-26.4, -21.4, 23.0, 66.5), s.box(-36.2, -13.4, 68.4, 91.0)],
        'p': p,
        'v': 35,
        'g': [
            '....###....',
            '..#######..',
            '.#########.',
            '...........',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
