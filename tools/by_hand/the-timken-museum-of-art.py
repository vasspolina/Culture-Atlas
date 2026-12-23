"""Timken Museum of Art, Balboa Park, San Diego: Frank L. Hope and Associates, opened October 1965 on the site of the
Home Economy Building (torn down 1963). A low, flat-roofed modernist pavilion of travertine panels and bronze, on a
podium on the east side of the Plaza de Panama, east of the San Diego Museum of Art.
The famous side faces west onto the plaza: a long travertine front range, flat-roofed under a dark fascia, with a recessed
bronze-and-glass entrance loggia left of centre, reached by a broad flight of steps. Behind it, across two small open
courts, the gallery block: three bays north and three south (narrow, wide, narrow) under low pyramidal skylight roofs,
joined by a central hall with a raised lantern; the galleries are lit from above.
Sources: OpenStreetMap's outline (way 31240330, "Timken Museum of Art", height 10.5 m marked as estimated), which
matches Esri aerial imagery and is kept as the outline; that imagery for the plan of the roofs (the six skylights, the
central lantern, the courts, the passage from the loggia to the hall); the Wikimedia Commons photograph of the entrance
front (Timken_Museum_of_Art,_San_Diego_01.jpg); Wikipedia for architect and date. No heights are published: the walls
(about 6.5 m above the plaza, podium included), the skylights (to 8.3 m), the lantern (to 8.8 m) and the loggia's
depth are estimated from the photograph against the stair rail and the doors.
The frame is plain east and north of the pin, in metres: `x` east, `y` north; the plaza front is at x = -15.6.
"""


def draw(h):
    s = h.site(90)                    # along = east, out = south
    part = h.part

    def box(x0, x1, y0, y1):
        return s.box(x0, x1, -y1, -y0)

    p = []
    # The front range along the plaza, flat-roofed, with the entrance loggia recessed into it under the roof slab.
    p.append(part(box(-15.6, -8.4, 3.2, 13.6), 0, 6.5))
    p.append(part(box(-15.4, -8.4, -14.5, -2.6), 0, 6.5))
    p.append(part(box(-12.6, -8.4, -2.6, 3.2), 0, 6.5))
    p.append(part(box(-15.5, -12.6, -2.6, 3.2), 4.8, 6.5))
    # The passage from the loggia east to the central hall, between the two open courts.
    p.append(part(box(-8.5, -3.6, -3.6, 1.4), 0, 6.0))
    # The gallery block: the central hall and its raised lantern.
    p.append(part(box(-3.6, 15.6, -5.0, 4.3), 0, 6.5))
    p.append(part(box(1.9, 9.4, -2.5, 1.2), 6.5, 8.8, 1.2, 'hipped'))
    # Three galleries north and three south of it, each under a low pyramidal skylight roof.
    for y0, y1 in ((4.3, 14.9), (-15.9, -5.0)):
        for x0, x1 in ((-3.6, 0.9), (0.9, 10.1), (10.1, 15.6)):
            p.append(part(box(x0, x1, y0, y1), 0, 6.5))
            p.append(part(box(x0 + 0.4, x1 - 0.4, y0 + 0.4, y1 - 0.4), 6.5, 8.3, 1.8, 'hipped' if x1 - x0 < 6 else 'pyramidal'))
    # The ground the museum covers, as OpenStreetMap outlines it (x east, y north of the pin, metres).
    outline = [(-3.7, -3.6), (-8.5, -3.6), (-8.4, -12.2), (-8.4, -14.4), (-15.3, -14.5), (-15.4, -1.3), (-15.7, 13.6),
               (-8.5, 13.7), (-8.4, 10.9), (-8.5, 1.4), (-3.6, 1.4), (-3.5, 10.9), (-3.6, 14.9), (15.6, 14.9),
               (15.6, -15.9), (-3.6, -15.9), (-3.7, -11.8)]
    o = [s.at(x, -y) for x, y in outline]
    # Its mark: the travertine front from the plaza, the open loggia with its bronze posts, the steps below.
    mark = ['###########',
            '###########',
            '####.#.####',
            '####.#.####',
            '####.#.####',
            '####.#.####',
            '..#######..']
    # Seen from the Plaza de Panama: the camera looks east at the front.
    return {'o': [o + [o[0]]], 'p': p, 'v': 90, 'g': mark}
