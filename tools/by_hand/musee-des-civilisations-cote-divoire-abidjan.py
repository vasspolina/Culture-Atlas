"""Musée des Civilisations de Côte d'Ivoire, Le Plateau, Abidjan: the exhibition hall with its columned porch, and the
U-shaped block behind it.

The museum grew from a craft centre of 1942; the craftsmen's main building became the exhibition hall, and the U-shaped
building of 1945 holds the offices and part of the stores (news.abidjan.net). Both plans are OpenStreetMap's outlines,
checked against a satellite view (Esri World Imagery), which gives the roofs: one broad low roof over the hall with lower
rooms at two corners, and a ring of red hipped roofs with rounded ends round a long gabled shed. The porch is from
photographs of the south front (koaci.com, 2024; memoireonline.com): five steps, a row of round columns, a deep sign
board and a flat projecting eave. Heights are estimated, those of the porch from the people on its steps (columns about
3.3 m, 6.4 m to the eave). No photograph of the U-shaped block was found: its height is a guess. The hall was under
repair from September 2024. `along` runs with the front, east by north; `out` runs towards the forecourt, to the south.
"""


def draw(h):
    s = h.site(83)
    p = []

    def add(box, base, top, roof=0, shape=''):
        p.append(h.part(s.box(*box), base, top, roof, shape))

    # The hall.
    add((-8.0, 18.8, -10.6, 11.4), 0, 7.6, 1.3, 'gabled')
    add((-8.0, 10.6, -16.7, -10.6), 0, 6.6, 0.7, 'hipped')
    add((10.8, 18.8, -16.7, -11.2), 0, 4.6, 0.6, 'hipped')           # low room at the back corner
    add((-15.0, -8.0, -6.6, 13.2), 0, 5.4, 0.7, 'hipped')            # lower west room
    # The porch: floor and steps, columns, the sign board and the flat eave.
    for i in range(4):
        add((-7.6, 15.4, 11.4, 15.6 + 0.4 * (3 - i)), 0.2 * i, 0.2 * (i + 1))
    for i in range(7):
        p.append(h.part(s.circle(-7.0 + i * 3.63, 14.9, 0.3, 10), 0.8, 4.2))
    add((-7.6, 15.4, 14.5, 15.2), 4.1, 5.8)
    add((-7.6, 15.4, 11.4, 14.5), 5.2, 5.8)
    add((-8.2, 16.0, 11.0, 15.8), 5.8, 6.4)

    # The U-shaped block: three red roofs with rounded ends and corners, open to the hall.
    e, r = 4.4, 2.8
    add((-15.4, -5.2, -80.6, -47.6), 0, e + r, r, 'gabled')
    add((6.6, 17.2, -80.6, -48.0), 0, e + r, r, 'gabled')
    add((-10.3, 11.9, -86.0, -75.3), 0, e + r, r, 'gabled')
    for a, o, w in ((-10.3, -47.6, 5.1), (11.9, -48.0, 5.3), (-10.3, -80.6, 5.1), (11.9, -80.6, 5.3)):
        p.append(h.part(s.circle(a, o, w, 24), 0, e + r - 0.1, r - 0.1, 'cone'))
    # The long shed in its court.
    add((-4.3, 5.4, -73.6, -50.4), 0, 4.8, 1.5, 'gabled')

    hall = s.ring([(-15.0, 14.0), (-8.0, 14.0), (-8.0, 16.6), (15.6, 16.6), (15.6, 11.4), (18.8, 11.4), (18.8, -16.7), (-8.0, -16.8),
                   (-8.0, -6.5), (-15.0, -6.6)])
    block = s.ring([(-15.4, -47.6), (-13.5, -43.6), (-10.3, -42.4), (-7.0, -43.7), (-5.2, -47.6), (-5.2, -49), (6.6, -49), (6.6, -48), (8.5, -43.9),
                    (11.9, -42.7), (15.4, -44.0), (17.2, -48), (17.2, -80.6), (15.4, -84.5), (11.9, -86), (-10.3, -86), (-13.8, -84.4), (-15.4, -80.6)])
    # Its mark: the porch, with the name board across the columns.
    mark = ['###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '###########']
    # Opens from the forecourt, square to the porch.
    return {'o': [hall, block], 'p': p, 'v': 353, 'g': mark}
