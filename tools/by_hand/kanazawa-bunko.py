"""Kanagawa Prefectural Kanazawa Bunko Museum, Yokohama, beside the temple Shomyoji.

Two storehouse-like blocks, each a windowless tiled box carried forward over a recessed ground floor under a shallow hipped copper roof
with deep eaves, stand at either end of a lower middle range. The middle is hung with a square grille over the entrance, where
a curved canopy rests on two stone piers. A lean-to roof runs along the street side.
Plan: the city's PLATEAU model (Yokohama, 2024) and OpenStreetMap, which agree; roof edges from the mapping agency's aerial picture.
Measured: the city model's one height, 9.7 m, taken here as the ridges. The rest comes from fitting a camera to a photograph of the
northern block from the street, good to about half a metre: eaves 8.4 m, foot of the box 2.8 m, middle roof 7.5 m, lean-to 3.3 m.
The southern block is given the same heights as the northern one, which photographs of the entrance bear out. Guesses: the
low annexes at the northern and south-western ends (4 m), which no photograph found shows. The small square house by the street is left out for
the same reason, and the wooded hill that rises behind the museum is not drawn.
`along` runs north with the street (bearing 2), `out` runs east, to the entrance court.
"""


def draw(h):
    s = h.site(2, 35.34398, 139.6287)
    part, box = h.part, s.box
    p = []

    def add(a0, a1, o0, o1, base, top):
        p.append(part(box(a0, a1, o0, o1), base, top))

    def block(a0, a1, o0, o1):
        """One of the two blocks, by the edges of its roof: recessed ground floor, box, thin eaves and hipped roof."""
        add(a0 + 2.1, a1 - 2.1, o0 + 2.1, o1 - 2.1, 0, 2.8)
        add(a0 + 1.3, a1 - 1.3, o0 + 1.3, o1 - 1.3, 2.8, 8.1)
        p.append([[box(a0, a1, o0, o1)], 8.1, 9.7, 1.3, 'hipped', None, 0])

    block(17.3, 33.3, -20.3, 7)
    block(-23.6, 5.6, -5.4, 12.8)
    # The middle: glazed ground floor, the upper floor behind its grille, and a very shallow roof.
    add(3.5, 19.4, -6.6, 3.6, 0, 2.9)
    add(4.3, 18.6, -7, 4.6, 2.9, 7.3)
    p.append([[box(4.3, 18.6, -7.8, 5.4)], 7.3, 8.1, 0.6, 'gabled', None, 0])
    # The entrance canopy on its two piers.
    for a in (8.4, 13.4):
        add(a - 0.6, a + 0.6, 4.8, 7.2, 0, 2.7)
    p.append([[box(7, 14.8, 4.6, 7.8)], 2.7, 3.8, 0.9, 'round', None, 1])
    # The range on the street side under its lean-to roof, and the low ends.
    add(-25.6, 18.6, -9.6, -4, 0, 3.2)
    add(-25.6, 8.6, -12.6, -9.6, 0, 3.2)
    p.append([[box(-26.5, 9.4, -13.5, -4.1)], 3.1, 5, 1.7, 'skillion', 272, 0])
    p.append([[box(9.4, 18.6, -10.4, -7)], 3.1, 4.4, 1.1, 'skillion', 272, 0])
    add(-31, -21.5, -3.8, 11.5, 0, 4)
    add(31.2, 40, -14.7, -0.4, 0, 4)
    o = [s.ring([(-31, -3.8), (-26.5, -3.8), (-26.5, -13.5), (9.4, -13.5), (9.4, -10.4), (17.3, -10.4), (17.3, -20.3), (33.3, -20.3), (33.3, -14.7), (40, -14.7),
                 (40, -0.4), (33.3, -0.4), (33.3, 7), (17.3, 7), (17.3, 5.4), (14.8, 5.4), (14.8, 7.8), (7, 7.8), (7, 5.4), (5.6, 5.4), (5.6, 12.8), (-23.6, 12.8), (-23.6, 11.5), (-31, 11.5)])]
    # The entrance side: a block at each end, the grille between them, the door under it.
    mark = ['####...####',
            '.#########.',
            '.##.#.#.##.',
            '.#########.',
            '.##.#.#.##.',
            '.#########.',
            '..#.###.#..',
            '..#.#.#.#..']
    # The entrance court, from the south-east, where the way from the temple comes in.
    return {'o': o, 'p': p, 'v': 295, 'g': mark}
