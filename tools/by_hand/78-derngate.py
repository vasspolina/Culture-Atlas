"""78 Derngate, Northampton: an early 19th-century terraced house remodelled for W. J. Bassett-Lowke by Charles Rennie
Mackintosh in 1916-19, with a new rear elevation and extension (cement render, two balconies) over the slope down to
the river meadows. The museum also occupies the next houses east: No. 80 (galleries) and No. 82 (visitor centre,
opened 2007, with the restaurant). The three are drawn together as one terrace block.

Sources: OpenStreetMap ways 506664677 (No. 78, Grade II*) and 506664676 (the next building east, Grade II, which holds
the "78 Derngate / The Dining Room" cafe node, so Nos 80-82); the outlines are taken from them. House numbers rise
eastward along the street (No. 44 lies about 110 m west). Historic England / British Listed Buildings entries:
No. 78 three storeys and attic with a basement at the rear, one window range, Welsh slate roof, brick ridge stack,
flat-roofed two-light dormer, rear extension across most of the width with a glazed verandah over it and a second-floor
balcony; No. 80 three storeys and attic, slate roof, ridge stack; No. 82 three storeys, stucco front, three windows.
No photographs could be fetched (Wikimedia Commons refused the requests), so no view was seen.
Estimated: every height. Rear ground is taken as 0, one storey below the street: eaves 11.5 m, ridge 15 m (a storey
of about 3 m plus the basement), the Mackintosh rear extension 8.4 m with a flat roof (basement, dining room and the
verandah over it), the rear wing of No. 82 (OSM's deep projection, visitor centre) 6.5 m. OSM gives No. 78 a frontage
of 9 m although the listing reads like a single narrow bay; the mapped split is kept.

Frame: h.site(112.6) at the front west corner of No. 78 (52.235584, -0.889999): `along` runs east-south-east down the
Derngate frontage, `out` runs south-south-west from the street front towards the gardens, in metres.
"""

LAT, LON = 52.235584, -0.889999


def draw(h):
    s = h.site(112.6, LAT, LON)
    part = h.part
    no78 = s.ring([(0, 0), (9.0, -0.1), (9.0, 8.8), (5.2, 8.9), (5.3, 9.8), (4.3, 9.9), (4.3, 10.7),
                   (0.9, 10.7), (0.9, 9.7), (0, 9.6)])
    no80_82 = s.ring([(9.0, -0.1), (22.4, 0), (22.8, 14.0), (15.9, 14.0), (15.9, 9.0), (9.0, 8.8)])
    p = [
        # the terrace range of Nos 78-82, one slate roof with its ridge along the street
        part(s.box(0, 22.4, 0, 8.8), 0, 15.0, 3.5, 'gabled'),
        # ridge stacks on the party walls
        part(s.box(-0.4, 0.4, 3.9, 4.9), 14.0, 16.4),
        part(s.box(8.6, 9.4, 3.9, 4.9), 14.0, 16.4),
        part(s.box(15.5, 16.3, 3.9, 4.9), 14.0, 16.4),
        # No. 78: flat-roofed attic dormer on the front slope
        part(s.box(3.2, 5.6, 0.6, 2.4), 11.5, 13.9),
        # No. 78: Mackintosh's rear extension, rendered, verandah on top (now glazed)
        part(s.box(0.9, 5.3, 8.8, 10.7), 0, 8.4),
        # its second-floor balcony on the rear wall above
        part(s.box(1.4, 4.8, 8.8, 9.6), 10.6, 10.9),
        # No. 82: the deep rear wing (visitor centre)
        part(s.box(15.9, 22.7, 8.8, 14.0), 0, 6.5),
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
    return {'o': [no78, no80_82], 'p': p, 'v': 22, 'g': g}
