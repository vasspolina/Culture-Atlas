"""Livingstone Museum, Mosi-oa-Tunya Road, Livingstone (opened in this building in 1951, as the Rhodes-Livingstone
Museum; later wings behind).

From photographs of the front with the museum's own stone sign before it (Alamy's of the tower from the south,
Lusaka Voice, Instahop, Bushtracks) and OpenStreetMap, which maps the museum by name in parts (relation 21610310):
four tiled ranges round a square court, the clock tower standing out of the south-west range near its south corner
over a porch of three arches, and two flat-roofed two-storey wings behind to the north-west. Esri's aerial view is
only coarse here (zoom 17) but shows the red-tiled square with its court and the grey wings where they are mapped.

Heights: the tower is 11 by 6.1 m on the map; both faces in the Alamy photograph give the same scale, which puts its
eaves at about 19.5 to 20 m (OpenStreetMap says 20), under a low tiled roof. The ranges' eaves come out at 6.5 to 7 m
in the same picture; their ridge (2.5 m more) is an estimate, and their roofs are drawn falling both ways, as the
front photographs show tiles above the outer wall (the map tags them as single slopes towards the court). The two
rear wings are in no photograph: 7 m for their two mapped storeys is a guess.
`along` runs south-east with the tower's front, `out` south-west towards the forecourt.
"""


def draw(h):
    s = h.site(131)
    part = h.part
    E, R = 6.7, 2.5
    p = [
        part(s.box(-21, 16, 18, 30.5), 0, E + R, R, 'hipped'),        # south-west range, behind the tower
        part(s.box(-20.5, 16.2, -6.2, 6.9), 0, E + R, R, 'hipped'),   # north-east
        part(s.box(-21, -7.6, -6.2, 30.5), 0, E + R, R, 'hipped'),    # north-west
        part(s.box(3.5, 16.2, -6.2, 30.5), 0, E + R, R, 'hipped'),    # south-east
        part(s.box(5, 16, 26.4, 29.2), 0, 10.5),                      # the block behind the tower
        part(s.box(5, 16, 29.2, 35.3), 0, 19.6),                      # the clock tower
        part(s.box(4.4, 16.6, 28.6, 35.9), 19.6, 20.6, 1.0, 'hipped'),
        part(s.box(6, 15, 35.3, 38.3), 0, 0.9),                       # steps to the three arches
        part(s.ring([(-47.8, 9.4), (-47.9, 30.1), (-21.1, 30.2), (-20.8, 12.6), (-27.3, 12.6), (-27.3, 9.5)]), 0, 7),
        part(s.ring([(-52.1, 0.3), (-52.2, -15.7), (-20.6, -16.0), (-20.6, 2.9), (-30.1, 3.0), (-30.1, 0.0)]), 0, 7),
    ]
    o = s.ring([(-52.2, -15.7), (-52.1, 0.3), (-30.1, 0.0), (-30.1, 3.0), (-20.6, 2.9), (-20.8, 12.6), (-27.3, 12.6),
                (-27.3, 9.5), (-47.8, 9.4), (-47.9, 30.1), (-21.1, 30.2), (5.0, 30.6), (5.0, 35.3), (16.0, 35.3),
                (16.2, 5.6), (16.2, -5.7), (-20.5, -6.4), (-20.6, -16.0)])
    court = s.ring([(-7.6, 6.9), (-7.6, 17.9), (3.4, 17.9), (3.5, 6.9)])
    mark = ['......#####',
            '......#####',
            '......##.##',
            '......#####',
            '......#####',
            '......#####',
            '###########',
            '###########',
            '######.#.#.',
            '######.#.#.']
    return {'o': [o, court], 'p': p, 'v': 41, 'g': mark}
