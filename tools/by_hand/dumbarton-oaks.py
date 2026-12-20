"""Dumbarton Oaks, 1703 32nd Street NW, Georgetown (house c. 1801 for William Hammond Dorsey, enlarged by Edward
Linthicum and remodelled 1921-23 by Frederick H. Brooke; Music Room 1928-29, Lawrence Grant White of McKim, Mead and
White; Byzantine galleries 1938-40, Thomas T. Waterman; Pre-Columbian pavilion 1963, Philip Johnson).

Sources: the HABS survey DC-825 (1999): its south elevation (sheet 3) with scale bar and the published height 43'-4"
to the top of the roof, and its site plan (sheet 1); Wikimedia Commons photographs of the south front ("Dumbarton Oaks
facade.jpg"), the north front from the terraces ("Dumbarton Oaks north face.jpg"), the house and the low west wing
from the South Lawn, and the HABS photograph of the Johnson pavilion; Wikipedia (eight domed galleries, each about
25 ft across, round an open fountain). The footprint is OpenStreetMap's (DC GIS, way 66691700 named Dumbarton Oaks, and
way 66693138, the pavilion), which agrees with the elevation: the house front measures 41.6 m on the drawing and 41 m
on the map, with the 17 m middle block standing 1.5 m forward of the end pavilions and a bow on the north front.

Measured from the HABS elevation: front 41.6 m, cornice about 10.2 m, the middle block's mansard to 13.2 m, the end
pavilions under pediments, chimneys to about 14.7 m. Estimated: the end pavilions' ridges (12.6 m), the Orangery
(eaves 6.5 m), the Music Room (eaves 9 m, hipped roof), the museum wing on 32nd Street (8 m), the Garden Library
(5.5 m eaves), the pavilion (walls 4.3 m, shallow domes to 5.6 m). The insides of the west wing are not seen in any
photograph I had; it is drawn as the plan's blocks at estimated heights.

`along` runs east along the house front (bearing 92.2, square to the south front), from the house's middle; `out`
runs south toward R Street. The south front stands at out = 4 (middle block 6.3); the north wings reach out = -17.
"""


