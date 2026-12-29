"""Kunsthalle zu Kiel, Duesternbrooker Weg 1, Kiel (Georg Lohr, built 1907 to 1909, opened 14 November 1909; the stair
tower on the front of the 1950s; the extension behind it by Jungjohann, Hoffmann and Krug, 1982 to 1986): the long
stone museum under its tall tiled and glazed roof, the glass entrance on the street, and the galleries round a closed
court at the back. Closed for renovation since September 2023; drawn as it stood in the photographs. The
university clinics around it are not part of it.

Sources: the state survey's LoD2 building model as published in basemap.de 3D (BKG, 3D Tiles; buildings
DESHPDHK0001wElK, the old building, ...wElJ, the extension, ...wFdr, the low room at the south end), from which the
plan and heights come, and OpenStreetMap way 26930828 ("Kunsthalle"), which agrees with it to about a metre; the
Schleswig-Holstein aerial photograph (WMS_SH_DOP20col, from above: a brown roof with a long glazed panel on the
street side, a saw-tooth of roof lights along the back gallery, the dark low roof in the court); a Flickr photograph
from the south ("Kunsthalle Kiel": the hipped south end, the stair tower with its flat metal roof, the small gable with
a relief in the middle of the front, the glass entrance). Dates from Wikipedia and the monument listing quoted there.
The back was seen only from above.

Measured: the plan, eaves 16.3 m, ridge 22.3 m, the lower north end 16.6 / 19.0 m, the stair tower 18.3 m, the entrance
6.2 m, the south room 8.2 m, the back gallery 14.4 to 15.6 m, the court roof 3.8 m. Heights count from the lowest ground
at the foot of the building. Estimates: where the south wing's front stands behind the stair tower's, the size of the
small gable, the number and slope of the saw-teeth (about seventeen in the aerial photograph).

`along` runs north-north-east (bearing 27.6) with the front, from the record's pin (54.32861, 10.14611), which is on
the building; `out` runs square to it, to the east-south-east, towards the street and the fjord.
"""


def draw(h):
    s = h.site(27.6, 54.32861, 10.14611)
    part = h.part
    p = []
    # The old building: one long roof, hipped at the south end, against the lower block at the north end.
    p.append(part(s.box(-38.4, 25.9, -7.7, 10.8), 0, 16.3))
    p.append(part(s.box(-38.4, 5.0, -7.7, 10.8), 16.3, 22.3, 6.0, 'hipped'))
    p.append(part(s.box(-20.0, 25.9, -7.7, 10.8), 16.3, 22.3, 6.0, 'gabled'))
    p.append(part(s.box(25.9, 30.4, -3.2, 6.4), 0, 16.6))
    p.append(part(s.box(25.9, 30.4, -3.2, 6.4), 16.6, 19.0, 2.4, 'hipped'))
    # The front: the stair tower, the small gable with the relief, the glass entrance; the low room at the south end.
    p.append(part(s.box(-26.0, -17.2, 6.7, 13.3), 0, 18.3))
    p.append(part(s.box(4.0, 9.0, 9.0, 11.3), 0, 16.3))
    p.append([[s.box(4.0, 9.0, 7.5, 11.3)], 16.3, 18.2, 1.9, 'gabled', None, 1])
    p.append(part(s.box(-37.5, -26.0, 10.8, 13.3), 0, 5.4))
    p.append(part(s.box(-41.7, -17.2, 13.3, 16.5), 0, 6.2))
    p.append(part(s.box(-40.4, -38.4, -6.2, 9.5), 0, 8.2))
    # The extension: the back gallery with its saw-tooth of roof lights, the links at both ends, the court between.
    p.append(part(s.box(-16.7, 22.6, -28.9, -15.5), 0, 14.4))
    n, a0, step = 17, -16.7, 39.3 / 17
    for i in range(n):
        p.append([[s.box(a0 + i * step, a0 + (i + 1) * step, -28.4, -21.0)], 14.4, 15.6, 1.2, 'skillion', 207.6, 0])
    p.append(part(s.box(22.6, 25.8, -24.8, -7.7), 0, 13.8))
    p.append(part(s.box(-25.3, -16.7, -25.7, -7.7), 0, 13.4))
    p.append(part(s.box(-27.1, -25.3, -25.7, -10.0), 0, 13.4))
    p.append(part(s.ring([(-33.6, -25.7), (-27.1, -25.7), (-27.1, -17.0), (-29.5, -17.1), (-33.6, -21.2)]), 0, 7.7))
    p.append(part(s.box(-19.3, -16.7, -29.0, -25.7), 0, 14.4))
    p.append(part(s.box(-19.3, -16.7, -32.7, -29.0), 0, 9.6))
    p.append(part(s.box(-16.7, 22.6, -15.5, -7.7), 0, 3.8))
    return {
        'o': [s.ring([(-38.4, -7.7), (-27.1, -7.7), (-27.1, -17.0), (-29.5, -17.1), (-33.6, -21.2), (-33.6, -25.7),
                      (-19.3, -25.7), (-19.3, -32.7), (-16.7, -32.7), (-16.7, -28.9), (22.6, -28.9), (22.6, -24.8),
                      (25.8, -24.8), (25.8, -3.2), (30.4, -3.2), (30.4, 6.4), (25.9, 6.4), (25.9, 10.8), (-17.2, 10.8),
                      (-17.2, 16.5), (-41.7, 16.5), (-41.7, 13.3), (-38.4, 13.3), (-38.4, 9.5), (-40.4, 9.5), (-40.4, -6.2),
                      (-38.4, -6.2)])],
        'p': p,
        'v': 325,   # looking north-west from the street below: the south end, the stair tower and the long front
        'g': [
            '...........',
            '..########.',
            '.##########',
            '####.######',
            '####.######',
            '#..#.#.#.##',
            '####.######',
            '####.#.#.##',
            '#######.#.#',
            '#.#.#.#####',
            '...........',
        ],
    }
