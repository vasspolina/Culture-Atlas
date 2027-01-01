"""Art Museum of Southeast Texas, 500 Main Street, Beaumont (opened 1987): four one-storey gallery pavilions with
flat roofs set at the corners of a cross, a taller block at the crossing under a glass pyramid, and a free-standing
entrance pavilion with a pediment on each face, joined to the museum by a covered walk.

The plan is OpenStreetMap's (ways 606510262 and 606510263), which fits the USGS laser scan of 2016 (TX Neches B1) to
about 2 m. Heights are measured from that scan: pavilions 6.5 m, the crossing block 10.1 m, the pyramid's point
17.6 m, the covered walk 5.1 m, the entrance pavilion 6.3 m with its pediments reaching 8.3 m. The pyramid's own
base (a 12 m drum to 12 m, the glass from there) is read from photographs (beaumontcvb.com, Tripadvisor, aerial
views on aroundus.com and trek.zone, all naming the museum; the name is cut in the entrance frieze).
The record's pin lies on the street corner about 75 m north-west of the building; the drawing stands at the building.
`along` runs north-east (bearing 47.9), `out` runs south-east, towards the entrance pavilion.
"""


def draw(h):
    s = h.site(47.9, 30.083126, -94.097444)
    part, box = h.part, s.box
    p = [part(box(-21.1, -3.5, 4.1, 19.6), 0, 6.5),
         part(box(-19.7, -2.8, -29.2, -10.2), 0, 6.5),
         part(box(11.4, 27.3, -27.8, -9.8), 0, 6.5),
         part(box(11.7, 28.7, 3.3, 19.9), 0, 6.5),
         part(box(-12.1, 21.0, -12.2, 10.2), 0, 6.5),          # the body between the pavilions
         part(box(-4.0, 12.2, -8.8, 7.2), 0, 10.1),            # the crossing block
         part(box(-1.9, 10.1, -6.8, 5.2), 10.1, 12.0),
         part(box(-0.9, 9.1, -5.8, 4.2), 12.0, 17.6, 5.6, 'pyramidal'),
         part(box(1.1, 6.6, 10.2, 33.4), 0, 5.1),              # the covered walk
         part(box(-4.9, 12.4, 33.4, 50.3), 0, 6.3)]            # the entrance pavilion
    # Its two pediments, each drawn as three steps.
    for o0, o1 in ((33.4, 34.2), (49.5, 50.3)):
        for k, half in enumerate((5.5, 3.7, 1.8)):
            p.append(part(box(3.75 - half, 3.75 + half, o0, o1), 6.3 + 0.67 * k, 6.3 + 0.67 * (k + 1)))
    main = s.ring([(-3.5, 19.6), (-21.1, 19.6), (-21.1, 4.1), (-12.1, 4.1), (-12.1, -10.2), (-19.7, -10.2), (-19.7, -29.2),
                   (-2.8, -29.2), (-2.8, -12.2), (11.4, -12.2), (11.4, -27.8), (27.3, -27.8), (27.3, -9.8), (21.0, -9.8),
                   (21.0, 3.3), (28.7, 3.3), (28.7, 19.9), (11.7, 19.9), (11.7, 10.2), (6.6, 10.2), (6.6, 33.4),
                   (12.4, 33.4), (12.4, 50.3), (-4.9, 50.3), (-4.9, 33.4), (1.1, 33.4), (1.1, 10.2), (-3.5, 10.2)])
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '...#####...',
            '.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [main], 'p': p, 'v': 318, 'g': mark}
