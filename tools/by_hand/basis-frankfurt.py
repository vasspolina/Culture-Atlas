"""basis Frankfurt: the former Hotel Silvana, Gutleutstraße 8-12, Frankfurt am Main (Johann Ludwig Balthasar Modrow,
1907, for the building contractor Fritz Köster; a listed monument).

basis e.V. runs studios, an exhibition space and a reading room in the whole house, which the City of Frankfurt
bought from the State of Hesse in 2016. The house is one long street block of five storeys in yellow sandstone, with a
set-back roof storey behind a railing and a flat roof. Its street front faces south-east onto Gutleutstraße. The front
has two oriels, corbelled out at second-floor level and once crowned with domes (gone). Between them sits a pilastered
middle bay over the arched entrance, once under a gable, now cut off level with the cornice.

Sources: OpenStreetMap way 174290411 (building=hotel, name "Hotel Silvana", addr Gutleutstraße 8-12, architect
Modrow, 1907); its outline matches the Esri World Imagery aerial (a flat dark roof, a paved courtyard behind on the
north-west) and is used as it is: 46.0 m along the street, 13.7 m deep, the north-east rear corner cut off, the middle
bay standing 0.6 m proud of the front. Photograph seen: Wikimedia Commons "Frankfurt_Gutleutstraße_8-12.20130326.jpg"
(the whole street front, square on). The Hessian monument list (via German Wikipedia's list of monuments in the
Bahnhofsviertel) gives the sandstone front, the twin oriels once domed, and the gable. Published: the plan (OSM) and
the date. Estimated from the photograph, scaled by the 46 m front: the ground floor 4.7 m, the main cornice 20.0 m,
the roof storey to 23 m and set back about 1.5 m, the oriels from 8.0 m to their cornices at 20.5 m, 4.8 m wide and 0.9 m deep, the portal 5.6 m.
The rear and the roof storey's depth are not seen in any photograph; the aerial shows one flat roof, no rear wing.

Frame: h.site(49.9) at the south-west front corner (50.1076708, 8.6713494): `along` runs north-east along the
Gutleutstraße front, `out` runs square to it towards the street (the house lies at out 0 to -13.7), in metres.
"""

LAT, LON = 50.1076708, 8.6713494

# OpenStreetMap way 174290411, as (along, out) in the frame.
PLAN = [(0.15, -13.67), (19.37, -13.65), (20.72, -13.67), (28.08, -13.65), (33.38, -13.64), (34.33, -13.5),
        (46.17, -11.66), (46.12, -7.38), (46.04, 0.03), (26.45, -0.07), (26.48, 0.23), (25.72, 0.25), (25.71, 0.59),
        (20.37, 0.59), (20.33, 0.34), (19.88, 0.35), (19.88, -0.01), (0.0, 0.0)]


def draw(h):
    s = h.site(49.9, LAT, LON)
    plan = s.ring(PLAN)
    parts = [
        h.part(plan, 0, 20.0),                                   # the five-storey block, to the main cornice
        # roof storey behind the railing, set back from the front and a little from the rear
        h.part(s.ring([(0.8, -1.5), (45.3, -1.5), (45.3, -11.2), (34.3, -12.8), (0.8, -12.8)]), 20.0, 23.0),
        h.part(s.box(19.9, 26.5, -1.0, 0.6), 0, 20.8),          # middle bay over the entrance, its gable cut off
        h.part(s.box(21.2, 25.2, 0.5, 1.0), 0, 5.6),            # arched entrance portal with its columns
        h.part(s.box(0.0, 46.0, -0.5, 0.3), 19.4, 20.0),        # main cornice
    ]
    for a0, a1 in ((12.6, 17.4), (28.8, 33.6)):                 # the twin oriels, south-west and north-east
        parts += [
            h.part(s.box(a0 + 0.8, a1 - 0.8, -0.5, 0.5), 7.2, 8.0),   # corbel
            h.part(s.box(a0, a1, -0.5, 0.9), 8.0, 19.9),              # the oriel, second to fourth floor
            h.part(s.box(a0 - 0.2, a1 + 0.2, -0.5, 1.1), 19.9, 20.5), # its cornice, where the dome stood
        ]
    return {
        'o': [plan],
        'p': parts,
        'v': 320,     # looking north-west, onto the Gutleutstraße front
        'g': [
            '..#######..',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#....#....#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
        ],
    }
