"""The National Museum of Western Art, Ueno Park, Tokyo: the main building (Le Corbusier, 1959) and the New Wing
(Maekawa Kunio, 1979) behind it. The 1997 exhibition hall lies under the forecourt and is not drawn.

Sources: OpenStreetMap's outlines of both buildings (way 145344184, the main building, a square of 40.6 by 40.5 m; way
145344123, the New Wing round its garden), the two Commons photographs on the museum's Wikipedia page ("National museum
of western art05s3200.jpg", the forecourt front seen square on; "National museum of western art01_1920.jpg", the same
front from the west), and Esri satellite imagery of the roof. Published: the square plan with seven columns a side, the
building area of 1,587 m2 (Ministry of Land, Infrastructure, Transport and Tourism), three floors above ground with
mezzanines, the glazed pyramidal skylight over the 19th Century Hall, the four daylight troughs, and the New Wing's two
floors above ground. Estimated from the photographs: the parapet at 11.5 m, the panelled box from 3.8 m over the glazed
ground floor, the entrance canopy and the window box above it at the east end of the front; from the satellite view,
the troughs' pinwheel and the skylight's size; the skylight and troughs are kept low, since none shows above the parapet
from the forecourt. The New Wing's 9.5 m is read from the front photograph (OpenStreetMap gives 14.4 m), and its skylit
east gallery from the satellite view.

`along` runs along the front that faces the forecourt, southwest, from the building's south corner (0) to its west
corner (40.6); `out` runs into the building, northeast, from that front (0) to the back (40.5).
"""


def draw(h):
    s = h.site(299.15, 35.7151162, 139.7759661)
    part = h.part
    W, D = 40.6, 40.5
    p = []
    # The glazed ground floor, set back behind the pilotis, and the front row of seven columns.
    p.append(part(s.box(1.0, W - 1.0, 2.0, D), 0, 3.8))
    for i in range(7):
        p.append(part(s.circle(1.25 + 6.35 * i, 1.0, 0.35, 10), 0, 3.8))
    # The panelled box of the galleries, raised on the columns, to the parapet.
    p.append(part(s.box(0, W, 0, D), 3.8, 11.5))
    # At the east end of the front: the entrance canopy on its wall and column, and the window box above it.
    p.append(part(s.box(2.0, 13.5, -7.0, 0), 3.8, 5.2))
    p.append(part(s.box(3.0, 3.6, -6.5, 0), 0, 3.8))
    p.append(part(s.circle(12.8, -6.3, 0.35, 10), 0, 3.8))
    p.append(part(s.box(7.5, 13.7, -1.5, 0), 5.2, 9.6))
    # The small window box high on the northwest side.
    p.append(part(s.box(W, W + 1.2, 2.0, 7.0), 6.4, 9.6))
    # On the roof: the four daylight troughs in a pinwheel and the pyramidal skylight over the 19th Century Hall.
    p.append(part(s.box(4.0, 30.0, 4.0, 10.0), 11.5, 12.4))
    p.append(part(s.box(30.6, 36.6, 4.0, 30.0), 11.5, 12.4))
    p.append(part(s.box(10.6, 36.6, 30.5, 36.5), 11.5, 12.4))
    p.append(part(s.box(4.0, 10.0, 10.5, 36.5), 11.5, 12.4))
    p.append(part(s.box(14.3, 26.3, 14.25, 26.25), 11.5, 14.2, 2.4, 'pyramidal'))
    # The New Wing, as OpenStreetMap outlines it, and the long skylit roof of its east gallery.
    wing = [[139.7754937, 35.7154705], [139.7757259, 35.7158117], [139.7757869, 35.7157843], [139.7759474, 35.7160202],
            [139.77604, 35.7159786], [139.7760543, 35.7159996], [139.7764964, 35.7158012], [139.7764449, 35.7157255],
            [139.7764762, 35.7157114], [139.7763101, 35.7154674], [139.7761487, 35.7155398], [139.7763108, 35.7157779],
            [139.7761303, 35.7158589], [139.7760978, 35.7158111], [139.7760354, 35.7158391], [139.7759036, 35.7156454],
            [139.7758062, 35.7156891], [139.7756815, 35.7155059], [139.7757101, 35.7154931], [139.7756472, 35.7154016]]
    wing = wing + [wing[0]]
    p.append([[wing], 0, 9.5, 0, '', None, 0])
    gallery = [[139.7761487, 35.7155398], [139.7763101, 35.7154674], [139.7764762, 35.7157114], [139.7763108, 35.7157779]]
    p.append([[gallery + [gallery[0]]], 0, 11.5, 2.0, 'gabled', None, 0])
    main = s.box(0, W, 0, D)
    mark = ['###########',
            '###########',
            '######..###',
            '######..###',
            '###########',
            '...........',
            '.#..#..####',
            '.#..#..#..#']
    # Seen from the forecourt, as in the photographs: the camera looks northeast at the front.
    return {'o': [main, wing], 'p': p, 'v': 29, 'g': mark}
