"""National Gallery in Bulawayo, Douslin House (Willoughby's Building, 1901), corner of Joshua Nkomo Street and
Leopold Takawira Avenue.

From photographs of the corner (Bulawayo Publicity Association) and of the avenue front from both ends (Flickr), and
Esri's aerial view. Two storeys on two streets behind a two-storey veranda on iron columns; a parapet with three
gables on each street, one beside the corner, a wider one in the middle and one at the end; two green-roofed wings back
from the corner range, with a courtyard between them open to the east.

Measured: the outline and the veranda, from OpenStreetMap, which the aerial view bears out. Estimated from people in the
corner photograph: veranda floor 4.9 m, veranda eaves 8.6 m, parapet 10.9 m, gables 14 m; the ridges behind are lower
than the gables. The courtyard side was seen only from above. `along` runs east-south-east with the avenue from the street
corner, `out` south-south-west to the avenue, so the building lies at out below 0.
"""


def draw(h):
    lat, lon = h.pin
    k = h.site(0).k
    s = h.site(105.4, lat - 11.5 / 111320, lon - 10.5 / k)
    part = h.part
    V = 4.6                                    # depth of the veranda
    E, N = 47.2, -41.3                         # the east and north ends
    WN = -35.8                                 # the veranda's north end on Nkomo Street
    y0, y1, yc = -17.0, -26.9, 19.2            # the courtyard: its two sides and its west end
    p = []
    # The ranges, with roofs behind the parapets.
    p.append(part(s.box(V, E, y0, -V), 0, 10.0))
    p.append(part(s.box(V, yc, N, y0), 0, 10.0))
    p.append(part(s.box(yc, E, N, y1), 0, 9.0))
    p.append(part(s.box(V + 1, E, y0, -V - 0.8), 10.0, 12.6, 2.6, 'gabled'))
    p.append(part(s.box(V + 1, yc, N + 7, -V - 0.8), 10.0, 12.6, 2.6, 'gabled'))
    p.append(part(s.box(V + 1, E, N, y1), 9.0, 12.2, 3.2, 'gabled'))
    # Parapet and cornice on the two streets.
    p.append(part(s.box(V, E, -V - 0.4, -V), 10.0, 10.9))
    p.append(part(s.box(V, V + 0.4, N, -V), 10.0, 10.9))
    p.append(part(s.box(V - 0.3, E, -V, -V + 0.3), 9.6, 10.0))
    p.append(part(s.box(V - 0.3, V, N, -V + 0.3), 9.6, 10.0))
    # The gables: a broad block with a round head between two small shoulders.
    def gable(c, w, avenue):
        def b(d0, d1, z0, z1, roof=0, shape=''):
            ring = s.box(c + d0, c + d1, -V - 0.9, -V + 0.1) if avenue else s.box(V - 0.1, V + 0.9, -(c + d1), -(c + d0))
            p.append(part(ring, z0, z1, roof, shape))
        b(-w, w, 10.0, 12.9)
        b(-w - 0.25, w + 0.25, 12.9, 13.2)
        # The head, stepped, because its long side must run with the wall.
        b(-w * 0.72, w * 0.72, 13.2, 13.7)
        b(-w * 0.4, w * 0.4, 13.7, 14.2)
    for c, w in ((7.4, 2.1), (25.5, 3.0), (43.6, 2.1)):
        gable(c, w, True)
    for c, w in ((7.4, 2.1), (20.5, 3.0), (33.4, 2.1)):
        gable(c, w, False)
    # The veranda: floor, rail, columns, and a roof that falls to each street.
    p.append(part(s.box(0, E, -V, 0), 4.5, 4.9))
    p.append(part(s.box(0, V, WN, -V), 4.5, 4.9))
    p.append(part(s.box(0, E, -0.15, 0), 4.9, 5.9))
    p.append(part(s.box(0, 0.15, WN, 0), 4.9, 5.9))
    p.append([[s.ring([(0, 0), (V, -V), (E, -V), (E, 0)])], 8.3, 9.5, 0.9, 'skillion', 195.4, 0])
    p.append([[s.ring([(0, 0), (0, WN), (V, WN), (V, -V)])], 8.3, 9.5, 0.9, 'skillion', 285.4, 0])
    c = 0.16
    for i in range(16):
        a = 0.3 + i * (E - 0.6) / 15
        p.append(part(s.box(a - c, a + c, -0.3 - c, -0.3 + c), 0, 8.4))
    for i in range(1, 13):
        o = -0.3 + i * (WN + 0.6) / 12
        p.append(part(s.box(0.3 - c, 0.3 + c, o - c, o + c), 0, 8.4))
    o = s.ring([(0, 0), (E, 0), (E, y0), (yc, y0), (yc, y1), (E, y1), (E, N), (V, N), (V, WN), (0, WN)])
    mark = ['.#...#...#.',
            '###.###.###',
            '###.###.###',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [o], 'p': p, 'v': 60, 'g': mark}
