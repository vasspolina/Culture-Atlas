"""Contemporary Arts Museum Houston, 5216 Montrose Boulevard, Houston (Gunnar Birkerts and Associates with Charles
Tapley Associates, opened 1972).

The building is one flat-topped box, parallelogram in plan, clad in corrugated stainless steel. Its sharp corner
points south-west, at the corner of Montrose Boulevard and Bissonnet Street. Inside, the upper Brown Gallery sits at
street level and the Zilkha Gallery sits below grade. A strip of sloped glass at the foot of the walls lights the
lower level. Above ground there is only the steel box, with no setbacks or roof structures in the photographs, so it
is drawn as one part.

Sources: OpenStreetMap way 55563504 "Contemporary Arts Museum Houston" (wikidata Q93691), a parallelogram about
32 m east-west, with slanted sides about 34 m long running north-east. Its outline is used as mapped. Published: the
architect, the date, the parallelogram plan and the stainless-steel cladding (SAH Archipedia, Texas Tech
architecture library). Photographs seen: Wikimedia Commons "Contemporary Arts Museum Houston", "... 0", "... A",
"... exterior" and "... - 87654" (the long walls from Montrose and the garden). No height is published. Estimated:
the wall height of 9 m above grade, scaled from the 4 m sign pylon and the people in front of the walls.

Frame: none needed; the mapped ring is used directly. The camera looks north-north-east (v = 20), at the sharp
south-west corner, as the building is seen from Montrose and Bissonnet.
"""

RING = [
    [-95.3917964, 29.7262832],
    [-95.3915569, 29.7265056],
    [-95.3912263, 29.7265083],
    [-95.3914636, 29.7262883],
    [-95.3917964, 29.7262832],
]


def draw(h):
    return {
        'o': [RING],
        'p': [h.part(RING, 0, 9.0, 0, 'flat')],
        'v': 20,
        'g': [
            '...........',
            '.....######',
            '....#.#.#.#',
            '...#.#.#.#.',
            '..#.#.#.#..',
            '.#.#.#.#...',
            '#.#.#.#....',
            '######.....',
            '...........',
        ],
    }
