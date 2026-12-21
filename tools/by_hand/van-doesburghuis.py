"""Van Doesburghuis (Villa Van Doesburg), 29 rue Charles Infroit, Meudon-Val-Fleury (Theo van Doesburg, designed
1927 to 1929, built 1929 to 1930; listed monument historique 1965; Nelly van Doesburg lived there until 1975, now a
residency for Dutch artists).

A small white rendered concrete house made of two interlocking cubes under a flat roof terrace. The garden end, to
the north-east, is the studio: a double-height room behind two large steel-framed windows, raised over an open,
covered space on pilotis (a middle column and corner columns). The living block runs back from it to the street end,
to the south-west, where the lower part of the facade stands forward of the upper one, a garage door opens at the
right, a small canopy shades the upper door, and a tall wall fin closes the court at the right. A railing runs round
the roof terrace; a stair leads up to it.

Sources: the OpenStreetMap footprint (way 138232337, named Villa Van Doesburg, architect Theo van Doesburg, from the
cadastre), which the plan follows; two 1930 photographs on Wikimedia Commons ("La maison Van Doesburg Meudon 1 and
2": the street front with its left side, and the studio front on the garden with its north-west side); the French
Wikipedia article (studio house, roof terrace reached by stairs). No heights or dimensions are published that I found:
the plan is 13.5 by 8 m from the footprint; all heights are estimated from the photographs (garage door, window
bands, the clear height under the studio): about 2.6 m under the studio, roof terrace at about 7.6 m on the living
block and 8.2 m on the studio, the railing about 1 m above. The depth of the open space under the studio is a guess.

`along` runs north-east (bearing 34), from the street end to the garden end; `out` runs south-east, across the house.
"""


def draw(h):
    s = h.site(34, 48.806358, 2.244809)
    P = h.part
    o = s.ring([(8.2, 3.0), (8.4, -4.8), (-5.1, -5.0), (-5.3, -0.9), (-4.1, -0.8), (-4.1, 2.7), (0.6, 2.9),
                (1.5, 2.8)])
    p = [
        P(s.box(-4.1, 4.4, -5.0, 2.9), 0, 7.6),           # living block, street end
        P(s.box(-5.3, -4.1, -5.0, -0.9), 0, 4.6),         # the lower front, standing forward of the upper one
        P(s.box(4.4, 5.0, -4.9, 2.95), 0, 2.6),           # back wall of the open space under the studio
        P(s.box(4.4, 8.3, -4.9, 3.0), 2.6, 8.2),          # studio, double height, on pilotis
        P(s.box(7.9, 8.3, -4.9, -4.5), 0, 2.6),           # pilotis: west corner
        P(s.box(7.9, 8.3, 2.6, 3.0), 0, 2.6),             # east corner
        P(s.box(7.9, 8.3, -1.2, -0.8), 0, 2.6),           # middle column
        P(s.box(4.4, 4.8, -4.9, -4.5), 0, 2.6),           # column at the side, under the studio's front edge
        P(s.box(-5.7, -4.7, -1.6, 0.4), 5.4, 5.55),       # canopy over the upper door, street front
        P(s.box(-5.6, -4.1, 2.9, 3.2), 0, 5.4),           # wall fin closing the court beside the garage
        # roof railing: thin rails round the terrace of the living block
        P(s.box(-4.1, 4.4, -5.0, -4.95), 7.6, 8.6),
        P(s.box(-4.1, -4.05, -5.0, 2.9), 7.6, 8.6),
        P(s.box(-4.1, 4.4, 2.85, 2.9), 7.6, 8.6),
    ]
    g = [
        '...........',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '###########',
        '#....#....#',
        '#....#....#',
        '#....#....#',
    ]
    return {'o': [o], 'p': p, 'v': 214, 'g': g}
