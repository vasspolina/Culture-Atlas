"""Everson Museum of Art, 401 Harrison Street, Syracuse (I. M. Pei, 1968).

From the view across the fountain plaza on the north side (Wikimedia Commons, "Everson Museum rear.jpg"), Esri World
Imagery of the roofs, the OpenStreetMap footprint (way 296888862, named and tagged I. M. Pei) and the published
description: four (here five, as the roofs show) windowless concrete gallery boxes, cantilevered over a recessed ground
floor and set in a pinwheel round a central sculpture court, published as 35 ft (10.7 m) high. The box sizes are read
from the aerial view (north box 16.7 x 14.2 m, south box 16.6 x 14.2 m, west 11 x 14 m, east 14 x 16.7 m, northeast
11.7 x 10.6 m), moved 2 m west against the lean of the photograph so they sit on OpenStreetMap's outline. Heights are
estimates from the photograph and the shadows: the north and south boxes about 14.5 m, the others 12 to 13 m, the
underside of the cantilevers about 4.8 m, the court roof about 11.5 m. The low block to the west (OSM way 296888863) is
a separate building and is left out. `along` runs north and `out` east, in metres from the pin; written below as boxes
in (east, north).
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def box(x0, x1, y0, y1):
        return s.box(y0, y1, x0, x1)

    lift = 4.8          # underside of the cantilevered boxes
    p = []
    # The central sculpture court with its skylit roof, and the glazed links between the boxes.
    p.append(part(box(-13.5, 3.1, -7.8, 7.4), 0, 11.5))
    p.append(part(box(3.1, 10.4, 2.7, 7.4), 0, 11.0))
    p.append(part(box(6.3, 10.4, 7.4, 14.2), 0, 11.5))
    p.append(part(box(-0.3, 3.1, -14.0, -7.8), 0, 11.0))
    # The gallery boxes: a recessed ground floor under each, the box itself overhanging it on its outer sides.
    boxes = [
        # (box east from, to, north from, to, top), (ground floor under it)
        ((-10.4, 6.3, 7.4, 21.6, 14.5), (-6.8, 4.0, 7.4, 17.6)),       # north, deep overhang toward the plaza
        ((-24.5, -13.5, -3.6, 10.5, 12.5), (-21.0, -13.5, -1.0, 8.0)),  # west
        ((-16.9, -0.3, -22.0, -7.8, 14.5), (-13.8, -0.3, -18.8, -7.8)),  # south, toward Harrison Street
        ((3.1, 17.0, -14.0, 3.6, 13.0), (3.1, 14.0, -11.0, 3.6)),       # east
        ((10.4, 22.0, 3.6, 14.2, 12.0), (10.4, 19.0, 3.6, 14.2)),       # northeast, its ground wall nearly flush
    ]
    for (x0, x1, y0, y1, top), (gx0, gx1, gy0, gy1) in boxes:
        p.append(part(box(gx0, gx1, gy0, gy1), 0, lift))
        p.append(part(box(x0, x1, y0, y1), lift, top))
    # The lower service strip along the east side.
    p.append(part(box(17.0, 22.0, -14.0, 3.6), 0, 8.0))
    # The ground the building covers: the outer edge of the boxes.
    ring = [(-10.4, 21.6), (6.3, 21.6), (6.3, 14.2), (22.0, 14.2), (22.0, -14.0), (-0.3, -14.0), (-0.3, -22.0),
            (-16.9, -22.0), (-16.9, -7.8), (-13.5, -7.8), (-13.5, -3.6), (-24.5, -3.6), (-24.5, 10.5), (-13.5, 10.5),
            (-13.5, 7.4), (-10.4, 7.4)]
    o = s.ring([(y, x) for x, y in ring])
    # Its mark: the view from the plaza, the big box over its dark recess, the smaller box beside it.
    mark = ['...........',
            '#######....',
            '#######.###',
            '#######.###',
            '#######.###',
            '#######.###',
            '.#####..#.#',
            '.#####..#.#',
            '###########']
    # Seen from the fountain plaza to the northeast, as in the photograph: the camera looks southwest.
    return {'o': [o], 'p': p, 'v': 215, 'g': mark}
