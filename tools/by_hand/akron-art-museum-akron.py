"""Akron Art Museum, One South High Street, Akron, Ohio: the 1899 post office (Italian Renaissance Revival, red brick,
hipped red roof; later the Akron Public Library, the museum's home since 1981) and Coop Himmelb(l)au's John S. and
James L. Knight Building (groundbreaking 2004, opened 17 July 2007), which joins it with three parts. The Crystal is the
glass lobby. The Gallery Box is a long aluminium-clad box over a glazed ground floor. The Roof Cloud is a thin steel
plate that floats over both and cantilevers out at both ends.

The museum fills the block's north-west half between South High Street (west), East Market Street (north) and Broadway
(east). The old building stands at the Market and High corner. The Crystal lies south of it, facing High Street. The
Gallery Box runs east from there along the block's south side, with the sloped triangular gallery north of it on
Market Street.

Sources: OpenStreetMap way 305101135 "Akron Art Museum" (one outline, no heights). It matches the Esri World Imagery
aerial to about 1 m and is used as `o`. The aerial gives the parts' plan: the red hipped roof, the Crystal's glass,
the Gallery Box's dark roof, the light sloping triangle and the Roof Cloud's long north-south plate, with glass
panels at its south tip over the garden. Coop Himmelb(l)au's Section C-C, with its 100 ft scale bar and key plan, runs
north-south through the old building, the Crystal and the Gallery Box's west end. Photographs seen: Mary Ann
Sullivan's Bluffton University set (September 2009): the High Street entrance, the south side, the north side and the
back, at large size 3902 (from Market Street), 3907, 3910 (from High Street) and 3921 (from the south-west). Also
Coop Himmelb(l)au's model photographs.
Published: the Roof Cloud is 327 ft (100 m) long (museum, Wikipedia). The Crystal is 57 ft (17.4 m) high and the
building 17.5 m high, 76 m long and 61 m wide (Coop Himmelb(l)au, Architectural Record). The Gallery Box is 250 x
125 ft at most and 37 ft high, with a 52 ft cantilever (museum). Taken from the section, about +-1 m: the Roof
Cloud's top at about 19.5 m, with the north tip 8 m beyond the old building. The old building's eaves at about 12 m
and its ridge at about 17 m. The Gallery Box's top at about 14 m over a 4.5 m glazed ground floor.
Estimated: the Roof Cloud's outline (from the aerial; its tips lean in the photographs), its 2.5 m depth, and the
lift of the south tip and the low west tip over the entrance. Also the steps of the sloped triangle, which falls
toward Market Street (3902), and the length of the open east cantilever.

Frame: h.site(288) at the outline's south-east corner (OpenStreetMap node at 41.0838338, -81.5148882): `along` runs
west-north-west along the block's south side, toward High Street. `out` runs north-north-east toward Market Street,
in metres.
"""

LAT, LON = 41.0838338, -81.5148882

# OpenStreetMap way 305101135 in the frame (along, out), checked against the aerial.
OUTLINE = [(82.8, 71.8), (49.3, 71.8), (49.2, 49.1), (49.1, 38.1), (37.2, 38.5), (37.2, 58.8), (0.0, 37.9),
           (0.0, 0.0), (76.0, 0.0), (75.8, 17.0), (74.1, 17.0), (75.8, 31.7), (81.9, 31.7), (81.8, 38.4),
           (78.5, 39.1), (77.1, 45.4), (67.4, 44.9), (68.9, 49.1), (82.7, 49.1)]


def draw(h):
    s = h.site(288, LAT, LON)
    P = h.part
    p = []

    # The 1899 post office: two tall storeys on a raised base, hipped red roof.
    p.append(P(s.box(49.3, 82.8, 49.1, 71.8), 0, 17, 5, 'hipped'))

    # The Crystal: the glass lobby between the old building and the Gallery Box, slanting up to 17.4 m.
    crystal = s.ring([(37.2, 38.5), (49.1, 38.1), (49.2, 49.1), (68.9, 49.1), (67.4, 44.9), (77.1, 45.4),
                      (78.5, 39.1), (81.8, 38.4), (81.9, 31.7), (75.8, 31.7), (74.1, 17.0), (64, 17.0), (64, 38.0)])
    p.append(P(crystal, 0, 11))
    p.append(P(s.ring([(44, 40), (66, 40), (72, 34), (70, 22), (64, 22), (64, 38), (44, 38)]), 11, 14.5))
    p.append(P(s.box(50, 66, 28, 46), 14.5, 17.4))

    # The Gallery Box: glazed ground floor, aluminium box above; the east end cantilevers over open ground.
    p.append(P(s.box(16, 64, 0, 38), 0, 4.5))
    p.append(P(s.box(64, 76, 0, 17), 0, 4.5))
    p.append(P(s.box(0, 76, 0, 38), 4.5, 14))
    p.append(P(s.box(0, 16, 6, 30), 0, 1.5))       # the plinth under the cantilever, set back
    # The wedge that juts from the south face.
    p.append(P(s.ring([(44, 0), (52, 0), (49, -4)]), 2, 9))

    # The sloped triangular gallery north of the box, falling toward Market Street.
    def left(o):    # the triangle's long side, from (0, 37.9) to (37.2, 58.8)
        return 37.2 * (o - 37.9) / (58.8 - 37.9)
    steps = [(37.9, 43, 13), (43, 48, 11.5), (48, 53, 10), (53, 58.8, 8.5)]
    for o0, o1, top in steps:
        p.append(P(s.ring([(left(o0), o0), (37.2, o0), (37.2, o1), (left(o1), o1)]), 0, top))

    # The Roof Cloud: a 2.5 m plate about 115 m long, north tip over the Market Street sidewalk, south tip over the
    # garden, carried on the Crystal and a cone of the Gallery Box.
    p.append(P(s.ring([(40, -6), (68, -6), (68, 50), (62, 80), (54, 84), (46, 72), (40, 50)]), 17, 19.5))
    p.append(P(s.ring([(42, -34), (64, -34), (68, -6), (40, -6)]), 18.5, 21))     # the lifted south tip
    p.append(P(s.ring([(60, 2), (79, 4), (79, 16), (60, 18)]), 15.5, 17.5))      # low west tip over the entrance
    p.append(P(s.box(20, 40, 8, 32), 15.5, 17.5))                                # its tail over the Gallery Box
    p.append(P(s.ring([(48, 12), (58, 12), (56, 20), (50, 20)]), 14, 17))         # the cone under the plate

    return {
        'o': [s.ring(OUTLINE)],
        'p': p,
        'v': 70,
        'g': [
            '...........',
            '.##########',
            '##########.',
            '...#.......',
            '###########',
            '#.#.#######',
            '#.#.#######',
            '###.#######',
            '###.#######',
            '###.#.....#',
            '###########',
        ],
    }
