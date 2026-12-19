"""Kimmel Center for the Performing Arts, 300 South Broad Street (Rafael Vinoly Architects, 1998 to 2001), home of the
Philadelphia Orchestra in Marian Anderson Hall (formerly Verizon Hall).

The block between Broad Street (east), Spruce Street (north) and 15th Street (west): a brick perimeter building with a
glass barrel vault over both halls and the plaza between them, its arched glass end facing Broad Street. Sources: the
Wikimedia Commons view from Broad and Spruce ("Kimmel Center for the Performing Arts (53587020645).jpg"), the interior
view "KimmelCenterInteriorNight.JPG", OpenStreetMap (way 183519384, the outline, and way 340439795, the vault's
footprint, 107 by 52 m, tagged with a round roof), Modern Steel (2003: the vault about 160 ft above the plaza), Ensemble
Arts (more than 150 ft high), ArchEyes (an elliptical vault spanning nearly 150 ft), and the Kimmel's own description
(brick walls about as high as the neighbouring University of the Arts). Published: the vault's height, taken as 47 m
between the two figures, and its span. Estimated from the photograph: the brick walls at 22 m, the vault springing at
18 m, the cantilevered terraces on Broad Street, the glass lift tower at 31 m and the plant box on the Spruce side.
The halls inside (the cello-shaped hall, the Perelman Theater's 87 ft cube) stand under the glass and are not drawn.
`along` runs west to east along Spruce Street, from 15th Street towards Broad; `out` runs south, away from Spruce
Street; the origin is the middle of the vault. The Spruce frontage is at out = -38, the Broad frontage at along = 62 to 67.
"""


def draw(h):
    s = h.site(99, 39.9467278, -75.1657711)
    part = h.part
    p = []
    # The glass barrel vault: 107 m long, 52 m across, springing at 18 m and rising to 47 m.
    p.append(part(s.box(-53.5, 53.5, -26.2, 26.2), 0, 47.0, 29.0, 'round'))
    # The brick perimeter: along Spruce Street, along the south side, and on 15th Street.
    p.append(part(s.box(-59.5, 53.5, -38.0, -26.2), 0, 22.0))
    p.append(part(s.box(-62.0, 60.5, 26.2, 41.5), 0, 22.0))
    p.append(part(s.box(-62.0, -53.5, -26.2, 26.2), 0, 22.0))
    # The corner of Broad and Spruce: a brick block, and the plant box behind it on the Spruce side.
    p.append(part(s.box(53.5, 62.5, -37.8, -14.0), 0, 22.0))
    p.append(part(s.box(38.0, 56.0, -36.5, -27.0), 22.0, 27.0))
    # Broad Street south of the corner: a glazed ground floor under two cantilevered terrace decks.
    p.append(part(s.box(53.5, 64.0, -14.0, 34.0), 0, 9.5))
    p.append(part(s.box(53.5, 68.5, -14.0, 36.0), 9.5, 13.0))
    p.append(part(s.box(53.5, 64.5, -14.0, 34.0), 13.0, 17.0))
    p.append(part(s.box(53.5, 67.0, -14.0, 35.0), 17.0, 18.5))
    # The glass lift tower at the south end of the Broad Street front.
    p.append(part(s.box(55.0, 61.0, 29.0, 36.0), 0, 31.0))
    # The ground it covers, as OpenStreetMap outlines it (along, out).
    outline = [(-62.1, -15.4), (-59.5, -15.3), (-59.3, -34.0), (-50.0, -33.9), (-50.0, -38.4), (22.5, -37.7), (22.5, -33.6),
               (62.0, -33.2), (61.9, -20.6), (67.2, -20.6), (66.9, 22.1), (61.1, 22.0), (60.9, 41.9), (35.8, 41.9),
               (25.4, 39.6), (19.9, 38.4), (19.1, 41.9), (5.8, 39.1), (0.6, 37.9), (-1.0, 40.9), (-8.9, 39.0),
               (-14.5, 39.0), (-15.0, 40.9), (-23.6, 39.4), (-23.5, 41.9), (-35.3, 41.8), (-35.5, 33.9), (-38.7, 33.9),
               (-38.5, 41.8), (-50.7, 41.6), (-50.7, 34.3), (-60.2, 34.0), (-60.2, 15.8), (-62.5, 15.8)]
    # Its mark: the arched glass end of the vault over the brick walls, as seen from Broad Street.
    mark = ['...#####...',
            '..#.....#..',
            '.#.......#.',
            '.#.......#.',
            '#.........#',
            '#.........#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the corner of Broad and Spruce, as in the photograph: the camera looks south-west at the vault's end.
    return {'o': [s.ring(outline)], 'p': p, 'v': 245, 'g': mark}
