"""Ruhrtriennale: the head office of Kultur Ruhr GmbH, Gerard-Mortier-Platz 1, Bochum (ARCHWERK, Bochum, general
planners; interiors RAUMKONTOR, Duesseldorf; finished February 2017).

The festival plays in industrial halls across the Ruhr and has no building of its own to stand for it; the record's pin
(51.47951, 7.19935) falls inside its head office, the Kultur Ruhr GmbH office on the edge of the Westpark, about 230 m
south of the Jahrhunderthalle (its main venue, OpenStreetMap way 59857691, not drawn here). The office is a plain
three-storey block clad in black clinker brick with tall windows set in a staggered pattern, under a flat roof behind a
low parapet. Its main entrance is in the middle of the long south-south-east face, on the parking side.

Sources: OpenStreetMap way 495967090 (name "Kultur Ruhr GmbH", building=office, 3 levels, flat roof, main entrance node
on the south face), whose outline is used as it is: a clean rectangle 47.4 by 13.3 m. The Heinze architecture portal's
entry "Neubau Kultur Ruhr" (photographs of the long faces and the east end, plans, section A-A, elevations north, south
and west). Published: clear inner span 12.17 by 46.55 m, 1,890 m2 gross floor area, 7,000 m3 gross volume, reinforced
concrete. Estimated: the height, 11.4 m to the parapet, scaled from section A-A (three storeys of about 3.6 m on a
13.2 m wide section), which agrees with the published volume (7,000 m3 over 630 m2 is 11.1 m). The rooftop solar array
the section notes sits behind the parapet and shows in no photograph; it is not drawn.
`along` runs east-north-east along the long faces from the south-west corner (0) to the east end (47.4); `out` runs
south-south-east, from the north face on the park (-13.3) to the south entrance face (0).
"""


def draw(h):
    s = h.site(69.27, 51.4793815, 7.1990666)
    ring = s.box(0, 47.42, -13.3, 0)
    p = [h.part(ring, 0, 11.4, 0, 'flat')]
    return {
        'o': [ring],
        'p': p,
        'v': 339,   # looking north-north-west at the long south face with the entrance
        'g': [
            '...........',
            '###########',
            '#.##.##.#.#',
            '##.#.##.#.#',
            '#.##.#.##.#',
            '##.##.#.#.#',
            '#.#.##.##.#',
            '##.#.#.#.##',
            '###########',
        ],
    }
