"""Demuth Museum of Art, 118-120 East King Street, Lancaster, Pennsylvania: the white brick double house (once a tavern, built 1750,
says the museum) where Charles Demuth lived, two storeys under a gabled roof with two dormers, and its long wing behind.

Measured: the open USGS laser survey of 2019 (PA_Northcentral_B1_2019): eaves 6.8 m, ridge 9.9 m above the pavement of East King
Street; the wing's roof falls from 7.8 m at the party wall to 5.9 m over the yard; the low room at its end 3.2 m.
OpenStreetMap draws the front at the line of the roof's ridge, 4 m too far back, and takes in the red brick house at number 122-124:
the plan here is the survey's. The survey may sit about 1 m off the map.
Estimated: the dormers' width. The red house to the east and the tobacco shop to the west (114) are not in the drawing.

`along` runs with the street to the east (bearing 80), `out` runs back from it, from 40.0381, -76.3029.
"""


def draw(h):
    s = h.site(80, 40.0381, -76.3029)
    q = h.part(s.box(-8.8, .2, -9.5, 2), 0, 9.9, 3.1, 'gabled')
    q[6] = 1    # the ridge runs with the street
    p = [q]
    for a in (-4.7, -1.7):
        p.append(h.part(s.box(a - .7, a + .7, -8.4, -5), 6.9, 9.3, .7, 'gabled'))
    q = h.part(s.box(-8.8, -3.4, 1, 17.1), 0, 7.8, 1.9, 'skillion')
    q[5] = 80
    p.append(q)
    q = h.part(s.box(-8.2, -4.8, 17.1, 22.4), 0, 3.2, .8, 'skillion')
    q[5] = 80
    p.append(q)
    o = s.ring([(-8.8, -9.5), (.2, -9.5), (.2, 2), (-3.4, 2), (-3.4, 17.1), (-4.8, 17.1), (-4.8, 22.4), (-8.2, 22.4), (-8.2, 17.1), (-8.8, 17.1)])
    return {'o': [o], 'p': p, 'v': 195, 'g': [
        '....#...#..',
        '.#########.',
        '###########',
        '###########',
        '#.##.##.##.',
        '###########',
        '###########',
        '#.#.#.##.#.',
        '#.#.#.##.#.']}
