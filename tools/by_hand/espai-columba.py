"""Espai Columba, Carrer de la Tartera, Santa Coloma, Andorra la Vella. The Government of Andorra's building for the
Romanesque wall paintings of the church of Santa Coloma, which stands a few steps away; opened in 2019.

The building is a long dark box raised over a set-back concrete ground floor, its west end one framed opening the
width of the box, and a bare concrete cylinder standing against its south side. Sources: OpenStreetMap way 732677820
(named "Espai Columba", tourism=museum; the box and the round of the cylinder are in its outline), Esri aerial imagery,
and photographs of the outside on pages about the museum (llegarsinavisar.com, altaveu.com, bisbaturgell.org: the west
end with the cylinder; romanicoenruta.com: the north side with the entrance under the box).

Published: none of the dimensions. From the mapped outline: the box 22 m by 7.7 m, the cylinder about 6.4 m across.
Read from the photographs: the ground floor one storey (3.2 m, a door's height and a half), the dark box above it to
8.8 m, the cylinder a little taller, 10.2 m (its height is a little over one and a half times its width).
The ground floor's set-back (3 m at the west end, 1 m on the long sides) is read from the photographs.

`along` runs east and `out` south from the record's pin, which is on the building.
"""


def draw(h):
    s = h.site(90)
    part = h.part
    a, b, c, d = (-11.5, 1.3), (8.3, -8.2), (11.7, -1.3), (-8.3, 7.7)     # the box: west-north, east-north, east-south, west-south
    u, n = (0.9016, -0.4326), (0.4472, 0.8944)                            # along the box, across it

    def at(p, t, w):
        return (p[0] + u[0] * t + n[0] * w, p[1] + u[1] * t + n[1] * w)
    p = []
    # The concrete ground floor, set back under the box.
    p.append(part(s.ring([at(a, 3, 1), at(b, -0.6, 1), at(c, -0.6, -1), at(d, 3, -1)]), 0, 3.2))
    # The dark box.
    p.append(part(s.ring([a, b, c, d]), 3.2, 8.8))
    # The concrete cylinder on the south side.
    p.append(part(s.circle(5.1, 4.2, 3.2, 28), 0, 10.2))
    o = s.ring([a, b, c, (6.0, 1.3), (7.6, 1.9), (8.3, 3.4), (8.2, 5.2), (7.5, 6.3), (6.5, 7.0), (5.1, 7.4), (4.0, 7.0),
                (2.4, 5.8), (1.9, 4.4), (2.3, 3.1), d])
    g = [
        '...........',
        '...........',
        '.......###.',
        '#######.#.#',
        '#....##.#.#',
        '#.##.##.#.#',
        '#.##.##.#.#',
        '#....##.#.#',
        '#######.#.#',
        '..####..#.#',
        '..####..###',
    ]
    return {'o': [o], 'p': p, 'v': 50, 'g': g}
