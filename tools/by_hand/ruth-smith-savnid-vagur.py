"""Ruth Smith Savnið, Vágsvegur 101, Vágur: the old village school of 1884 (the date is on its wall), a long plain house
with a yellow stone ground floor, a brown boarded floor set slightly out over it, and a steep red roof with one chimney.

The outline, 18.9 by 6.8 m, is OpenStreetMap's. The heights are scaled to that length from a square-on photograph of
the sea front (Visit Faroe Islands): 3.2 m for the ground floor with its plinth, 6.5 m to the eaves, about 9.9 m to the
ridge, and the place of the chimney. All four sides are seen between five photographs (Visit Faroe Islands, Flickr).
The street side stands about 0.7 m higher than the garden side, judged from the doors; the building is drawn from the
garden's level, with that bank under the doors. The little museum of the village and the war shares the house.
`along` runs east with the fronts (90.9 degrees), `out` runs south to the harbour.
"""


def draw(h):
    s = h.site(90.9, 61.47267, -6.82166)
    part, box = h.part, s.box
    p = [
        # Plinth, stone floor, boarded floor, roof.
        part(box(-8.6, 10.3, -4.4, 2.4), 0, 0.6),
        part(box(-8.5, 10.2, -4.3, 2.3), 0.6, 3.1),
        part(box(-8.62, 10.32, -4.42, 2.42), 3.1, 3.3),
        part(box(-8.6, 10.3, -4.4, 2.4), 3.3, 6.5),
        part(box(-8.8, 10.5, -4.65, 2.65), 6.5, 9.9, 3.4, 'gabled'),
        # The chimney on the ridge.
        part(box(0.1, 0.75, -1.35, -0.65), 9, 10.6),
        part(box(0.02, 0.83, -1.43, -0.57), 10.6, 10.75),
        # The bank along the street, at the level of the doors.
        part(box(-8.6, 10.3, -5.3, -4.4), 0, 0.7),
    ]
    # The long roof with its chimney, the boarded floor, the arched windows below.
    mark = ['.....#.....',
            '.#########.',
            '###########',
            '###########',
            '#.##.#.##.#',
            '###########',
            '...........',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [box(-8.6, 10.3, -4.4, 2.4)], 'p': p, 'v': 22, 'g': mark}
