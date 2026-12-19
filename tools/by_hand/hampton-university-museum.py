"""Hampton University Museum, the Huntington Building, Frissell Avenue, Hampton University, Hampton, Virginia (built
in 1903 as the Collis P. Huntington Memorial Library, a gift of Arabella Huntington; the museum moved in after a
renovation in 1997; a one-storey addition by Clark Nexsen, about 4,000 sq ft, opened in 2023).

A Beaux-Arts library of red brick with stone trim: a square block of two tall storeys under a band of red-tile roof,
its front to the south-east with a narrow pedimented pavilion (two columns in antis over the door), a raised attic
behind the pediment and a low white dome on it. A flat-roofed wing stands behind (north-west), with a smaller annex at
its north corner, and the 2023 addition stands against the south-west side.

Sources: OpenStreetMap way 388346837 "Hampton University Museum" (wikidata Q20180409; no heights), which matches the
Esri World Imagery aerial to about 1 m and gives the outline of the library and the rear wing. The 2023 addition is not
in OpenStreetMap; its box is taken from the aerial (a flat white roof against the south-west side, about 15 by 26 m).
Photographs seen: Wikimedia Commons "HAMPTON UNIVERSITY Hampton University Museum, formerly the Collis P. Huntington
Memorial Library" (2010, the front from the south-east), "Huntington Library, Hampton Institute" (1910, from the
south-west: hipped tile roofs and a taller ribbed dome, since replaced by today's low smooth one), and Clark Nexsen's
photographs of the addition (brick box, stone cornice, glass entrance between two columns, one tall storey).
Published: the date, the addition's floor area and its single storey. Estimated: every height. Scaled from the 2010
photograph on the pavilion's 9.6 m width (the OpenStreetMap jog): cornice 12.3 m, pediment apex 14.9 m, attic 16 m,
dome about 11 m across rising 4 m to 20.5 m. The red-tile band reads about 3 m wide on the aerial with a flat roof
inside it, drawn as a 1.5 m step. The rear wing (10 m), the north annex (8 m) and the addition (7 m, from the door in
the Clark Nexsen photograph) are estimates.

Frame: h.site(46.5) at the pin: `along` runs north-east, with the front; `out` runs south-east, toward the front, in
metres.
"""

# The library block (OpenStreetMap way 388346837, the part in front of the rear wing), as (along, out).
MAIN = [(-16.2, -9.3), (15.5, -9.3), (15.5, -5.0), (15.9, -5.0), (15.9, 11.3), (16.8, 11.3), (16.8, 23.9),
        (6.9, 23.9), (6.9, 24.7), (-7.2, 24.7), (-7.2, 23.9), (-17.5, 23.9), (-17.4, 11.6), (-16.5, 11.6),
        (-16.4, -4.6), (-16.2, -4.6)]
# The whole mapped outline: library, pedimented pavilion, rear wing and north annex.
OUTLINE = [(-14.6, -25.2), (13.9, -25.3), (13.9, -18.8), (25.6, -18.7), (25.6, -10.0), (20.5, -10.0), (20.5, -9.3),
           (15.5, -9.3), (15.5, -5.0), (15.9, -5.0), (15.9, 11.3), (16.8, 11.3), (16.8, 23.9), (6.9, 23.9),
           (6.9, 24.7), (4.9, 24.7), (4.9, 27.8), (-5.5, 27.8), (-5.5, 24.8), (-7.2, 24.9), (-7.2, 23.9),
           (-17.5, 23.9), (-17.4, 11.6), (-16.5, 11.6), (-16.4, -4.6), (-16.2, -4.6), (-16.2, -9.2), (-17.3, -9.2),
           (-17.3, -15.6), (-14.6, -15.6)]
ADDITION = (-32.2, -17.4, -12.5, 14.2)   # the 2023 addition, from the aerial

CORNICE, ROOF_TOP, APEX, ATTIC = 12.3, 13.8, 14.9, 16.0
DOME_A, DOME_O, DOME_R = -0.3, 15.3, 5.5


def draw(h):
    s = h.site(46.5)
    part = h.part
    p = [
        part(s.ring(MAIN), 0, CORNICE),                                    # the library, two tall storeys
        part(s.box(-14.6, 13.8, -6.5, 21.0), CORNICE, ROOF_TOP),           # inside the red-tile band, flat
        part(s.box(-5.1, 4.5, 13.0, 27.8), 0, APEX, APEX - CORNICE, 'gabled'),   # pedimented pavilion, ridge to the front
        part(s.box(-6.8, 6.2, 9.0, 21.5), CORNICE, ATTIC),                 # the attic behind the pediment
        part(s.circle(DOME_A, DOME_O, DOME_R + 0.3), ATTIC, ATTIC + 0.5),  # the dome's base ring
        part(s.circle(DOME_A, DOME_O, DOME_R), ATTIC + 0.5, ATTIC + 4.5, 4.0, 'dome'),
        part(s.ring([(-14.6, -25.2), (13.9, -25.3), (13.9, -9.3), (-17.3, -9.3), (-17.3, -15.6), (-14.6, -15.6)]),
             0, 10.0),                                                     # flat-roofed rear wing
        part(s.box(13.9, 25.6, -18.7, -9.5), 0, 8.0),                      # annex at the north corner
        part(s.box(*ADDITION), 0, 7.0),                                    # the 2023 addition
    ]
    o = [s.ring(OUTLINE), s.box(*ADDITION)]
    # Its mark: the low dome over the pediment, two columns between brick wings.
    mark = ['....###....',
            '..#######..',
            '.#########.',
            '....###....',
            '..#######..',
            '###########',
            '##.#...#.##',
            '##.#...#.##',
            '##.#...#.##',
            '###########']
    # From the south-east, looking north-west at the front across Frissell Avenue, a little from the south.
    return {'o': o, 'p': p, 'v': 322, 'g': mark}
