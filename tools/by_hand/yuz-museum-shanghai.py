"""Yuz Museum, Panlong Tiandi, Qingpu, Shanghai (Scenic Architecture Office, Zhu Xiaofeng; completed 2023, opened
17 May 2023).

Which building: the museum left Sou Fujimoto's converted Longhua Airport hangar on the West Bund (35 Fenggu Road,
about 31.1725, 121.4574) in May 2023 and moved into this new venue at Panlong Tiandi (The Paper and Jiemian, May 2023;
ArchDaily, "New Venue of the Yuz Museum"). The record's pin (31.19132, 121.27314, the same point as on Wikidata) lies
on the new building, which OpenStreetMap maps as way 1447170303, named 余德耀美术馆; so the new venue is drawn here, not
the hangar.

The plan is a cross of open covered walks, each under a long low-pitched roof carried on half-gable walls, joining a
square block on the east: a 21.6 m square main hall under a pyramidal glazed roof, wrapped by gabled ranges, with a
lower gabled lobby on its west side and a gabled range along its north side.

Sources: the ArchDaily page (section, axonometric, photographs of the walks and the entrance), the architects' figures
quoted there (1,868.5 m2; main hall 21.6 m square, 6 m clear; structural and roof module 7.2 m; walks 2.4 m wide
under a 7.2 m roof; half-gable walls 3.6 m deep), OpenStreetMap way 1447170303 and Esri World Imagery at zoom 19, on
which the mapped outline fits to a metre or so. Published: the hall's size and the 7.2 m module. Scaled from the
section (with the 7.2 m bays): the hall's pyramid to 9.4 m, the ranges round it about 6.3 m at the eaves and 8 m at
the ridge, the lobby gables 4 m and 5.8 m. Estimated from the photographs: the walks' roof underside 4.2 m and ridge
5.4 m, the wall spacing; the extents of the ranges and the pyramid are measured on the aerial view (good to 1 to 2 m).
The basement is left out.

`along` runs east (bearing 83.8) along the south side of the west walk from its south-west corner at the street;
`out` runs south from it (negative out is north).
"""


def draw(h):
    s = h.site(83.8, 31.1912342, 121.2725597)
    part = h.part
    p = []

    # The west walk, from the street to the lobby, and the north arm: long low gabled roofs on half-gable walls.
    p.append(part(s.box(0, 33.4, -8, 0), 4.2, 5.4, 0.9, 'gabled'))
    p.append(part(s.box(25, 33.2, -41.2, -8), 4.2, 5.4, 0.9, 'gabled'))
    for a in (1.2, 8.4, 15.6, 22.8):
        p.append(part(s.box(a, a + 0.5, -5.8, -2.2), 0, 4.3))
    for o in (-39.6, -32.4, -25.2, -18.0, -11.0):
        p.append(part(s.box(27.3, 30.9, o, o + 0.5), 0, 4.3))

    # The lobby and cafe, lower gables west of the main block.
    p.append(part(s.box(33.4, 45, -13, 0), 0, 5.8, 1.8, 'gabled'))
    p.append(part(s.box(33.4, 45, -22, -13), 0, 5.2, 1.4, 'gabled'))

    # The north range along the whole block.
    p.append(part(s.box(45, 74.6, -22, -13), 0, 7.0, 1.5, 'gabled'))

    # The gabled ranges round the main hall.
    p.append(part(s.box(45, 51.8, -13, 19.4), 0, 8.0, 1.7, 'gabled'))
    p.append(part(s.box(65.8, 74.6, -13, 19.4), 0, 8.0, 1.7, 'gabled'))
    p.append(part(s.box(51.8, 65.8, -13, -2.8), 0, 8.0, 1.7, 'gabled'))
    p.append(part(s.box(51.8, 65.8, 11.2, 19.4), 0, 8.0, 1.7, 'gabled'))

    # The main hall's glazed pyramid, rising out of the ranges.
    p.append(part(s.box(51.8, 65.8, -2.8, 11.2), 0, 9.4, 2.4, 'pyramidal'))

    # The low service strip along the east side.
    p.append(part(s.ring([(74.6, -22.2), (77.1, -22.2), (77.6, 19.4), (74.6, 19.4)]), 0, 4.5))

    o = s.ring([(0.4, -8.0), (24.9, -8.2), (25.3, -41.2), (33.2, -41.6), (33.4, -22.6), (77.1, -22.2),
                (77.6, 19.4), (45.0, 19.4), (44.7, 0.1), (0, 0)])
    return {
        'o': [o],
        'p': p,
        'v': 45,
        'g': [
            '...........',
            '.......#...',
            '......###..',
            '.....#####.',
            '....#######',
            '#########..',
            '##########.',
            '.#..#..####',
            '.#..#..####',
            '...........',
        ],
    }
