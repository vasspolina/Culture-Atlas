"""Abbey Theatre, 26 Lower Abbey Street, Dublin (Michael Scott and Partners, designed 1959, opened 18 July 1966; the stone
portico on Marlborough Street added later by the same practice).

From the Wikimedia Commons photographs "Abbey Theatre, Dublin 1.jpg" (the corner of Abbey Street and Marlborough Street,
seen from the northwest), "Abbey Theatre exterior.jpg" and "Facade Abbey Theatre Dublin.jpg" (the portico head on),
"Walking Festival to End Dereliction, Dublin 2021 22/24.jpg" (the portico from the south, along Marlborough Street), and
Esri aerial imagery. A grey brick box covers the whole corner site, a continuous band of glazing round its top storey;
the fly tower, a plain concrete box, stands above it at the east end, over the stage; the portico, two storeys of stone
frame in four bays (a colonnade under the foyer bar), stands forward of the brick on Marlborough Street at the south end
of that face, a steel canopy north of it and a rounded glazed room on its top. No heights are published: the main block
(16.5 m, its glazed band from 13 m), the portico (11.3 m, the colonnade 4.8 m), the glazed room (14.2 m) and the fly
tower (25 m) are estimated from door heights and brick courses in the photographs; the fly tower's place (east end,
about 14 by 24 m) is read from the photograph from the corner and from the aerial view, which leans. The plan is
OpenStreetMap's outline (way 233493662: 37.4 m on Abbey Street, 32.3 m on Marlborough Street), which is right.
`along` runs east down Lower Abbey Street from the Marlborough Street corner; `out` runs south from Abbey Street towards
the quays; the Marlborough Street front is at along = 0.
"""
import math


def draw(h):
    s = h.site(75.4, 53.34864, -6.257454)     # the corner of Lower Abbey Street and Marlborough Street
    part = h.part
    p = []
    L, D = 37.4, 32.3                          # the site: frontage on Abbey Street, depth on Marlborough Street
    # The brick box, and its top storey of glazing standing a little proud of the brick.
    p.append(part(s.box(0, L, 0, D), 0, 13.0))
    p.append(part(s.box(-0.3, L, -0.3, D), 13.0, 16.5))
    # The fly tower over the stage at the east end.
    p.append(part(s.box(23.0, L, 4.0, 28.0), 16.5, 25.0))
    # Plant rooms on the roof between the glazed band and the fly tower, as the aerial view shows them.
    p.append(part(s.box(9.0, 15.0, 13.0, 19.0), 16.5, 19.0))
    p.append(part(s.box(15.0, 21.0, 16.0, 21.0), 16.5, 19.0))
    # The portico: five stone piers carrying the foyer bar, the doors set back behind them.
    p.append(part(s.box(-0.6, 0.5, 16.0, D), 0, 4.8))
    for o in (16.0, 19.85, 23.7, 27.55, 31.4):
        p.append(part(s.box(-2.0, -1.1, o, o + 0.9), 0, 4.8))
    p.append(part(s.box(-2.0, 0.5, 16.0, D), 4.8, 11.3))
    # The rounded glazed room on the portico's north end.
    half = [(0.5 + 3.6 * math.cos(math.radians(d)), 20.0 + 3.6 * math.sin(math.radians(d))) for d in range(90, 271, 15)]
    p.append(part(s.ring(half), 11.3, 14.2))
    # The steel canopy north of the portico, over the side entrance.
    p.append(part(s.box(-3.2, 0, 9.9, 16.0), 4.0, 4.5))
    # The outline OpenStreetMap maps, the curve of the portico front included.
    o = s.ring([(0, 32.3), (0, 22.6), (-1.1, 20.8), (-2.0, 18.5), (-2.1, 16.2), (-2.0, 14.5), (-1.2, 11.8), (0, 9.9),
                (0, 0), (37.4, 0), (37.3, 10.1), (37.4, 31.7)])
    # Its mark: the portico head on, the four bays of glazing over the sign band and the colonnade.
    mark = ['#########',
            '#.#.#.#.#',
            '#.#.#.#.#',
            '#.#.#.#.#',
            '#########',
            '#########',
            '#.#.#.#.#',
            '#.#.#.#.#',
            '#.#.#.#.#']
    # Seen from the corner of Abbey Street and Marlborough Street, as in the photographs: looking southeast at the
    # portico, the long brick face and the fly tower behind.
    return {'o': [o], 'p': p, 'v': 120, 'g': mark}
