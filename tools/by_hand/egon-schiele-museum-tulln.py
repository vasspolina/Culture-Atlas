"""Egon Schiele Museum, Tulln: the former district prison of the town, a museum since 1990 (Province of Lower Austria). An
L of two white two-storey wings: one ends in a tall gable towards the river, the other runs back from it to the east.

Measured: the plan, from OpenStreetMap, which agrees with Austria's open aerial and its shaded surface model (basemap.at);
these also show the ridges. Seen in photographs: the river side from the park, the gable, the entrance court.
Measured in Austria's open 1 m lidar (BEV 2023): eaves 8.5 m, the gable 12.9, the east wing's ridge 12.6.
Left out: the portrait on the gable, roof lights, the chimney, the walls of the forecourt. The wing goes on to the east as
another house (Albrechtsgasse 8), and the house on Albrechtsgasse at the south end is the district court.

`along` runs east-north-east with the river (bearing 74); `out` runs south-south-east, away from it.
"""


def draw(h):
    s = h.site(74, 48.33305, 16.0529)
    part, ring = h.part, s.ring
    p = [part(ring([(-18.6, -9.5), (-6.9, -7.7), (-13.4, 20.7), (-24.0, 19.4)]), 0, 12.9, 4.4, 'gabled'),
         part(ring([(-15.0, -5.6), (9.8, -5.7), (10.0, 4.5), (-15.0, 5.1)]), 0, 12.6, 4.1, 'gabled')]
    outline = ring([(-18.6, -9.5), (-7.0, -7.7), (-6.6, -5.6), (9.8, -5.7), (10.0, 4.5), (-10.5, 5.0), (-13.4, 20.7), (-24.0, 19.4)])
    # Its mark, from the river: the long wing with its small windows, the blank gable at the right.
    mark = ['.......##..',
            '######.###.',
            '###########',
            '###########',
            '#.#.#.#####',
            '###########',
            '#.###.#####',
            '###########']
    # From the river park, north of the house.
    return {'o': [outline], 'p': p, 'v': 178, 'g': mark}
