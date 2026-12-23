"""Brooklyn Museum, 200 Eastern Parkway (McKim, Mead & White, 1893-1927; entrance pavilion Polshek Partnership, 2004).

Sources: the building's Wikipedia article (a neoclassical/Beaux-Arts steel frame clad in masonry, three tall storeys;
L-shaped; north facade on Eastern Parkway 510 ft / 160 m wide, made of west and east wings flanking a projecting
central pavilion with a six-column Ionic portico and pediment, a low saucer dome above it, end pavilions that project
slightly; only the northern wings and the light court behind the east wing were built; nothing behind the west wing;
the 2004 entrance a glass pavilion on a semicircular plan in front of the portico), and OpenStreetMap's outline (way
1432069915, tagged Brooklyn Museum, Q632682) and its part (way 250229991), which give the plan: the facade line, the
22 m deep west wing, the portico's projection, the deep block behind the east wing and the half-round pavilion. The
outline's 160 m frontage matches the published width. No photograph could be downloaded (Wikimedia was refusing
requests); the massing follows the published description and the mapped plan.
Published: the 160 m frontage, the plan (mapped). Estimated: every height: wings to the cornice 24 m, end pavilions
26 m, central pavilion 27 m, attic 31 m, the saucer dome to 40 m (OpenStreetMap tags 50 m, taken as too high for a
low saucer dome), the portico's pediment 24 to 31 m, rear wings 22 m and 20 m, the court's skylight 13 m, the glass
pavilion stepping 4.5 / 8 / 11 m.
`along` runs with the Eastern Parkway facade, west to east (bearing 105.4); `out` runs away from the parkway, to the
south; the facade stands at out = -21.9, the portico's front at -34, the pavilion's arc reaches -56.
"""
import math


def draw(h):
    s = h.site(105.4)
    part = h.part
    box = s.box
    p = []
    # The west wing (the oldest part, 1897), only 22 m deep, with its end pavilion on the corner.
    p.append(part(box(-102, -66, -21.0, 0.5), 0, 24.0))
    p.append(part(box(-118, -102, -22.0, -0.9), 0, 26.0))
    # The central pavilion, the attic behind the pediment and the low saucer dome.
    p.append(part(box(-70, -16, -21.5, 7.0), 0, 27.0))
    p.append(part(box(-61, -25, -18.0, 4.0), 27.0, 31.0))
    p.append(part(s.circle(-43, -6, 11.5), 31.0, 33.0))
    p.append(part(s.circle(-43, -6, 10.5), 33.0, 40.0, 7.0, 'dome'))
    # The portico: six columns under a pediment whose ridge runs back from the parkway.
    p.append(part(box(-57.4, -29.7, -34.2, -12.0), 0, 31.0, 7.0, 'gabled'))
    # The east wing on the parkway, its end pavilion, and the return along Washington Avenue.
    p.append(part(box(-16, 15.8, -21.0, 2.0), 0, 24.0))
    p.append(part(box(15.8, 32.0, -21.9, -1.3), 0, 26.0))
    p.append(part(box(32.0, 48.2, -1.5, 40.0), 0, 24.0))
    # Behind the east wing: wings round the light court, its skylit roof low between them, and the south range.
    p.append(part(box(-31.8, -14, 2.0, 40.0), 0, 22.0))
    p.append(part(box(-14, 32.0, 2.0, 8.0), 0, 22.0))
    p.append(part(box(-14, 32.0, 8.0, 34.0), 0, 13.0))
    p.append(part(box(-14, 32.0, 34.0, 40.0), 0, 22.0))
    p.append(part(box(-31.7, 33.4, 39.0, 58.3), 0, 20.0))
    # The glass entrance pavilion of 2004: a half-round, stepping up towards the portico.
    ca, co = -43.0, -21.5
    for radius, top in ((35.0, 4.5), (25.0, 8.0), (14.0, 11.0)):
        pts = [(ca + radius * math.cos(math.radians(d)), co + radius * math.sin(math.radians(d)))
               for d in range(180, 361, 10)]
        p.append(part(s.ring(pts), 0, top))
    # The ground the building covers, as OpenStreetMap outlines it (along, out).
    outline = [(-118.1, -21.9), (-117.9, -6.2), (-117.2, -6.2), (-117.3, 3.5), (-88.0, 2.5), (-87.9, 1.2), (-78.7, 1.2),
               (-78.8, -0.1), (-66.6, -0.2), (-66.5, 7.2), (-31.9, 6.6), (-31.4, 32.3), (-28.7, 32.2), (-28.6, 39.0),
               (-31.8, 39.0), (-31.7, 58.5), (33.4, 58.2), (33.4, 45.5), (31.4, 45.5), (31.3, 39.8), (48.4, 40.1),
               (47.7, -1.5), (33.4, -1.3), (33.5, -6.4), (32.0, -6.5), (31.9, -21.9), (15.8, -21.8), (15.8, -21.0),
               (10.8, -20.8), (-10.1, -20.7), (-9.6, -23.6), (-11.3, -27.2), (-13.0, -31.3), (-7.9, -34.4),
               (-10.4, -38.7), (-14.2, -43.8), (-19.4, -48.4), (-24.3, -51.3), (-33.0, -54.9), (-40.9, -56.2),
               (-48.9, -56.3), (-58.0, -54.3), (-62.6, -51.9), (-67.3, -49.4), (-73.4, -44.4), (-78.5, -37.9),
               (-68.1, -31.0), (-70.1, -28.2), (-70.7, -26.3), (-65.7, -24.8), (-63.5, -21.1), (-63.5, -20.7),
               (-96.9, -20.6), (-96.9, -21.1), (-102.1, -21.0), (-102.1, -22.0)]
    o = s.ring(outline)
    # Its mark: the saucer dome over the pediment and the long colonnaded front.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Eastern Parkway: the camera looks south-southwest at the north front.
    return {'o': [o], 'p': p, 'v': 195, 'g': mark}
