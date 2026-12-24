"""Perm State Art Gallery, new building at the Zavod Shpagina cultural cluster, Sovetskaya ulitsa 1 korpus 5, Perm
(SPEECH, Sergei Tchoban and Sergei Kuznetsov; opened 31 March 2026).

Which building: the record's pin stands on the Transfiguration (Spaso-Preobrazhensky) Cathedral, Komsomolsky
prospekt 4, the gallery's home for nearly a century. The cathedral went back to the Orthodox Church in 2023 and the
gallery's exhibitions there closed on 3 October 2023; the record itself gives the new address (Sovetskaya 1 k5) and
says the gallery now works in the new building. By the organisation rule the drawing is of the building the gallery
occupies now: the SPEECH building on the Kama embankment at the former Shpagin locomotive works, about 1.5 km
east-north-east of the pin. OpenStreetMap maps it as way 1101914370, "Zdanie novoi permskoi galerei".

What it is: a five-storey block clad in patinated copper, its roofline a row of gables of two sizes, which threads
between three restored brick buildings of the old works, all used by the gallery: the depot on the river side
(education centre), the warehouse with dormers at the west end (cafe) and the long shop on the street side, set
askew (offices).

Sources: SPEECH's drawings as published by archi.ru ("Win-win", 2026): the ground-floor plan with its grid (axes 1 to
11, 154.85 m; rows A to E, 37.85 m) and the four elevations with levels; archi.ru's photographs from the west and
south-west; Esri World Imagery of the finished roofs; OpenStreetMap's outline, which agrees with the plan to about
3 m. Published (from the drawings): the grid; floor levels +5.90, +11.41, +16.92, eaves +22.82; ridges +28.84 for the
large gables and +27.08 to +27.13 for the small ones; the ground floor set in 5.5 m at both ends under the upper
floors; the bays of the gables (24 m, 12 m). Read off the plan: the old buildings' outlines (cafe 34.1 by 13.9 m,
offices 62.7 by 15.1 m, depot 39.5 by 13.7 m). Estimated from the elevations: the old buildings' heights (cafe walls
5.7 m under a mansard to 11.4 m; offices walls 5.5 m, ridge 7.8 m; depot walls 6.7 m, ridge 9.0 m) and the loading
canopy.

`along` runs east-north-east along axis 1 to 11 from the north-west corner of the upper floors (axis 1, row D);
`out` runs south-south-east from row D (the river side) towards row A and the street. Row E is out -3, row B 22.85,
row A 34.85.
"""

E, D, B, A = -3.0, 0.0, 22.85, 34.85
EAVE = 22.82


def draw(h):
    s = h.site(65.6, 58.0211144, 56.256869)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', ridge_out=None):
        across = 0
        if ridge_out is not None:
            long_out = (o1 - o0) >= (a1 - a0)
            across = 0 if ridge_out == long_out else 1
        p.append([[s.box(a0, a1, o0, o1)], base, top, roof, shape, None, across])

    # Ground floor (0 to 5.9), set in under the upper floors.
    box(5.5, 71.0, D, B, 0, 5.9)               # west foyer hall
    box(47.6, 118.8, 14.0, A, 0, 5.9)          # south wing: shop, archive, reading room, lecture hall
    box(71.0, 120.0, 4.5, 14.0, 0, 5.9)        # foyer behind the depot
    box(120.0, 149.5, D, B, 0, 5.9)            # temporary exhibition hall
    box(119.0, 140.5, 23.3, A, 4.6, 5.4)       # loading canopy
    # Upper floors (5.9 up), one part per roof bay, west to east. The end bays have their ridges along the
    # building (gable ends to west and east); the bays between have their ridges across it.
    box(0, 23.6, D, B, 5.9, 28.84, 6.02, 'gabled', ridge_out=False)
    box(23.6, 47.5, E, B, 5.9, 28.84, 6.02, 'gabled', ridge_out=True)
    box(47.5, 71.4, D, A, 5.9, 28.84, 6.02, 'gabled', ridge_out=True)
    for a0 in (71.4, 83.4, 95.4, 107.4):
        box(a0, a0 + 11.95, D, A, 5.9, 27.1, 4.28, 'gabled', ridge_out=True)
    box(119.3, 131.3, E, B, 5.9, 28.84, 6.02, 'gabled', ridge_out=True)
    box(131.3, 143.3, E, B, 5.9, 28.84, 6.02, 'gabled', ridge_out=True)
    box(143.3, 154.85, D, B, 5.9, 28.84, 6.02, 'gabled', ridge_out=False)
    box(143.3, 147.5, E, D, 5.9, EAVE)

    # The three old buildings of the works.
    cafe = s.box(-12.9, 21.2, 28.9, 42.8)
    p.append([[cafe], 0, 11.4, 5.7, 'mansard', None, 0])
    offices = s.ring([(41.7, 46.4), (104.3, 40.2), (105.1, 55.3), (42.5, 61.5)])
    p.append([[offices], 0, 7.8, 2.3, 'gabled', None, 0])
    depot = s.box(76.2, 115.7, -9.0, 4.7)
    p.append([[depot], 0, 9.0, 2.3, 'gabled', None, 0])

    o = [s.ring([(0, D), (23.9, D), (23.9, E), (47.2, E), (47.2, D), (76.2, D), (76.2, -9.0), (115.7, -9.0),
                 (115.7, D), (119.6, D), (119.6, E), (147.5, E), (147.5, D), (154.85, D), (154.85, B),
                 (140.5, B), (140.5, A), (47.6, A), (47.6, B), (0, B)]),
         cafe, offices]
    g = ["...........",
         ".#.......#.",
         "###.#.#.###",
         "###########",
         "###########",
         "###########",
         "###########",
         "#.#.#.#.#.#",
         "#.#.#.#.#.#"]
    return {'o': o, 'p': p, 'v': 25, 'g': g}
