"""Morija Museum & Archives, Morija, Lesotho: a yellow building at the foot of Makhoarane.

One low, wide gabled hall, split down the middle by a narrow nave that stands well above it under its own small gable.
At the garden end the nave comes forward as an open two-storey porch, like a tower. On the parking side a lean-to
range runs across the front, with a gabled entrance porch in the middle of it.

Measured: the outline from OpenStreetMap; the nave running the whole length from Esri's aerial photograph, which is
coarse here (about 60 cm a pixel).
Seen in photographs: the parking front (Flickr, wheretostay.co.za) and the garden front (wheretostay.co.za).
Heights: scaled from the measured width on the garden front, and from the door on the parking front, so good to about
half a metre. Estimated: how deep the lean-to and the entrance porch are. The steel exhibition shed, a separate
building whose place could not be established, is left out.

`along` runs from the garden to the parking front, to the north-north-east; `out` runs east.
"""


def draw(h):
    s = h.site(12.0, -29.6263121, 27.5088475)
    part = h.part
    p = [
        # The hall, its eaves low at the sides, and the nave that rises out of it.
        part(s.box(-12.2, 1.4, -5.8, 12.0), 0, 6.1, 2.6, 'gabled')[:6] + [1],
        part(s.box(-12.2, 1.6, 0.5, 5.3), 0, 9.6, 1.4, 'gabled'),
        # The tall porch on the garden: two piers, the balcony floor, the wall over it, the gable.
        part(s.box(-16.6, -12.2, 0.2, 1.1), 0, 8.4),
        part(s.box(-16.6, -12.2, 4.7, 5.6), 0, 8.4),
        part(s.box(-16.6, -12.2, 1.1, 4.7), 3.6, 5.0),
        part(s.box(-16.6, -12.2, 1.1, 4.7), 7.6, 8.4),
        part(s.box(-16.8, -12.2, -0.1, 5.9), 8.4, 9.9, 1.5, 'gabled')[:6] + [1],
        # The lean-to across the parking front and the entrance porch.
        part(s.box(1.4, 4.4, -5.8, 12.0), 0, 3.4),
        part(s.box(4.4, 6.6, 0.6, 1.4), 0, 4.5),
        part(s.box(4.4, 6.6, 4.4, 5.2), 0, 4.5),
        part(s.box(4.4, 6.6, 1.4, 4.4), 3.2, 4.5),
        part(s.box(1.4, 6.8, 0.2, 5.6), 3.4, 6.0, 1.5, 'gabled'),
        # The low wall of the terrace before it.
        part(s.box(6.2, 6.5, -5.8, 0.6), 0, 1.0),
        part(s.box(6.2, 6.5, 5.2, 12.0), 0, 1.0),
    ]
    o = s.ring([(-12.2, -5.8), (6.5, -5.8), (6.5, 12.0), (-12.2, 12.0), (-12.2, 5.6), (-16.6, 5.6), (-16.6, 0.2), (-12.2, 0.2)])
    # Its mark: the high gable behind the porch gable, the long low roof.
    mark = ['.....#.....',
            '....###....',
            '....###....',
            '.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '####...####',
            '#.##...##.#',
            '#.##...##.#',
            '####...####']
    # The parking front, from its left.
    return {'o': [o], 'p': p, 'v': 215, 'g': mark}
