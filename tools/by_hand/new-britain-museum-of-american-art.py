"""New Britain Museum of American Art, 56 Lexington Street, New Britain, Connecticut: one complex of three ages.

The Landers House (built about 1910 for William H. Hart of Stanley Works; given by Grace Judd Landers and opened as the
museum on 1 July 1937, remodelled by William F. Brooks of Davis & Brooks; restored 2021) stands at the south-west
corner. The Chase Family Building (Ann Beha Architects, 43,000 sq ft, opened April 2006) joins it on the north: two
tall limestone gallery boxes, each with a glass clerestory band under a thin overhanging copper roof, and lower wings
between them, with the glass lobby under a long sloping canopy facing Walnut Hill Park to the south. A third tall
pavilion, the later addition (Ann Beha Architects, 17,346 sq ft, seven galleries, opened 17 October 2015), stands at
the east end with large glass towards the park. South of the west box a flat tan-coloured roof carries the terrace
whose limestone parapet looks over the park (drawn as a low plinth).

Sources: OpenStreetMap way 448995866 (the museum, one flat outline, no heights), which matches the Esri World Imagery
aerial (zoom 19 summer and zoom 20 spring captures) to about 1 m and is kept as the outline. The roofs of each part
were traced from the zoom 20 aerial. Photographs seen: Wikimedia Commons "New-britain-museum-of-american-art.jpg"
(lobby, canopy and park stairs with a tall box behind), "Chase Family Building - ... DSC08970", "DSC09726",
"DSC09727" (the boxes and the lobby from the park side), "Landers House - ... DSC09780" (stucco and stone house, red
tiled hipped roof with two front gables) and "Patio - ... DSC09729". Published: the floor areas and dates above
(nbmaa.org, ArtDaily, Annum Architects). Estimated: every height. The tall boxes are read at about 12.5 m from people
beside them in DSC08970 (ground-floor glass and canopy about 4.5 m, two gallery floors and the clerestory above); the
lower wings 8 to 9 m, the lobby 6 m, the terrace plinth 3.5 m (the ground falls towards the park), the house 7.5 m to
the eaves and 13.5 m to the ridge (two storeys and an attic). The caller named the east pavilion the 2019 Bachmann
wing; no source seen gives that name or date, the sources give 2015.

Frame: h.site(0) at the pin: `along` runs north, `out` runs east, in metres. Points below are written (east, north).
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def R(pts):
        return s.ring([(n, e) for e, n in pts])

    p = []
    # The terrace plinth south of the west box, its roof the patio.
    p.append(part(R([(-23.9, 3.5), (-26.7, -9.3), (16.0, -12.9), (18.7, -2.8), (-7.9, -1.7)]), 0, 3.5))
    # Chase Family Building, 2006.
    p.append(part(R([(-18.4, 18.6), (-4.5, 15.4), (-7.9, -1.7), (-23.0, 2.8)]), 0, 12.5))       # west box
    p.append(part(R([(-13.9, 25.7), (4.5, 21.7), (3.5, 16.5), (-15.0, 20.0)]), 0, 9))            # north wing
    p.append(part(R([(-4.8, 16.5), (5.0, 19.0), (2.3, 8.9), (-5.5, 5.0)]), 0, 8))                # middle, light well
    p.append(part(R([(-7.9, -1.7), (20.9, -2.9), (24.6, 3.4), (28.0, 6.3), (2.3, 8.9), (-5.1, 5.6)]), 0, 6))  # lobby
    p.append(part(R([(6.4, 25.8), (30.6, 20.1), (28.0, 6.3), (2.3, 8.9)]), 0, 12.5))             # middle box
    # The 2015 pavilion at the east end, its link and its south porch.
    p.append(part(R([(30.2, 33.1), (37.0, 33.5), (35.5, 6.3), (28.5, 6.3)]), 0, 10))
    p.append(part(R([(40.5, 37.9), (58.8, 33.8), (54.4, 9.3), (36.5, 10.8)]), 0, 12.5))
    p.append(part(R([(31.2, 6.4), (44.5, 5.2), (45.7, 11.2), (34.5, 11.0)]), 0, 5))
    # Landers House: the link, the main block under its hipped roof, the low south rooms.
    p.append(part(R([(-15.6, -18.6), (-13.5, -10.5), (-9.8, -10.8), (-11.9, -19.4)]), 0, 4))
    p.append(part(R([(-22.1, -16.9), (-25.6, -32.6), (-9.3, -35.0), (-5.6, -21.0)]), 0, 13.5, 6, 'hipped'))
    p.append(part(R([(-23.6, -32.4), (-24.2, -34.4), (-21.9, -35.7), (-19.5, -34.5), (-19.8, -37.3),
                     (-12.9, -38.9), (-11.4, -34.4)]), 0, 4))

    # The outline: OpenStreetMap way 448995866, rounded to 0.1 m.
    o = [R([
        (-22.5, 3.3), (-23.9, 3.5), (-26.7, -9.3), (-13.5, -10.5), (-15.6, -18.6), (-22.1, -16.9), (-25.9, -33.2),
        (-24.3, -33.6), (-23.2, -35.3), (-21.9, -35.7), (-19.5, -34.5), (-19.8, -37.3), (-12.9, -38.9),
        (-11.2, -36.5), (-9.7, -31.2), (-8.4, -31.5), (-5.6, -21.0), (-11.9, -19.4), (-9.8, -10.8), (16.0, -12.9),
        (18.7, -2.8), (22.9, -3.8), (25.4, 3.3), (29.9, 2.0), (31.2, 6.4), (44.5, 5.2), (45.7, 11.2), (54.4, 9.2),
        (60.3, 33.1), (42.4, 37.9), (41.1, 31.8), (37.0, 32.9), (33.4, 19.2), (9.7, 25.5), (8.3, 20.6), (2.4, 22.2),
        (3.7, 27.3), (-10.0, 28.7), (-13.1, 17.4), (-18.4, 18.6)])]

    # Its mark: two limestone boxes with overhanging caps over the long glass lobby, as from the park.
    mark = ['######.....',
            '.####.#####',
            '.####..###.',
            '.####..###.',
            '###########',
            '.#########.',
            '.#########.']
    # From Walnut Hill Park, south-east of the lobby stairs, looking north-north-west.
    return {'o': o, 'p': p, 'v': 340, 'g': mark}
