"""South Georgia Museum, Grytviken: the whaling station manager's white wooden villa, long and low, with a red gabled
roof, a tall cross gable in the middle of the front and a small gabled porch under it.

The outline, 23.1 by 14.6 m, is OpenStreetMap's. The place and size of the gables, the porch and the low annex at the
north-east end are measured from a square-on photograph of the front (Flickr), scaled to that length; the same picture
gives the eaves at 3.3 m, the main ridge at about 8.2 m and the cross gable at 8.6 m, estimates allowing for distance.
The front and both ends were seen; the back was not, and is left plain. No aerial picture shows it. The Carr Maritime
Gallery and Drukken Villa, separate buildings beside it, are left out.
`along` runs north-east with the front (39.2 degrees), `out` runs south-east to the cove.
"""


def draw(h):
    s = h.site(39.2, -54.2800898, -36.5076169)
    part, box = h.part, s.box
    c = -0.7     # the middle of the cross gable
    p = [
        # The plinth, the main house and the lower annex on its north-east end.
        part(box(-11.5, 9.4, -7.3, 7.3), 0, 0.5),
        part(box(-11.3, 9.4, -7.1, 7.1), 0.5, 3.3),
        part(box(-11.6, 9.5, -7.4, 7.4), 3.3, 8.2, 4.9, 'gabled'),
        part(box(9.4, 11.6, -5.6, 7), 0, 2.9),
        # The annex roof, as a slope up to a lower ridge.
        part(box(9.5, 11.7, 5.6, 7.2), 2.9, 3.7),
        part(box(9.5, 11.7, 4, 5.6), 2.9, 4.6),
        part(box(9.5, 11.7, 2.4, 4), 2.9, 5.5),
        part(box(9.5, 11.7, -1, 2.4), 2.9, 6.2),
        part(box(9.5, 11.7, -2.6, -1), 2.9, 5.5),
        part(box(9.5, 11.7, -4.2, -2.6), 2.9, 4.6),
        part(box(9.5, 11.7, -5.8, -4.2), 2.9, 3.7),
        # The cross gable, flush with the front.
        part(box(c - 2.7, c + 2.7, 0, 7.3), 0.5, 6.1),
        part(box(c - 3, c + 3, 0, 7.6), 6.1, 8.6, 2.5, 'gabled'),
        # The porch and its steps.
        part(box(c - 1.2, c + 1.2, 6, 8.6), 0, 3),
        part(box(c - 1.45, c + 1.45, 5.4, 8.9), 3, 4.6, 1.6, 'gabled'),
        part(box(c - 1.1, c + 1.1, 8.6, 9.2), 0, 0.7),
        part(box(c - 1.1, c + 1.1, 9.2, 9.8), 0, 0.35),
    ]
    # The long roof, the cross gable and the little porch inside it.
    mark = ['.....#.....',
            '....###....',
            '.####.####.',
            '.###...###.',
            '####.#.####',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '####...####']
    return {'o': [s.box(-11.5, 11.6, -7.3, 7.3)], 'p': p, 'v': 325, 'g': mark}
