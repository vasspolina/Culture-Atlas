"""78 Derngate, Northampton: an early 19th-century terraced house remodelled for W. J. Bassett-Lowke by Charles Rennie
Mackintosh in 1916-19, with a new rendered rear bay (two balconies) over the garden, one storey below the street. The
museum also occupies the next houses east: No. 80 (galleries, brick rear rebuilt by John McAslan + Partners) and No. 82
(white stucco corner house; visitor centre since 2007, glass extension by MWK Architects, 2023).

Footprint: OpenStreetMap ways 506664677 and 506664676. The first is 9 m wide and, by the photographs, holds two houses,
Nos 78 and 80, about 4.5 m each; the second is No. 82 with the narrow arched bay beside it.
Heights: the Environment Agency's 1 m LIDAR composite surface model, above the garden (68.5 m): street 1.9 m; terrace
eaves 11.1 m and ridge 13.1 m; No. 82 eaves 11.5 m and ridge 12.8 m; its garden terrace 2 m. The survey lies about 3 m
west of the OpenStreetMap outline; the outline is kept.
Photographs seen: the garden front from the south-west and the glass extension (e-architect.com, 2023); the rear before
the extension (geograph 1183641) and in 1916-17 (Twentieth Century Society); the Mackintosh bay straight on (Commons,
Rear of 78 Derngate); the street fronts of Nos 76-82 (Commons, Northampton 021, 022, 023 and geograph 4126926).
Measured in the south-west photograph against the surveyed eaves: the balcony levels of the bay (6.9, 9.3 and 9.7 m), the
glass box (8.9 m high, about 14.5 m from the street front).
Estimated: how far the garden terrace reaches (17.5 m), the bow on the garden end of No. 82 (its width, and the canopy
over its balcony), the street bay, the dormer and the chimney stacks (placed from the street photographs).

Frame: h.site(112.6) at the front west corner of No. 78 (52.235584, -0.889999): `along` runs east-south-east down the
Derngate frontage, `out` runs south-south-west from the street front towards the gardens, in metres. 0 is the garden.
"""

LAT, LON = 52.235584, -0.889999


def draw(h):
    s = h.site(112.6, LAT, LON)
    part = h.part
    no78_80 = s.ring([(0, 0), (9.0, -0.1), (9.0, 9.9), (4.4, 9.9), (4.4, 10.7), (0.9, 10.7), (0.9, 9.4), (0, 9.4)])
    no82 = s.ring([(9.0, -0.1), (22.4, 0), (22.8, 14.0), (16.0, 14.0), (16.0, 14.5), (9.0, 14.5)])
    p = [
        # Nos 78 and 80 under one slate roof, its ridge along the street
        # (deeper than it is wide, so the ridge is set across the long side)
        [[s.box(0, 9.0, 0, 9.4)], 0, 13.1, 2.0, 'gabled', None, 1],
        # No. 80: the brick rear, almost flush with the Mackintosh bay
        part(s.box(4.4, 9.0, 9.4, 9.9), 0, 11.1),
        # No. 78, rear: the bay to the sill of the bedroom balcony, the piers either side of the two balconies, the
        # floor of the upper one and its railing
        part(s.box(0.9, 4.4, 9.4, 10.7), 0, 6.9),
        part(s.box(0.9, 1.2, 9.4, 10.7), 6.9, 11.1),
        part(s.box(4.1, 4.4, 9.4, 10.7), 6.9, 11.1),
        part(s.box(1.2, 4.1, 9.4, 10.7), 9.3, 9.7),
        part(s.box(1.2, 4.1, 10.6, 10.7), 9.7, 10.8),
        # No. 78, street: the bay window and the attic dormer
        part(s.box(1.9, 4.2, -0.6, 0), 0, 5.3),
        part(s.box(2.6, 4.2, 1.2, 3.4), 11.2, 12.9),
        # No. 82: the range along the street and the deep house at the corner
        part(s.box(9.0, 19.0, 0, 6.9), 0, 12.8, 1.6, 'gabled'),
        part(s.box(16.0, 22.5, 0, 14.0), 0, 12.8, 1.3, 'hipped'),
        # the bow on its garden end, and the canopy over the balcony on top of the bow
        part(s.circle(19.8, 14.0, 1.9), 0, 8.7),
        part(s.circle(19.8, 14.0, 1.9), 10.4, 10.9),
        # the glass extension of 2023 on its terrace
        part(s.box(9.0, 16.0, 6.9, 14.5), 0, 8.9),
        part(s.box(9.0, 18.0, 14.5, 17.5), 0, 2.0),
        # ridge stacks
        part(s.box(6.6, 7.4, 4.2, 5.2), 12.4, 14.7),
        part(s.box(12.3, 13.3, 3.2, 4.2), 12.0, 14.3),
        part(s.box(18.8, 19.7, 5.0, 7.0), 12.2, 14.3),
    ]
    g = [
        "...........",
        "..#######..",
        ".#########.",
        ".#.......#.",
        ".#.##.##.#.",
        ".#########.",
        ".#.#####.#.",
        ".#.#...#.#.",
        ".#.#####.#.",
        ".#.#.#.#.#.",
        "###########",
    ]
    return {'o': [no78_80, no82], 'p': p, 'v': 22, 'g': g}
