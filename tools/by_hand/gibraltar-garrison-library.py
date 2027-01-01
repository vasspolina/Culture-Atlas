"""Gibraltar Garrison Library, Library Ramp, Gibraltar: a long two-storey stone house of seven bays under a low hipped
slate roof, built for the garrison's officers and opened in 1804, with a square wing at its south end toward the
garden terrace (ggl.gi; Gibraltar Heritage Trust).

Sources: OpenStreetMap's outline (way 173820164, named Garrison Library); Esri's aerial view, for the two roofs; the
library's own photographs (ggl.gi/architecture) and the Gibraltar Heritage Trust's page on it, which show the west
front over its balustraded garden, the arched door in the north end and the tiled terrace on the east.
Measured: the plan (OpenStreetMap). No height is published.
Estimated from the photographs, taking the arched door as 3 m and counting two tall storeys: cornice and parapet
10.5 m, ridge 12.5 m; the wing a little lower.
The frame runs north (`along`) and east (`out`); the house itself lies 13 degrees east of north.
"""


def draw(h):
    s = h.site(0)
    part = h.part
    main = [(-15.1, -9.0), (13.2, -2.3), (10.8, 8.0), (-17.4, 1.2)]
    wing = [(-23.2, -0.6), (-17.2, 1.1), (-10.8, 2.9), (-13.1, 12.6), (-25.6, 9.6)]
    p = [part(s.ring(main), 0, 12.5, 2.0, 'hipped'),
         part(s.ring(wing), 0, 11.0, 1.5, 'hipped')]
    o = [(-15.1, -9.0), (13.2, -2.3), (10.8, 8.0), (-10.8, 2.9), (-13.1, 12.6), (-25.6, 9.6), (-23.2, -0.6), (-17.4, 0.8)]
    mark = ['...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [s.ring(o)], 'p': p, 'v': 103, 'g': mark}
