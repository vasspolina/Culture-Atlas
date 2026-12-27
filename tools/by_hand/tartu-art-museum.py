"""Tartu Art Museum, the leaning house, Raekoja plats 18, Tartu.

A narrow three-storey white house with its short side to Town Hall square, a hipped front to its metal roof, and a visible
lean to the west (left, seen from the square).

Sources: the Estonian Land Board's building register (ETAK 642094, the outline, the same as OpenStreetMap way 30236108), its
orthophoto and its surface model (1 m cells, ground at 0, surveyed 2020 to 2023), read point by point; Flickr photographs
from the square and from the south-west. From the surface model: ridge 16 to 17 m, eaves 12 to 14 m. The register's single
height for the house is 20 m, which neither the model nor the photographs bear out, so it is not used. The storeys' heights
are scaled from the front photograph. The lean is drawn as each storey standing 0.3 m further west than the one below:
measured on the photograph it is about 0.7 m from ground to cornice.

`along` runs north-north-west, from the square into the block, `out` runs east-north-east.
"""


def draw(h):
    s = h.site(338, 58.380666, 26.72433)
    part = h.part

    def house(shift, grow=0.0, back=28.2):
        return s.ring([(-6.6 - grow, -3.3 + shift - grow), (back, -9.1 + shift - grow), (back, 4.1 + shift + grow), (-6.6 - grow, 4.1 + shift + grow)])
    p = []
    # The ground floor and its string course, the first and the second floor, the cornice.
    p.append(part(house(0.0), 0, 4.2))
    p.append(part(house(-0.1, 0.15), 4.2, 4.5))
    p.append(part(house(-0.3), 4.5, 8.7))
    p.append(part(house(-0.6), 8.7, 12.6))
    p.append(part(house(-0.7, 0.45), 12.6, 13.3))
    # The roof: hipped at the square, running back to the next house.
    p.append(part(s.ring([(-7.0, -4.4), (3.0, -6.0), (3.0, 3.8), (-7.0, 3.8)]), 13.3, 16.6, 3.3, 'hipped'))
    p.append(part(s.ring([(-2.6, -5.1), (28.2, -10.2), (28.2, 3.8), (-2.6, 3.8)]), 13.3, 16.6, 3.3, 'gabled'))
    # A chimney, the entrance step and the balcony over the door.
    p.append(part(s.box(9.0, 10.0, -2.0, -1.0), 14.5, 17.4))
    p.append(part(s.box(-7.9, -6.6, -0.8, 1.8), 0, 0.5))
    p.append(part(s.box(-7.5, -6.6, -1.0, 1.4), 4.5, 5.4))
    mark = ['...####....',
            '.########..',
            '..#######..',
            '..#.#.##...',
            '..#######..',
            '...#.#.##..',
            '...#######.',
            '...#######.',
            '....#.#.##.',
            '....#.#.##.',
            '....#######']
    # From Town Hall square, a little from the left, as in the photographs.
    return {'o': [s.ring([(-6.6, -3.3), (28.2, -9.1), (28.2, 4.1), (-6.6, 4.1)])], 'p': p, 'v': 352, 'g': mark}
