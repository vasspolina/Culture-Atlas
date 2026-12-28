"""Dieselkraftwerk Cottbus (Brandenburgisches Landesmuseum für moderne Kunst), Am Amtsteich 15: a brick power station of 1927 by Werner
Issel, turned into an art museum by Anderhalten Architekten (opened 2008). The great machine hall with its low gable steps down to the
east; a former yard, now the glass-roofed entrance, joins it to the switch house beside the pond, which has a tall middle, a lower aisle over
four pointed openings, and a slender square tower set cornerwise.

Measured: outline, Brandenburg's LoD2 building model (read through basemap.de), which agrees with OpenStreetMap way 129894045 within about
0.5 m; heights above the pond-side path, the state's 1 m surface model (bDOM): hall eaves 16.9 m and ridge 18.1, its lower east part 15.4 down to 13.8,
entrance wall 9.5, switch house 12.1, aisle 8.7, tower 21. The ground at the entrance and the hall is about 1 m higher than at the pond.
Worked out from photographs, scaled by those heights: the pointed openings, the slots and piers of the entrance, the low block beside it.
Estimated: the depth of the openings, the tower's edge at the top. Trees hide the north end of the switch house in the surface model; there it follows the building
model. Left out: slit windows, brick ornament, ladders, and the neighbouring houses Am Amtsteich 16 to 18, which are not the museum.

`along` runs east to the pond (bearing 91.5), `out` runs south.
"""


def draw(h):
    B = 91.5
    s = h.site(B, 51.7596, 14.3388)
    P = []

    def box(a0, a1, o0, o1, *z):
        P.append(h.part(s.box(a0, a1, o0, o1), *z))

    def slope(a0, a1, o0, o1, base, low, high, falls):
        q = h.part(s.box(a0, a1, o0, o1), base, high, high - low, 'skillion')
        q[5] = falls % 360
        P.append(q)

    # Machine hall: annex, gabled main part, lower east part.
    box(-30.8, -21.7, 2.3, 18.1, 0, 7.5)
    slope(-21.7, -11.6, 1.1, 25.2, 0, 16.9, 18.1, B + 180)
    slope(-11.6, -1.6, 1.1, 25.2, 0, 16.9, 18.1, B)
    slope(-1.6, 11.4, 1.1, 18.9, 0, 13.8, 15.4, B)
    # Entrance: glass roof behind a wall with five tall slots.
    box(11.4, 23.1, 1.5, 17.5, 0, 9.1)
    box(11.4, 23.1, 17.5, 18.8, 6.8, 9.5)
    box(11.4, 12.8, 17.5, 18.8, 0, 6.8)
    for i in range(4):
        box(14.05 + 2.15 * i, 14.95 + 2.15 * i, 17.5, 18.8, 0, 6.8)
    box(22.65, 23.1, 17.5, 18.8, 0, 6.8)
    # Switch house: low strip to the west, stair, tall middle with a hint of a gable.
    box(23.1, 26.2, -11.3, 23.9, 0, 8.4)
    box(24.3, 26.2, 9.5, 18.2, 8.4, 12.1)
    slope(26.2, 30.1, -11.3, 23.6, 0, 11.7, 12.2, B + 180)
    slope(30.1, 34.1, -11.3, 23.6, 0, 11.7, 12.2, B)
    # Aisle to the pond, its ground floor open in four pointed arches.
    box(34.1, 36.2, 8.2, 23.8, 0, 8.7)
    c = [10.8, 13.8, 16.9, 20.0]
    box(36.2, 36.9, 8.2, 23.8, 4.7, 8.7)
    box(36.2, 36.9, 8.2, 23.8, 0, .9)
    e = [8.2] + [x for q in c for x in (q - 1.15, q + 1.15)] + [23.8]
    for i in range(0, 10, 2):
        box(36.2, 36.9, e[i], e[i + 1], .9, 4.7)
    for q in c:                 # the slanting heads
        for k in range(3):
            w = 1.15 - .38 * k
            z = 3.6 + .37 * k
            box(36.2, 36.9, q - 1.15, q - w + .19, z, 4.7)
            box(36.2, 36.9, q + w - .19, q + 1.15, z, 4.7)
    # Stair block and the tower, set cornerwise.
    box(34.1, 37.0, 4.0, 8.2, 0, 12.2)
    P.append(h.part(s.ring([(36.8, 6.1), (38.9, 4), (41, 6.1), (38.9, 8.2)]), 0, 20.4))
    P.append(h.part(s.ring([(36.4, 6.1), (38.9, 3.6), (41.4, 6.1), (38.9, 8.6)]), 20.4, 21))
    o = s.ring([(-30.8, 2.3), (-21.7, 2.3), (-21.7, 1.1), (11.4, 1.1), (11.4, 1.5), (23.1, 1.5), (23.1, -11.3), (34.1, -11.3), (34.1, 4), (38.9, 4), (41, 6.1),
                (38.9, 8.2), (36.9, 8.2), (36.9, 23.8), (26.2, 23.9), (23.1, 23.9), (23.1, 18.8), (-1.6, 18.9), (-1.6, 25.2), (-21.7, 25.2), (-21.7, 18.1),
                (-30.8, 18.1)])
    return {'o': [o], 'p': P,
            'v': 310,       # across the pond, from the south-east
            'g': ['.........##',
                  '.........##',
                  '.........##',
                  '####.....##',
                  '####.###.##',
                  '####.######',
                  '###########',
                  '###########',
                  '######.#.##',
                  '######.#.##']}
