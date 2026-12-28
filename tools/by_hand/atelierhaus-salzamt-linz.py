"""Atelierhaus Salzamt, Linz: the former imperial salt office on the Danube quay, now artists' studios. A long white front under
a steep hipped tile roof, a rear wing towards the castle hill, and a lower gabled house at the east end that holds the door.

Measured: the plan, from OpenStreetMap set against Austria's open aerial and its shaded surface model (basemap.at), which
also show the run of the ridges. Seen in photographs: the quay front from the north-east and east, the door side from close by.
Measured in Austria's open 1 m lidar (BEV 2023), above the quay: main eaves 10.4 m, ridge 17.8, the gabled house 8.2 and 12.
Left out: the lean of the walls at their foot, dormers, the chimney, the glass canopy, the neighbours on both sides.

`along` runs east with the quay front (bearing 80); `out` runs south, away from the river.
"""


def draw(h):
    s = h.site(80, 48.3064, 14.2832)
    part, ring = h.part, s.ring
    # The main house, the wing behind it, the gabled house at the door.
    main = [(-16.6, -1.6), (13.9, -2.1), (10.2, 14.2), (-15.9, 14.7)]
    rear = [(-4.9, 5.0), (12.2, 5.0), (7.9, 23.3), (-5.7, 22.0)]
    door = [(9.0, -1.9), (19.5, -1.7), (18.2, 5.6), (9.0, 5.4)]
    p = [part(ring(main), 0, 17.8, 7.4, 'hipped'),
         part(ring(rear), 0, 18.0, 7.4, 'gabled'),
         part(ring(door), 0, 12.0, 3.8, 'gabled')]
    outline = ring([(-16.8, -1.4), (-7.1, -2.0), (2.8, -2.2), (14.1, -2.1), (19.6, -1.7), (18.2, 5.6), (11.8, 6.4), (7.9, 23.3), (-5.7, 22.0),
                    (-4.9, 14.3), (-15.9, 14.7)])
    # Its mark: the small gable with its round window, the long front with two rows of windows under the big roof.
    mark = ['....######.',
            '...#######.',
            '.#.########',
            '###########',
            '#.#########',
            '####.#.#.#.',
            '###########',
            '####.#.#.#.',
            '###########',
            '#.##.#.#.#.']
    # From the north-east, across the quay road.
    return {'o': [outline], 'p': p, 'v': 215, 'g': mark}
