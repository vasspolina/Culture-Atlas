"""North Hamgyong Province E-Library, Chongjin (opened 2012; architect not published).

A plain two-storey block with a flat pale roof on the east side of the statue lawn of Chongjin's central square,
across the road from the wood behind the statues: stone-faced piers the full height with glass between them, and the
entrance on a paved terrace on the west face. The building is OpenStreetMap's way 388491295, named for the library
and tied to its Wikidata entry (Q101525709); Koryo Tours' page on the revolutionary history museum puts the library
across from the museum, on the other side of the statues, and the glass of the entrance in the Commons photograph
reflects the trees it faces. Wikidata's own coordinates, and the record's pin, lie about 215 m to the west, on the
road beside the museum, where no such building stands. Views seen: Wikimedia Commons "함경북도도서관 2014-08-19.jpg"
(the entrance, close: one bay, piers and glazing only), the inside (Commons and Koryo Tours), and Esri World Imagery
from above. No photograph of a whole face was found, so the model is the plan and nothing more. Published: opened
2012, two floors (Koryo Tours). The plan is the mapped outline (27 m by 56 m), which agrees with the aerial view to
within 5 m; the lower range along the back is measured off the aerial view (about 9 m by 26 m). Heights are
estimates: 12 m for two tall floors, in keeping with the shadow beside that of the five-storey block to the north;
7 m for the back range. The frame is set at the south-west corner: `along` runs with the west face, from south to
north; `out` runs back from it, away from the statues.
"""


def draw(h):
    ring = [[129.7964105, 41.7894185], [129.7967082, 41.7895151], [129.7969717, 41.7890636], [129.796674, 41.788967],
            [129.7964105, 41.7894185]]
    s = h.site(336.3, 41.788967, 129.796674)
    part = h.part
    back = s.box(17, 43, 27, 36)
    p = [
        part(ring, 0, 12.0),            # the library
        part(back, 0, 7.0),             # the lower range behind it
    ]
    return {
        'o': [ring, back],
        'p': p,
        'v': 66,
        'g': [
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
