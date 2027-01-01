"""Kungoni Centre of Culture and Art, Mua Mission: the Chamare Museum (opened 1998), three round brick houses that
touch, one each for the Chewa, Ngoni and Yao, their walls painted with murals in arched panels under wide tiled cones.

Only the museum is drawn; the workshops, the shop and the mission round it are left out. The three circles are
OpenStreetMap's (ways 635295073 to 635295075, the roofs' edges, 13.4 to 14.8 m across); Esri's aerial picture shows the
same three roofs about 2 m to the north. Photographs seen (kungoni.org, Atlas Obscura, malawiplus.com, one with the
museum's name on its garden wall): the painted walls from the garden, and the roofs from the hill above. Read from
them, by a person standing in a doorway and the painted panels: walls 4.4 m, roofs 5 m more. The small round porch at
the entrance is left out, since the pictures do not show which of the three it stands against.
`along` runs east, `out` south.
"""


def draw(h):
    s = h.site(90)
    part = h.part
    p, rings = [], []
    for a, o, r in ((-10.2, -7.8, 7.4), (-1.2, -19.1, 6.7), (5.6, -6.0, 7.1)):
        p.append(part(s.circle(a, o, r - 1.0, 16), 0, 4.4))                      # brick wall with the murals
        p.append(part(s.circle(a, o, r, 16), 4.4, 9.4, 5.0, 'cone'))             # tiled roof, eaves well out
        rings.append(s.circle(a, o, r, 16))
    # Three cones over round walls.
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '.##.###.##.',
            '####.#.####',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': rings, 'p': p, 'v': 0, 'g': mark}
