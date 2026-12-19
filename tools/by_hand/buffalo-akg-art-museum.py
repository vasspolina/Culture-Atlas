"""Buffalo AKG Art Museum, 1285 Elmwood Avenue, Buffalo: three buildings on the edge of Delaware Park.

The Robert and Elisabeth Wilmers Building (the 1905 Albright Art Gallery, Edward B. Green, Greek Revival marble), the
Seymour H. Knox Building (Gordon Bunshaft of SOM, 1962: low stone-walled galleries round a court, a black glass
auditorium box at the south end; the court roofed in 2023 by Olafur Eliasson and Sebastian Behmann's Common Sky) and
the Jeffrey E. Gundlach Building (OMA / Shohei Shigematsu, 2023: a box of stacked galleries in a faceted glass veil),
joined to the Wilmers by the curving, raised John J. Albright Bridge.

Sources: OpenStreetMap's outlines for the four (Wilmers, Knox, Gundlach, the bridge, and the parts inside them), which
match Esri satellite imagery to within about 4 m; Wikimedia Commons photographs: the east front from the lawn
("20190611 - 22 - Albright-Knox Art Gallery.jpg"), the west rotunda from Elmwood Avenue ("Albright-Knox Art Gallery 1.jpg",
the 2012 view from the northwest, and the 1913 panorama), the Bunshaft box ("... (Bunshaft Annex).jpg"), and two drone
views of April and May 2023 ("2023.04.28_AKGConstructionDroneStills-2.jpg", "Buffalo AKG Construction.jpg").
Published: the Gundlach Building's 65 ft (19.8 m) height (OMA fact sheet) and the court's 6,000 sq ft. Estimated from the
photographs, scaled by the 15 m width of the east portico: the 1905 building's podium (3.5 m), its colonnade cornice
(12.5 m), the central hall's eaves and ridge (15 m, 18.5 m), the wings' pediments (15 m); the Knox walls (5 m) and its
box (9.5 m); the bridge's band (3.5 to 8 m above the ground); the Gundlach veil's bulge and the roof box's size;
the rise of the Common Sky canopy.

`along` runs north, up the 1905 building's east front; `out` runs east, towards Lincoln Parkway and Hoyt Lake. The
frame is at the pin, which falls inside the 1905 building.
"""


