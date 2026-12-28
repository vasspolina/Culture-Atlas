"""Yonago City Museum of Art, Yonago: two red brick blocks either side of a glazed entrance on a paved square.

Opened in 1983, two storeys (city papers), later altered. The gallery block on the right of the entrance is the tallest; the block on the left is
lower and has a single-storey brick room in front of it. The outline is OpenStreetMap's and agrees with the national
aerial photograph, which also gives the low room, the step between the roofs and the entrance canopy. Published: height
13.1 m (Yonago's 3D city model, Project PLATEAU, 2024). Estimated from the museum's own photographs of the entrance: the
lower roofs (10.8 and 10 m), the low room (5.2 m) and the canopy (3.4 m). No photograph of the back was found, so it
is drawn as plain walls. The covered way across the square is left out.
`along` runs south-east (133.4 degrees) towards the square; `out` runs south-west.
"""


def draw(h):
    s = h.site(133.4, 35.4287, 133.331)
    p = [
        h.part(s.box(-14.6, 16.4, -23.3, -10.5), 0, 13.1),            # the tall gallery block
        h.part(s.ring([(-14.6, -10.5), (14.3, -10.5), (14.3, 1), (-15.8, 1), (-15.6, -2.6), (-14.6, -2.5)]), 0, 10),
        h.part(s.ring([(-15.8, 1), (16.5, 1), (16.5, 16), (-14.1, 15.9), (-14.6, 11.8), (-15.9, 11.9)]), 0, 10.8),
        h.part(s.box(16.5, 23, 1.6, 14.5), 0, 5.2),                   # the low brick room
        h.part(s.box(14.3, 18, -6, -1), 3, 3.4),                      # the entrance canopy
        h.part(s.box(17.3, 17.9, -5.8, -5.2), 0, 3),
        h.part(s.box(17.3, 17.9, -1.8, -1.2), 0, 3),
    ]
    o = s.ring([(-14.6, -23.3), (16.4, -23.3), (16.4, -10.5), (14.3, -10.5), (14.3, 1), (16.5, 1), (16.5, 1.6), (23, 1.6),
                (23, 14.5), (16.5, 14.5), (16.5, 16), (-14.1, 15.9), (-14.6, 11.8), (-15.9, 11.9), (-15.6, -2.6), (-14.6, -2.5)])
    mark = ['.......####',
            '###....####',
            '###########',
            '###.#.#####',
            '###.#.#####',
            '###.....###',
            '###.#.#.###']
    return {'o': [o], 'p': p, 'v': 320, 'g': mark}
