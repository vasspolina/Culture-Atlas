"""GAM, Galleria Civica d'Arte Moderna e Contemporanea, Via Magenta 31, Turin (Carlo Bassi and Goffredo Boschetti, competition
1951, opened 1959; closed in the 1980s, reopened 1993; an MVRDV renovation was chosen in 2025, work not yet begun).

The ground is OpenStreetMap's outline (way 123180294, named Galleria civica d'Arte Moderna e Contemporanea, Wikidata
Q3757708), which fits the Esri satellite image: the long gallery block set diagonally in the block, running north-north-west
to south-south-east from Via Magenta, with a lower wing to the west at its north end and a lower wing to the east at its
south end, by Corso Galileo Ferraris, and a round drum at that wing's south-west corner. The low portico by the east
garden, which the satellite image shows but OpenStreetMap does not map, is added as its own ring. Sources for the rest:
the satellite image (the main block's flat roof with a row of small rooftop monitors along each long edge, the west
wing's ridged roof, the east wing's flat roof with its grid of bays) and photographs on Wikimedia Commons: "Gam - Galleria
di Arte Moderna di Torino.JPG" and "GAM-Torino.jpg" (the long face over the garden on Via Magenta: two pale panelled
bands, the upper projecting over the lower, the ground floor set back), "Galleria civica d'arte moderna e contemporanea
di Torino.jpg" (the entrance court under the cantilevered bands), "Monumento ID 0012722848 (1)", "(2)" and "(3).JPG" (the
Corso Galileo Ferraris front with the east wing, and the south end, where the gallery floors stand out as stacked
boxes beside the lower east wing). Published: the architects and dates; the plan, from the outline (main block about
94 m by 26 m). Estimated from the photographs, as no heights are published: the recessed ground storey to 5 m, the
lower band to 12.5 m, the upper band to 19.5 m, its monitors to 21.5 m and a stair head on the south end to 23 m; the
east wing at 11 m; the west wing's eaves at 8 m and ridge at 11 m (no photograph of it found, only the aerial view); the
drum, the portico and the south-west annex at 4 to 5 m.
`along` runs south-south-east down the main block from its north-east corner on Via Magenta (0) to its south end (about
79); `out` runs west-south-west across it, so the face over the east garden lies at out = -5.6, the west face at 20.1,
the west wing reaches out = 64 and the east wing out = -42.
"""

# OpenStreetMap's outline, way 123180294, as (along, out).
OUTLINE = [(66.8, -41.8), (84.9, -24.2), (83.2, -22.0), (84.1, -17.9), (85.5, -18.1), (87.7, -17.0), (90.2, -14.8),
           (91.7, -12.0), (91.6, -8.9), (90.6, -6.7), (88.6, -4.5), (86.0, -3.7), (82.6, -3.8), (79.2, -5.9), (74.9, -5.5),
           (78.7, -1.4), (76.2, 1.6), (76.3, 12.9), (78.5, 16.2), (74.9, 20.1), (37.3, 20.1), (37.3, 26.1), (33.7, 26.1),
           (33.7, 34.8), (23.5, 34.7), (23.4, 54.6), (31.7, 54.7), (31.6, 57.4), (34.5, 57.3), (34.4, 60.3), (31.6, 63.2),
           (23.4, 64.1), (17.1, 64.0), (-2.0, 46.1), (-1.6, 20.4), (-15.1, 20.2), (-15.0, 15.3), (0.0, 0.0), (5.5, -5.6),
           (59.7, -5.5), (59.8, -37.3), (61.8, -37.2), (61.8, -41.8)]


def draw(h):
    s = h.site(162.0, 45.0651699, 7.6691784)      # the main block's north-east corner, by Via Magenta
    part = h.part
    p = []
    o = s.ring(OUTLINE)
    portico = s.ring([(22.0, -5.6), (35.0, -5.6), (35.8, -32.5), (34.2, -38.0), (23.4, -28.2), (21.8, -21.0)])

    # The main block: a recessed ground storey, the lower gallery band, and the upper band projecting over it.
    p.append(part(s.ring([(-11.0, 16.5), (-10.5, 14.0), (2.5, -1.6), (72.0, -1.6), (72.0, 16.5)]), 0, 5.0))
    p.append(part(s.ring([(-13.5, 18.6), (-13.4, 15.6), (1.2, -4.1), (74.5, -4.1), (74.5, 18.6)]), 5.0, 12.5))
    p.append(part(s.ring([(-15.1, 20.2), (-15.0, 15.3), (0.0, 0.0), (5.5, -5.6), (74.9, -5.6), (78.7, -1.4), (76.2, 1.6),
                          (76.3, 12.9), (78.5, 16.2), (74.9, 20.1)]), 12.5, 19.5))
    # The south end: the gallery floors stand out as stacked boxes.
    p.append(part(s.box(68.0, 79.0, -5.6, 10.0), 4.5, 12.5))
    p.append(part(s.box(64.0, 78.5, 13.0, 20.1), 4.0, 11.0))
    p.append(part(s.box(64.0, 78.5, 13.0, 20.1), 11.0, 18.5))
    p.append(part(s.box(66.0, 72.0, 3.0, 9.0), 19.5, 23.0))
    # The rooftop monitors along both long edges.
    for i in range(11):
        a = 6.0 + i * 6.4
        for u in (-4.6, 19.1):
            p.append(part(s.box(a - 0.9, a + 0.9, u - 1.0, u + 1.0), 19.5, 21.5))

    # The west wing at the north end: a ridged roof running out to its cut-off end, a low court piece and an annex.
    p.append(part(s.box(-2.0, 23.5, 20.2, 46.1), 0, 11.0, 3.0, 'gabled'))
    p.append(part(s.ring([(-2.0, 46.1), (23.5, 46.1), (23.4, 64.1), (17.1, 64.0)]), 0, 11.0, 3.0, 'hipped'))
    p.append(part(s.ring([(23.5, 20.2), (37.3, 20.1), (37.3, 26.1), (33.7, 26.1), (33.7, 34.8), (23.5, 34.7)]), 0, 5.0))
    p.append(part(s.ring([(23.4, 54.6), (31.7, 54.7), (31.6, 57.4), (34.5, 57.3), (34.4, 60.3), (31.6, 63.2), (23.4, 64.1)]),
                  0, 4.5))

    # The east wing by Corso Galileo Ferraris, the round drum at its corner, and the low portico by the east garden.
    p.append(part(s.ring([(59.8, -5.6), (59.8, -37.3), (61.8, -37.2), (61.8, -41.8), (66.8, -41.8), (84.9, -24.2),
                          (80.5, -17.0), (76.0, -5.6)]), 0, 11.0))
    p.append(part(s.circle(85.4, -10.8, 6.8, 32), 0, 4.5))
    p.append(part(portico, 0, 4.5))

    # Its mark: the long face on Via Magenta, monitors on the parapet, the upper band over the lower, the ground set back.
    mark = ['.#...#...#.',
            '###########',
            '###########',
            '###########',
            '###########',
            '.#########.',
            '.#########.',
            '.#########.',
            '..#.....#..',
            '..#.....#..']
    # The long face looks north-east over the garden to Via Magenta: the camera looks south-west across it.
    return {'o': [o, portico], 'p': p, 'v': 235, 'g': mark}
