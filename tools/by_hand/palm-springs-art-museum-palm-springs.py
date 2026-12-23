"""Palm Springs Art Museum, 101 North Museum Drive (E. Stewart Williams, 1974-76; Steve Chase wing, Williams, 1996).

From the Wiki Loves Monuments views on Wikimedia Commons ("WLM Palm Springs Art Museum front.jpg", "... Oblique
view.jpg", "... South view.jpg"), "Palm Springs Art Museum.jpg" (from the southeast), Esri satellite imagery, and
OpenStreetMap way 316849790 (named, 101 North Museum Drive), whose outline matches the imagery and is kept as it is.
The building backs onto the foot of the San Jacinto range and shows its east front to Museum Drive: two dark lava-rock
wings, each ending in a pointed, 45-degree prow, either side of a recessed middle where a broad stair rises under a
deep concrete fascia to the entrance. Behind lies a long gallery spine, pointed at both ends, and to the west, higher
up the slope, the wider block of the Annenberg Theater and the later galleries.
Published: the 75,000 sq ft original building, a third level planned but never built. Estimated from the photographs
(the lava walls stand about four people-heights above the walk): lava wings 9.5 m, fascia and spine 11.5 m, west
block 14 m, the stair terrace 2 m.
`along` runs east from the pin, `out` runs south; the drawing uses (east, north) metres from the pin, the frame of
the OSM outline below.
"""

# OpenStreetMap way 316849790, in metres (east, north) of the pin.
OUTLINE = [(19.3, -46.0), (28.5, -36.7), (31.7, -36.7), (31.7, -33.7), (41.5, -24.3), (32.2, -14.6), (32.2, -7.5),
           (32.0, 7.5), (31.9, 15.1), (41.1, 25.0), (31.9, 33.5), (31.9, 36.9), (29.0, 36.9), (19.5, 46.2),
           (10.8, 37.4), (6.9, 37.4), (6.9, 34.0), (1.2, 28.0), (-20.9, 28.0), (-20.8, 19.7), (-29.7, 19.5),
           (-31.6, 17.4), (-29.4, 15.1), (-29.2, 9.4), (-32.1, 9.2), (-32.3, -9.0), (-29.3, -8.8), (-29.3, -15.0),
           (-31.2, -16.7), (-29.2, -18.7), (-22.5, -19.4), (-22.4, -27.7), (1.2, -28.0), (6.6, -33.5), (6.6, -37.5),
           (10.6, -37.5)]


def draw(h):
    s = h.site(90)
    part = h.part

    def ring(pts):
        return s.ring([(e, -n) for e, n in pts])

    p = []
    # West block (theatre and later galleries), up the slope, with the notched corners the outline shows.
    west = [(1.2, -28.0), (1.2, 28.0), (-20.9, 28.0), (-20.8, 19.7), (-29.7, 19.5), (-31.6, 17.4), (-29.4, 15.1),
            (-29.2, 9.4), (-32.1, 9.2), (-32.3, -9.0), (-29.3, -8.8), (-29.3, -15.0), (-31.2, -16.7), (-29.2, -18.7),
            (-22.5, -19.4), (-22.4, -27.7)]
    p.append(part(ring(west), 0, 14.0))
    # Its two raised roof strips either side of the light middle strip seen from above.
    p.append(part(ring([(-29, -26), (-8, -26), (-8, -2), (-29, -2)]), 14.0, 15.0))
    p.append(part(ring([(-29, 2), (-8, 2), (-8, 26), (-29, 26)]), 14.0, 15.0))
    # Gallery spine, pointed at both ends.
    p.append(part(ring([(1.2, -28.0), (6.6, -33.5), (6.6, -37.5), (10.6, -37.5), (19.3, -46.0), (27.0, -38.2),
                        (27.0, 38.4), (19.5, 46.2), (10.8, 37.4), (6.9, 37.4), (6.9, 34.0), (1.2, 28.0)]), 0, 11.5))
    # Lava-rock wings with their prows to the street.
    p.append(part(ring([(27.0, -38.2), (28.5, -36.7), (31.7, -36.7), (31.7, -33.7), (41.5, -24.3), (32.2, -14.6),
                        (27.0, -14.6)]), 0, 9.5))
    p.append(part(ring([(27.0, 15.1), (31.9, 15.1), (41.1, 25.0), (31.9, 33.5), (31.9, 36.9), (29.0, 36.9),
                        (27.0, 38.4)]), 0, 9.5))
    # The concrete fascia that caps the wings and runs over the recessed middle.
    p.append(part(ring([(27.0, -36.0), (31.0, -32.0), (31.0, 32.0), (27.0, 36.0)]), 9.5, 11.5))
    p.append(part(ring([(27.0, -14.6), (32.2, -14.6), (32.2, 15.1), (27.0, 15.1)]), 8.5, 11.5))
    # The stair terrace in the recess, with the entrance set back behind it.
    p.append(part(ring([(27.0, -14.6), (32.2, -14.6), (32.2, 15.1), (27.0, 15.1)]), 0, 2.0))
    p.append(part(ring([(29.5, -4.0), (32.2, -4.0), (32.2, 4.0), (29.5, 4.0)]), 0, 3.2))

    return {
        'o': [ring(OUTLINE)],
        'p': p,
        'v': 270,
        'g': ['...#####...',
              '###########',
              '###########',
              '###.....###',
              '###..#..###',
              '###.###.###',
              '##.#####.##'],
    }
