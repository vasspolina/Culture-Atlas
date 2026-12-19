"""Das Rote Wien im Waschsalon: the former Laundry No. 2 (Waschsalon Nr. 2) of the Karl-Marx-Hof, Halteraugasse 7, Vienna.

Karl Ehn, 1927-1930, part of the Karl-Marx-Hof; one of the estate's two central laundries, with tub and shower baths
inside. The museum of Red Vienna (first floor and attic) opened in it on 1 May 2010. Only this
free-standing laundry block is drawn, not the kilometre-long Hof around it.

Sources: the City of Vienna's building-volume model (Flächen-Mehrzweckkarte Baukörpermodell, open data WFS layer
FMZKBKMOGD, building BW_GEB_ID 5494504), which gives each volume's outline and its wall height (O_KOTE less the
ground, HOEHE_DGM); the OpenStreetMap outline (way 129259336, "Waschsalon Nr. 2"), which agrees with it to about
0.1 m; the city's 30 cm orthophoto (basemap.at) for the roofs; Wikimedia Commons photographs of the entrance on
Halteraugasse (category "Karl-Marx-Hof - Waschsalon Nr. 2") and of the east side, which shows the steps: a one-storey
wing, the 10 m hall block and the 13 m drying block with its round windows.

Published (the city's model, to 0.1 m): the outlines and the wall heights: north wing 3.1 m, the two side wings 6.0 and
6.1 m, the skylit hall 9.7 m, its east flank 9.8 m, the central spine 11.3 m and its raised north half 13.1 m, the
entrance block on the street 11.6 m, the low street wings 3.7 m, small stair and light-well volumes 7.4 and 7.9 m.
Estimated: the low tiled hipped roofs (1.0-2.0 m) seen on the orthophoto. Left out: a 1 m ramp wall on the east side,
the canopy at the north door, the open iron spiral stair on the east side.

Frame: `along` runs west to east with the street front on Halteraugasse (bearing 104.7), `out` runs from the back
(north, negative) to the street (south, positive); origin near the middle of the block. The camera looks north-north-
east at the entrance front and the stepped spine behind it.
"""

BEARING = 104.7
ORIGIN = (48.25217, 16.36489)

# Volumes of the city's model, as (wall height m, outline in along/out metres).
WALLS = [
    (3.1, [(-13.2, -23.0), (17.1, -23.0), (17.1, -11.8), (-13.2, -11.8)]),                        # north wing
    (6.0, [(-15.6, -11.8), (-6.4, -11.8), (-6.4, -3.7), (-7.2, -3.6), (-7.2, -2.8), (-6.4, -2.8),
           (-6.3, 21.0), (-13.4, 21.0), (-13.5, -2.8), (-15.6, -2.8)]),                           # west wing
    (7.4, [(-6.4, -11.8), (-3.5, -11.8), (-3.5, -3.7), (-6.4, -3.7)]),
    (7.9, [(-6.4, -3.7), (-3.5, -3.7), (-3.5, -0.6), (-6.4, -0.6), (-6.4, -2.8), (-7.2, -2.8), (-7.2, -3.6)]),
    (7.4, [(-6.4, -0.6), (-3.5, -0.6), (-3.4, 21.0), (-6.3, 21.0)]),
    (9.7, [(-3.5, -11.8), (-0.4, -11.8), (-0.3, 25.0), (-3.4, 25.0)]),                             # skylit hall
    (13.1, [(-0.4, -11.8), (3.9, -11.8), (3.9, 5.9), (-0.3, 5.9)]),                                # drying block
    (11.3, [(-0.3, 5.9), (3.9, 5.9), (4.0, 25.1), (-0.3, 24.9)]),                                  # spine, south half
    (11.6, [(-0.3, 24.9), (4.0, 25.1), (4.0, 31.0), (-0.2, 30.9)]),                                # entrance block
    (9.8, [(3.9, -11.8), (7.0, -11.8), (7.1, 25.0), (4.0, 25.1)]),
    (7.4, [(7.0, -11.8), (9.8, -11.8), (9.8, -9.0), (7.0, -9.0)]),
    (7.4, [(7.0, -7.3), (9.8, -7.3), (9.9, -3.6), (7.0, -3.6)]),
    (7.9, [(7.0, -3.6), (10.8, -3.6), (10.8, -2.9), (9.8, -2.9), (9.9, -0.6), (7.0, -0.6)]),
    (7.4, [(7.0, -0.6), (9.9, -0.6), (9.9, 21.0), (7.1, 21.0)]),
    (6.1, [(9.8, -11.8), (19.2, -11.8), (19.2, -2.8), (17.1, -2.8), (17.1, 20.9), (9.9, 21.0), (9.9, -0.6),
           (9.8, -2.9), (10.8, -2.9), (10.8, -3.6), (9.9, -3.6), (9.8, -7.3), (7.0, -7.3), (7.0, -9.0),
           (9.8, -9.0)]),                                                                         # east wing
    (3.7, [(-13.4, 21.0), (-3.4, 21.0), (-3.4, 25.0), (-13.4, 25.0)]),                             # street wings
    (3.7, [(7.1, 21.0), (17.1, 20.9), (17.2, 24.9), (7.1, 25.0)]),
]

# Hipped tiled roofs over the main volumes: (along from, to, out from, to, eaves m, roof m), heights of the roofs estimated.
ROOFS = [
    (-13.2, 17.1, -23.0, -11.8, 3.1, 2.0),
    (-13.4, -6.4, -11.8, 21.0, 6.0, 1.8),
    (-0.4, 3.9, -11.8, 5.9, 13.1, 1.5),
    (-0.3, 3.9, 5.9, 24.9, 11.3, 1.3),
    (9.9, 17.1, -11.8, 21.0, 6.1, 2.0),
    (-13.4, -3.4, 21.0, 25.0, 3.7, 1.0),
    (7.1, 17.1, 21.0, 25.0, 3.7, 1.0),
]

OUTLINE = [(-13.2, 25.0), (-0.3, 25.0), (-0.3, 31.1), (4.0, 31.1), (4.0, 25.1), (17.1, 25.1), (17.1, -2.9),
           (19.2, -2.9), (19.2, -11.7), (17.1, -11.7), (17.1, -23.0), (-13.7, -23.0), (-13.7, -11.6),
           (-15.6, -11.6), (-15.6, -2.6), (-13.2, -2.6)]


def draw(h):
    s = h.site(BEARING, *ORIGIN)
    parts = [h.part(s.ring(pts), 0, top) for top, pts in WALLS]
    for a0, a1, o0, o1, eave, roof in ROOFS:
        parts.append(h.part(s.box(a0, a1, o0, o1), eave, round(eave + roof, 1), roof, 'hipped'))
    return {
        'o': [s.ring(OUTLINE)],
        'p': parts,
        'v': 15,
        'g': [
            '....###....',
            '....#.#....',
            '...#####...',
            '.#########.',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
