"""Parque dos Poetas, Oeiras: the Templo da Poesia, the park's own hall and gallery, a white block with a round lantern on its roof.

The record is a sculpture park of over 20 hectares; this is the one public building that belongs to it (OpenStreetMap maps it as a
museum by that name). Plan: OpenStreetMap's outline and parts, checked against two aerials (Esri, and one printed by Observador).
Heights are estimated from two aerial photographs of the north side in the council's 2022 prize presentation, scaled on the 33 m front:
block 17 m, lantern 25 m. Guesses: the south side, seen only from above, and how far the ground rises there.
Left out: the outside stair, the obelisk and the labyrinth beside it.
`along` runs east-north-east (bearing 75) with the north front, `out` runs south.
"""


def draw(h):
    s = h.site(75, 38.70084, -9.30171)
    a, o = 5.4, 4.1
    p = [h.part(s.box(-17.5, 16.1, -20.9, -6), 0, 17),                    # north block
         h.part(s.box(-18.5, -4.5, -6, 6), 0, 16.4),
         h.part(s.box(-18.2, -6.4, 6, 21.2), 0, 15.4),                    # roof terrace
         h.part(s.circle(a, o, 9.6, 40), 0, 14),
         h.part(s.circle(a, o, 7.8, 40), 14, 19.5),                       # the round lantern: solid foot, glass, rim
         h.part(s.circle(a, o, 6.8, 40), 19.5, 24),
         h.part(s.circle(a, o, 7.8, 40), 24, 25)]
    for i in range(16):
        t = s.circle(a, o, 7.3, 16)[i]
        x, y = s.of(t)
        p.append(h.part(s.circle(x, y, .3, 8), 19.5, 24))
    r = s.ring([(-17.5, -20.9), (16.1, -20.9), (16.1, -6), (12, -3), (15, 4), (12, 11), (5.4, 13.7), (-1.4, 10.9), (-4.5, 6), (-6.4, 6),
                (-6.4, 21.2), (-18.2, 21.2), (-18.5, -6), (-17.5, -6)])
    return {'o': [r], 'p': p, 'v': 178, 'g': [
        '.#####.....',
        '.#.#.#.....',
        '.#.#.#.....',
        '.#####.....',
        '###########',
        '###########',
        '########..#',
        '######..###',
        '####..#####',
        '###########']}
