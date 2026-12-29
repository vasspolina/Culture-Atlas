"""Armoured Weaponry Museum (Muzeum Broni Pancernej), ul. 3 Pulku Lotniczego 4, Poznan-Lawica: former barracks buildings,
the museum's seat since 2019. Four low halls stand in two pairs, and a great open roof on steel trusses covers the yard
between them; a white H-shaped entrance building with offices stands apart on the south side.

Plan: OpenStreetMap's outlines (ways 540064942 entrance building, 540064944 to 540064947 halls A, D, B and C, 1086192659
open roof), laid over the 5 cm state aerial of September 2024. They agree, except that the open roof really reaches 2 m
further north, over the edge of the north halls; it is drawn as the aerial shows it.
Heights: the Polish state building set (through EUBUCCO) gives 4.9 to 5.1 m for each hall. A photograph of the gate,
scaled on the 15 m gap between the halls, agrees, and shows the west pair and the west part of the open roof standing about
0.8 to 1 m higher than the east pair; it gives the open roof's edge as 7.6 m (west part 8.6 m) and the depth of its trusses
as 1.3 m. The shadow of the roof on the halls fits those levels for the east part. For the entrance building the state set
says 6.9 m; two photographs of its walls, scaled on their length of 12 m, give about 5 m, which is used.
Estimated: the slight pitch of the roofs, and the number and places of the steel supports (photographs show slanting
trestles along both sides; they are drawn as plain posts). Left out: roof lights, gate, fences, vehicles, the small kiosk.

`along` runs with the long halls to the east-south-east (bearing 114); `out` runs south-west, towards the entrance.
"""


def draw(h):
    s = h.site(114, 52.427167, 16.847944)
    part, box, ring = h.part, s.box, s.ring
    p = []
    halls = [((-66.6, -21.1, -58.0, -40.8), 5.0, 5.7), ((-66.6, -20.8, -105.2, -88.1), 5.0, 5.7),
             ((-6.1, 39.6, -57.4, -40.2), 4.3, 4.9), ((-6.1, 39.7, -104.6, -87.4), 4.3, 4.9)]
    for b, eave, ridge in halls:
        p.append(part(box(*b), 0, ridge, round(ridge - eave, 1), 'gabled'))
    # The open roof over the yard, its west part about a metre higher.
    p.append(part(box(-67.4, -21.9, -89.3, -60.4), 7.3, 9.5, 0.9, 'gabled'))
    p.append(part(box(-21.9, 39.7, -89.0, -59.8), 6.3, 8.5, 0.9, 'gabled'))
    for a in (-65.5, -51.0, -36.5, -22.6):
        for o in (-86.6, -61.6):
            p.append(part(box(a - 0.3, a + 0.3, o - 0.3, o + 0.3), 0, 7.3))
    for a in (-5.4, 9.5, 24.0, 38.5):
        for o in (-86.2, -61.2):
            p.append(part(box(a - 0.3, a + 0.3, o - 0.3, o + 0.3), 0, 6.3))
    # The entrance building: two end wings and a slightly lower middle.
    p.append(part(box(3.5, 27.5, -4.9, 7.2), 0, 5.0))
    p.append(part(box(3.4, 27.4, 27.0, 38.9), 0, 5.0))
    p.append(part(box(9.2, 21.1, 7.2, 27.0), 0, 4.6))
    main = ring([(-67.4, -105.2), (-20.8, -105.2), (-20.8, -89.3), (-6.1, -89.0), (-6.1, -104.6), (39.7, -104.6),
                 (39.7, -40.2), (-6.1, -40.2), (-6.1, -59.8), (-21.1, -59.8), (-21.1, -40.8), (-67.4, -40.8)])
    front = ring([(3.5, -4.9), (27.5, -4.9), (27.5, 7.2), (21.1, 7.2), (21.1, 27.0), (27.4, 27.0), (27.4, 38.9),
                  (3.4, 38.9), (3.4, 27.0), (9.2, 27.0), (9.2, 7.2), (3.5, 7.2)])
    # The mark: the open roof on its trestles between the low halls.
    mark = ['###########',
            '###########',
            '..#.....#..',
            '###.....###',
            '###.....###',
            '#.#.....#.#',
            '###.....###']
    # Seen from the entrance side, from the south.
    return {'o': [main, front], 'p': p, 'v': 5, 'g': mark}