def draw(h):
    s = h.site(92.2, 38.914056, -77.063487)
    part = h.part
    p = []
    # The house: the middle block under its mansard, with the bow on the north front.
    p.append(part(s.box(-8.3, 9.7, -7.2, 6.3), 0, 13.2, 3.0, 'mansard'))
    p.append(part(s.circle(0.7, -7.2, 2.6, 24), 0, 10.2))
    p.append(part(s.circle(0.7, -7.2, 2.4, 24), 10.2, 11.0))
    # The two links between the middle block and the pavilions, under the lower hipped roofs.
    p.append(part(s.box(-13.3, -8.3, -7.0, 4.0), 0, 12.4, 2.2, 'hipped'))
    p.append(part(s.box(9.7, 12.3, -7.5, 4.0), 0, 12.4, 2.2, 'hipped'))
    # The end pavilions: pediments to the south and north, running back into the north wings.
    p.append(part(s.box(-21.5, -13.3, -15.5, 4.0), 0, 12.6, 2.4, 'gabled'))
    p.append(part(s.box(12.3, 20.5, -17.3, 4.0), 0, 12.6, 2.4, 'gabled'))
    # Chimneys, placed from the elevation.
    for a in (-13.6, -9.7, 7.4, 16.2):
        p.append(part(s.box(a - 0.7, a + 0.7, -1.5, 0.5), 10.2, 14.7))
    # East: a short link and the Orangery.
    p.append(part(s.box(20.5, 23.3, -3.0, 2.0), 0, 4.5))
    p.append(part(s.box(23.3, 44.8, -9.2, -1.5), 0, 8.0, 1.5, 'hipped'))
    # West: the passage to the Music Room, the Music Room, the museum wing on 32nd Street, the Garden Library.
    p.append(part(s.box(-27.5, -20.4, -2.0, 5.0), 0, 6.0))
    p.append(part(s.box(-49.5, -27.5, -2.8, 5.0), 0, 11.5, 2.5, 'hipped'))
    p.append(part(s.box(-60.0, -37.5, -25.5, -2.8), 0, 8.0))
    p.append(part(s.box(-60.0, -49.5, -2.8, 5.0), 0, 8.0))
    p.append(part(s.box(-60.0, -48.5, 5.0, 18.0), 0, 6.5))
    p.append(part(s.box(-59.5, -42.5, 18.0, 27.5), 0, 7.8, 2.3, 'hipped'))
    # The Pre-Columbian pavilion in the Copse: eight round glass galleries under shallow domes round an open court,
    # reached by a short passage from the museum wing.
    p.append(part(s.box(-40.7, -38.0, -32.0, -25.5), 0, 3.5))
    ca, co, step = -40.8, -42.0, 6.5
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            if i == 0 and j == 0:
                continue
            p.append(part(s.circle(ca + i * step, co + j * step, 3.6, 24), 0, 4.3))
            p.append(part(s.circle(ca + i * step, co + j * step, 3.2, 24), 4.3, 5.6, 1.3, 'dome'))
    o = [[s.at(a, b) for a, b in ring] for ring in OUTLINES]
    o = [r + [r[0]] for r in o]
    mark = ['..#..#..#..',
            '.###.#.###.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # The south front, across the South Lawn: the camera looks north.
    return {'o': o, 'p': p, 'v': 2, 'g': mark}


# OpenStreetMap's two outlines (ways 66691700 and 66693138), as (along, out) in the frame above.
OUTLINES = [
    [(-37.5, -25.8), (-37.1, -17.0), (-22.2, -18.3), (-22.0, -14.8), (-13.7, -15.5), (-13.0, -5.8), (-3.2, -6.5),
     (-2.5, -8.8), (-0.3, -9.7), (1.8, -8.8), (2.6, -6.9), (12.7, -7.7), (11.9, -17.3), (20.4, -18.0), (20.5, -16.9),
     (22.7, -17.1), (23.4, -8.3), (44.2, -9.5), (44.8, -1.8), (29.0, -1.0), (28.9, -3.2), (23.2, -2.8), (23.3, -2.1),
     (20.3, -1.9), (20.6, 2.1), (9.5, 3.0), (9.7, 5.6), (-8.2, 7.0), (-8.4, 4.5), (-20.4, 5.4), (-20.5, 4.5),
     (-26.9, 5.0), (-27.5, -2.3), (-38.2, -1.5), (-37.8, 4.0), (-49.4, 5.3), (-48.5, 18.0), (-43.0, 17.6),
     (-42.9, 18.3), (-40.8, 19.9), (-40.5, 23.4), (-42.6, 25.1), (-42.5, 26.4), (-59.4, 27.9), (-60.4, -2.9),
     (-59.7, -3.1), (-59.5, -24.3), (-40.7, -25.6), (-38.0, -25.7)],
    [(-32.5, -51.6), (-31.5, -49.2), (-32.6, -46.6), (-32.4, -44.7), (-31.4, -42.2), (-32.5, -39.6), (-32.4, -37.8),
     (-30.9, -35.1), (-31.7, -32.8), (-34.0, -31.8), (-36.9, -33.2), (-38.6, -33.4), (-38.0, -25.7), (-40.7, -25.6),
     (-41.3, -33.2), (-43.5, -33.3), (-46.3, -32.3), (-48.3, -31.6), (-49.9, -32.2), (-50.6, -33.8), (-49.8, -36.4),
     (-49.8, -38.6), (-50.6, -40.7), (-50.1, -43.8), (-51.0, -47.6), (-50.0, -50.2), (-47.9, -51.4), (-45.3, -51.2),
     (-41.5, -52.0), (-39.0, -51.4), (-37.1, -51.6), (-34.5, -52.4)],
]