def draw(h):
    s = h.site(0)
    part = h.part
    p = []

    def ring(pts):            # OpenStreetMap corners, given as (metres east, metres north) of the pin
        return s.ring([(n, e) for e, n in pts])

    # The Wilmers Building (1905). The granite podium on the Elmwood side, round the half rotunda.
    p.append(part(s.box(1.5, 29.1, -24.3, -4.0), 0, 3.5))
    # The two wings, each a temple with a pediment at both ends, east and west.
    p.append(part(s.box(40.2, 51.2, -13.5, 34.0), 0, 15.0, 2.5, 'gabled'))
    p.append(part(s.box(-21.2, -10.5, -14.5, 33.8), 0, 15.0, 2.5, 'gabled'))
    p.append(part(s.box(-21.2, -9.1, -14.5, -4.5), 0, 12.5))
    # The spine between them, colonnaded on the east, with skylit flat roofs.
    p.append(part(s.box(-10.5, 40.2, -4.2, 24.3), 0, 13.0))
    # The central hall, running east into the hexastyle portico on the park side.
    p.append(part(s.box(7.8, 22.7, -4.2, 29.8), 0, 18.5, 3.5, 'gabled'))
    # The half rotunda on the west: a ring of Ionic columns, then two stepped drums.
    ca, co = 15.0, -4.2
    import math
    def half(r, step=12):
        pts = [(ca + r * math.cos(math.radians(t)), co - r * math.sin(math.radians(t))) for t in range(0, 181, step)]
        return s.ring(pts + [(ca - r, co + 1.5), (ca + r, co + 1.5)])
    p.append(part(half(11.8), 0, 12.5))
    p.append(part(half(10.2), 12.5, 14.0))
    p.append(part(half(8.8), 14.0, 15.3))
    # The steps down to the park, east of the portico.
    p.append(part(s.box(9.0, 21.5, 29.8, 40.0), 0, 1.5))

    # The Knox Building (1962): low stone walls round the court, a short wing on each side.
    knox = [(-7.9, -21.2), (26.9, -21.2), (26.8, -37.2), (33.7, -37.2), (33.7, -47.1), (26.8, -47.1), (26.6, -93.6),
            (-8.3, -93.5), (-8.1, -46.5), (-12.8, -46.5), (-12.7, -37.0), (-8.4, -37.0)]
    p.append(part(ring(knox), 0, 5.0))
    # Common Sky: the glass and mirror canopy over the court, rising above the walls.
    p.append(part(s.box(-54.0, -26.5, -2.8, 24.0), 5.0, 9.0, 4.0, 'dome'))
    # Bunshaft's black glass box over the auditorium.
    p.append(part(ring([(-3.3, -89.9), (-3.0, -64.4), (21.8, -64.6), (21.6, -90.1)]), 5.0, 9.5))

    # The Gundlach Building (2023): a glazed ground floor set in, the veil bulging out at the second floor and leaning
    # in to the flat roof of the gallery box, 19.8 m up.
    g = [(-83.2, 50.9), (-85.5, 63.7), (-85.3, 80.0), (-82.6, 92.2), (-69.1, 95.0), (-54.0, 94.8), (-39.3, 90.4),
         (-37.2, 77.7), (-37.7, 63.1), (-38.9, 52.6), (-39.1, 50.2), (-54.1, 46.9), (-68.7, 47.2)]
    ce, cn = sum(e for e, n in g) / len(g), sum(n for e, n in g) / len(g)
    def scaled(f):
        return ring([(ce + (e - ce) * f, cn + (n - cn) * f) for e, n in g])
    for f, z0, z1 in ((0.93, 0, 4.5), (1.0, 4.5, 10.0), (0.95, 10.0, 13.5), (0.88, 13.5, 16.8), (0.80, 16.8, 19.8)):
        p.append(part(scaled(f), z0, z1))

    # The John J. Albright Bridge: a mirrored band on posts, curving from the Gundlach to the Wilmers' north wing.
    bridge = [(-38.9, 52.6), (-38.4, 56.6), (-23.8, 56.7), (-21.7, 57.8), (-21.1, 60.1), (-21.2, 70.6), (-19.5, 76.4),
              (-16.8, 79.5), (-14.0, 81.1), (-10.8, 82.0), (-6.4, 81.7), (-3.7, 80.6), (-0.5, 78.1), (2.2, 72.8),
              (2.3, 51.2), (-1.3, 51.3), (-1.0, 71.6), (-1.7, 73.7), (-3.6, 76.3), (-7.1, 78.2), (-9.5, 78.4),
              (-13.0, 77.5), (-15.8, 75.2), (-17.0, 72.8), (-17.6, 59.2), (-18.4, 56.6), (-19.8, 54.8), (-21.9, 53.4),
              (-23.3, 53.0)]
    p.append(part(ring(bridge), 3.5, 8.0))

    # The ground: OpenStreetMap's outlines of the Wilmers, the Knox, the Gundlach and the bridge.
    wilmers = [(-7.9, -21.2), (-14.5, -21.2), (-14.5, -9.1), (-4.5, -9.1), (-4.2, 1.4), (-24.3, 1.5), (-24.3, 29.1),
               (-3.7, 29.1), (-3.5, 40.0), (-13.5, 40.0), (-13.5, 51.3), (34.0, 51.2), (34.0, 41.1), (24.3, 41.1),
               (24.2, 22.7), (29.8, 22.7), (29.8, 7.8), (24.3, 7.8), (24.3, -10.5), (33.8, -10.5), (33.8, -21.3)]
    o = [ring(wilmers), ring(knox), ring(g), ring(bridge)]
    # Its mark: the east front, the portico's pediment between the wings' pediments, columns on the podium.
    mark = ['.....#.....',
            '....###....',
            '##.#####.##',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    # Seen from the lawn on the park side, as in the photographs: the camera looks west-northwest at the portico,
    # the Knox to its left.
    return {'o': o, 'p': p, 'v': 285, 'g': mark}
