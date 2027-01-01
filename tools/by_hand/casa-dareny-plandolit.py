"""Museu Casa d'Areny-Plandolit, Carrer Major, Ordino, Andorra. The manor of the Areny-Plandolit family: the oldest
part dated 1633, enlarged in the 19th century by Guillem d'Areny-Plandolit; a museum of the Government of Andorra
since 1985. The Museu Postal stands against its south-east side.

The house shows two parts on Carrer Major, tied by one long wrought-iron balcony: on the right a rendered gable
front three storeys and an attic high, the end of a long house that runs back from the street under one ridge; on
the left a lower stone wing with the great arched door, its eaves along the street, an open gallery at the top, and a
round corbelled turret where the two parts meet. Sources: OpenStreetMap way 202638053 (named "Museu Casa
d'Areny-Plandolit", tourism=museum, historic=manor: the long house, 26 m by 13.7 m), Esri aerial imagery (the ridge
square to the street), and photographs of the street front on pages about the museum (tripadvisor.es, turisandorra.com,
pobleandorra.ad, femturisme.cat; the museum's sign is beside the arched door in one of them).

Published: none of the dimensions. From the mapped outline: the long house. Read from the photographs by counting
storeys: its eaves 10.5 m (three storeys), its ridge 14 m (the attic windows under the gable); the stone wing's eaves
9.5 m, its ridge 12 m; the turret from 6 m to 11.8 m with its cap. Estimated: the stone wing's length along the
street (14 m, the arch and the bays seen beside it) and its depth (8 m, from the aerial view); OpenStreetMap maps it
as the street front of a larger group of roofs (way 1058074050).

`along` runs east and `out` south from the record's pin, which is on the long house.
"""


def draw(h):
    s = h.site(90)
    part = h.part
    house = [(-12.2, 5.4), (2.6, -15.8), (13.5, -7.1), (-1.2, 13.2)]
    wing = [(-12.2, 5.4), (-19.8, -0.2), (-23.9, -2.1), (-19.9, -9.0), (-7.6, -1.1)]
    p = []
    # The long house: gable front on the street, one ridge running back.
    p.append(part(s.ring(house), 0, 14, 3.5, 'gabled'))
    # The stone wing with the arched door, eaves along the street.
    p.append(part(s.ring(wing), 0, 12, 2.5, 'gabled'))
    # The round turret where they meet, carried on corbels above the first floor.
    p.append(part(s.circle(-12.8, 5.6, 1.2, 14), 6, 11.8, 1.3, 'cone'))
    o = s.ring([(-23.9, -2.1), (-19.9, -9.0), (-7.6, -1.1), (2.6, -15.8), (13.5, -7.1), (-1.2, 13.2), (-12.2, 5.4),
                (-19.8, -0.2)])
    g = [
        '...........',
        '.......#...',
        '......###..',
        '.....#####.',
        '.#..#######',
        '######.#.##',
        '#...#######',
        '###########',
        '#.#.##.#.##',
        '#.#.#######',
        '#.#.#######',
    ]
    return {'o': [o], 'p': p, 'v': 35, 'g': g}
