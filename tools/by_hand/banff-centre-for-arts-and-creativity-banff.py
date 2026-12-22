"""Banff Centre for Arts and Creativity, Banff, Alberta: Glyde Hall, home of the Walter Phillips Gallery (opened 1976).

The record stands for a campus of some thirty buildings on the slope of Tunnel Mountain. The pin (51.1718, -115.562)
sits on open ground between buildings, about 15 m east of the Jeanne and Peter Lougheed Building, so no one building
is under it. Drawn instead is the main visual-arts building, Glyde Hall, about 60 m south of the pin: the Walter
Phillips Gallery fills its ground floor and the visual-arts studios the floors above (Banff Centre's gallery FAQ and
history pages). The architect is not established.

Sources: OpenStreetMap way 24823338 "Glyde Hall" (outline, no heights), whose shape matches the building in the
Wikimedia Commons photograph "Banff Centre Aerial" (taken from Sulphur Mountain, looking north-east): a long
flat-roofed block clad in dark stained boards with bands of windows, its middle stepping forward to the south, a
single-storey wing with a pale roof in front of that, and a few mechanical boxes on the roof. Also seen: "Walter
Phillips Gallery (43873095211)" (the gallery entrance at the building's corner, a tall wall of dark boards over a
white rendered base). Published: the opening year, 1976, and studio walls averaging 6 m by 3.6 m. Estimated: every
height. The main block is drawn 9.5 m (two tall storeys over the uphill north side; the ground falls to the south,
where a lower storey shows), the front wing 4.5 m, the roof boxes 2 m above the roof.

The outline and every part are taken from the OpenStreetMap corners, written here as [lon, lat].
"""

# OpenStreetMap way 24823338, corners in order (the ring closes on the first).
OUTLINE = [[-115.5620232, 51.171316], [-115.562017, 51.1711151], [-115.5623336, 51.1711112],
           [-115.5623309, 51.1710246], [-115.5622563, 51.1710255], [-115.5622534, 51.170934],
           [-115.5626099, 51.1709296], [-115.5626138, 51.1710567], [-115.5627058, 51.1710555],
           [-115.5627074, 51.1711057], [-115.5630307, 51.1711018], [-115.563037, 51.1713036],
           [-115.5624189, 51.1713112]]

MAIN = 9.5


def ring(pts):
    return [list(p) for p in pts] + [list(pts[0])]


def draw(h):
    part = h.part
    O = OUTLINE
    # The main block in three pieces, split where the middle steps forward to the south.
    west =ring([O[11], O[10], O[9], (-115.5627100, 51.1713075)])
    middle = ring([(-115.5627100, 51.1713075), O[9], O[8], O[7], O[3], O[2], O[12]])
    east = ring([O[12], O[2], O[1], O[0]])
    front = ring([O[4], O[5], O[6], O[7], O[3]])
    s = h.site(90, 51.17115, -115.56250)   # along east, out south, metres from the middle of the hall
    p = [
        part(west, 0, MAIN),
        part(middle, 0, MAIN),
        part(east, 0, MAIN),
        part(front, 0, 4.5),                       # the single-storey wing to the south
        part(s.box(-4, 2, -2, 3), MAIN, MAIN + 2.0),   # roof boxes, as in the aerial
        part(s.box(14, 18, 0, 3), MAIN, MAIN + 1.8),
        part(s.box(-24, -20, 2, 5), MAIN, MAIN + 1.5),
    ]
    # Its mark: a long low block with a band of windows and a lower wing in front.
    mark = ['...........',
            '...........',
            '...........',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '...#####...',
            '...#####...']
    # Seen from the south, the gallery's side, looking north up the slope.
    return {'o': [ring(O)], 'p': p, 'v': 0, 'g': mark}
