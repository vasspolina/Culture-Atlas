"""House of Terror (Terror Haza Muzeum), Andrassy ut 60, Budapest: the neo-Renaissance corner tenement on Andrassy ut
and Csengery utca (Adolf Feszty, 1880), seat of the Arrow Cross and then of the communist state security (AVO/AVH),
made a museum in 2002 (Janos Sandor, architect; Attila F. Kovacs, interior and the exterior frame). The 2002 frame is
the building's mark: a black metal plate cantilevered out over both streets at the roof edge, with TERROR, the star
and the arrow cross cut through it, carried down to the pavement at both ends of the frontage by black vertical blades.

Sources: OpenStreetMap relation 2203495 ("Terror Haza Muzeum", wikidata Q372376; outer way 25218649, inner courtyard
way 25218651), kept as the outline and for the wings round the courtyard; the Hungarian Wikipedia article (three
storeys above the ground floor, neo-Renaissance, 1880, Feszty; the lettering along the roof edge from 2002). Wikimedia
Commons photographs "House of Terror, Budapest.jpg" and "House of Terror - panoramio (2).jpg" (both from the
crossing, looking at the corner: a narrow canted corner bay, about eleven bays along Csengery utca on the left and
six along Andrassy ut on the right, a rusticated ground floor with arched windows, three upper floors, a deep
cornice; the black plate running round both fronts above the cornice with a square, sharp outer corner, and a black
blade at the far end of each front standing from the plate to the ground beside the neighbours). No roof shows above
the plate from the street and no aerial view was seen, so the roof is drawn flat at the cornice.

Published: the plan (the mapped outline: 23.3 m on Andrassy ut, 30.6 m on Csengery utca, a courtyard of about 7.5 by
13 m), the storey count. Estimated from the photographs, scaled by the bays and storeys: cornice 21 m (a raised
ground floor of about 6.5 m and three floors of 4 to 4.5 m with the frieze); the corner chamfer 2.2 m; the plate
21.5 to 22.3 m high, reaching about 4 m out from the fronts; the blades 0.4 m thick, as deep as the plate, from the
ground to the plate. The wings round the courtyard are drawn at the street height.

`along` runs north-east (bearing 48.3) along the Andrassy ut front from the street corner with Csengery utca
(47.5067249, 19.0651308); `out` runs square to it, to the south-east, so the building lies at negative `out` (from 0
at the Andrassy front to about -31 at the back) and Andrassy ut at positive `out`; Csengery utca runs along `along` 0
towards negative `out`, the street at negative `along`.
"""

OUTLINE = [[19.0648623, 47.5069309], [19.0650069, 47.5070283], [19.0650807, 47.507075], [19.0653617, 47.5068641],
           [19.0651308, 47.5067249], [19.065009, 47.5068183], [19.0648623, 47.5069309]]

CORNICE = 21.0
REACH = 4.0           # how far the plate and the blades stand out from the fronts
PLATE = (21.5, 22.3)  # the plate's underside and top
CH = 2.2              # the canted corner


def draw(h):
    s = h.site(48.25, 47.5067249, 19.0651308)
    part = h.part
    p = []
    # The Andrassy ut wing, with the canted corner.
    p.append(part(s.ring([(CH, 0), (23.27, 0), (23.2, -11.4), (0.05, -11.4), (0, -CH)]), 0, CORNICE))
    # The Csengery utca wing.
    p.append(part(s.ring([(0.05, -11.4), (12.7, -11.4), (12.6, -30.9), (0.21, -30.55)]), 0, CORNICE))
    # The back wing on the party wall, and the side wing on the party wall with Andrassy ut 62.
    p.append(part(s.ring([(12.6, -24.4), (23.17, -24.4), (23.14, -31.59), (15.54, -31.4), (12.6, -30.9)]), 0, CORNICE))
    p.append(part(s.box(20.1, 23.2, -24.4, -11.4), 0, CORNICE))
    # The black plate round both fronts at the roof edge, square at its outer corner.
    p.append(part(s.ring([(-REACH, REACH), (23.27, REACH), (23.27, -0.5), (CH, -0.5), (-0.5, -CH), (-0.5, -30.55),
                          (-REACH, -30.55)]), *PLATE))
    # The two blades carrying the plate down to the pavement at the ends of the fronts.
    p.append(part(s.box(22.87, 23.27, 0, REACH), 0, PLATE[1]))
    p.append(part(s.box(-REACH, 0, -30.55, -30.15), 0, PLATE[1]))
    return {
        'o': [OUTLINE],
        'p': p,
        'v': 3,   # looking north at the corner: Csengery utca on the left, Andrassy ut on the right, the plate above
        'g': [
            '###########',
            '###########',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#######.#',
            '#.##...##.#',
            '#.#######.#',
        ],
    }
