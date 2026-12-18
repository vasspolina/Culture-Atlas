"""Museo e Real Bosco di Capodimonte, Naples: the Reggia di Capodimonte (Giovanni Antonio Medrano and Antonio Canevari
from 1738, continued by Ferdinando Fuga, the north courtyard by Antonio Niccolini and Tommaso Giordano from 1834;
finished 1838).

The palace is a long rectangle on three courtyards in a row, red stucco between grey piperno pilasters, three storeys
under a cornice with a balustrade and finials, and terracotta hipped roofs over every wing. The two end wings stand
forward of the long sides, so the plan is a double T. OpenStreetMap maps it well (relation 4541156, "Reggia di
Capodimonte": outer way 314869462 and the three courtyards as inner rings) but as a flat block with no height; the
outline and courtyards are kept here exactly as mapped, and the Esri aerial view (zoom 19) confirms them: the base of
the south front and the west side lie on the mapped lines, the roofs lean north-west in that view.

Published (it.wikipedia, "Reggia di Capodimonte"): 170 m long, 87 m across, about 30 m high, three courtyards. The mapped
outline measures 163 m by 85 m. Estimated: the walls to the top of the balustrade 25 m (three storeys in the
photograph, ground floor arcaded, piano nobile with balconies, the second floor below the cornice), the roofs 5.5 to
6 m high over wings 16 to 23 m deep, which brings the ridges to the published 30 m; the cornice 1 m deep, standing out
0.5 m. Sources seen: the aerial view, and the Commons photograph "ReggiaCapodimonte.JPG" (the long front on the park,
an end wing projecting in the foreground).

`along` runs north-north-west (341.7 degrees) up the long axis from the pin, which lies in the east wing beside the
middle courtyard; `out` runs east-north-east, across it. The long east front is at out = 8.9, the west at -54.6; the
end wings reach out = 18.8 and -65.9, the north one from along 65.7 to 89.2, the south one from -73.7 to -52.2.
"""


def draw(h):
    s = h.site(341.7, 40.86703, 14.25088)
    part = h.part
    # As OpenStreetMap maps it: the outer ring and the three courtyards (north, middle, south).
    outer = s.ring([(89.1, 18.8), (65.7, 18.8), (65.7, 8.9), (55.2, 8.9), (-52.2, 8.8), (-52.2, 18.6), (-73.7, 18.6),
                    (-73.6, -65.2), (-52.9, -65.1), (-53.0, -54.7), (56.0, -54.5), (69.4, -54.5), (69.4, -65.9),
                    (89.2, -65.9)])
    courts = [s.box(38.1, 65.6, -37.9, -9.5), s.box(-6.4, 22.0, -37.0, -9.6), s.box(-51.3, -23.4, -36.9, -9.6)]
    rings = [outer] + courts
    wall = 25.0
    p = [[rings, 0, wall, 0, '', None, 0]]
    # The cornice under the balustrade, standing a little proud of the outer fronts.
    p.append(part(s.box(65.2, 89.7, -66.4, 19.3), wall - 1.5, wall - 0.5))
    p.append(part(s.box(-74.2, -51.7, -66.4, 19.1), wall - 1.5, wall - 0.5))
    p.append(part(s.box(-52.2, 65.7, 8.4, 9.4), wall - 1.5, wall - 0.5))
    p.append(part(s.box(-52.2, 65.7, -55.1, -54.1), wall - 1.5, wall - 0.5))
    # The roofs: hipped over the two end wings, ridged along the long wings and across the two inner wings.
    p.append(part(s.box(65.7, 89.2, -65.9, 18.8), wall, wall + 6.0, 6.0, 'hipped'))
    p.append(part(s.box(-73.7, -52.2, -65.9, 18.6), wall, wall + 6.0, 6.0, 'hipped'))
    p.append(part(s.box(-52.2, 65.7, -9.5, 8.9), wall, wall + 5.5, 5.5, 'gabled'))
    p.append(part(s.box(-52.2, 65.7, -54.6, -37.0), wall, wall + 5.5, 5.5, 'gabled'))
    p.append(part(s.box(22.0, 38.1, -37.0, -9.5), wall, wall + 5.0, 5.0, 'gabled'))
    p.append(part(s.box(-23.4, -6.4, -37.0, -9.5), wall, wall + 5.0, 5.0, 'gabled'))
    # Its mark: the long red front under its roof, three storeys, the arcaded ground floor, the end wings forward.
    mark = ['...........',
            '...........',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # From the park on the east, looking west-north-west at the long east front and the south end wing.
    return {'o': rings, 'p': p, 'v': 285, 'g': mark}
