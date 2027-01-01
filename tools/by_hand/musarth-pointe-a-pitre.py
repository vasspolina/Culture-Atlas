"""Musarth, musée départemental d'art et d'histoire (the former Musée Schoelcher), 24 rue Peynier, Pointe-à-Pitre:
a square town house of three bays and two storeys on a raised basement, in yellow render with stone quoins, set back
behind a gated forecourt with a round basin. Built from 1883 to 1887 for Victor Schoelcher's collection; listed.

Sources: OpenStreetMap's outline (way 65833169, named Musée Schoelcher); IGN's aerial view and LiDAR HD heights
above ground; photographs on kariculture.net (E. Chaville), monumentum.fr and bouger-voyager.com, each showing the
front with the gate whose sign reads Musée Schoelcher.
Measured: the plan (OpenStreetMap) and the heights (IGN LiDAR HD: 11 m at the cornice, 13 m at the top of the roof).
Estimated: the flight of steps to the door, 1.3 m high, from its eight steps in the photographs.
`along` runs north and `out` east; the front faces the street to the north-north-east.
"""


def draw(h):
    s = h.site(0)
    part = h.part
    house = [(-9.2, 11.5), (-11.6, 21.6), (-2.5, 23.6), (-0.2, 13.6)]
    front = s.front((-0.2, 13.6), (-2.5, 23.6), (-6.0, 17.5))
    p = [part(s.ring(house), 0, 13.0, 2.0, 'hipped'),
         part(front(3.3, 7.0, 0, 1.2), 0, 1.3),              # the landing before the door
         part(front(1.6, 8.7, 1.2, 2.4), 0, 0.7)]            # the two flights that come up to it from the sides
    mark = ['.#########.',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########',
            '...#####...']
    return {'o': [s.ring(house)], 'p': p, 'v': 193, 'g': mark}
