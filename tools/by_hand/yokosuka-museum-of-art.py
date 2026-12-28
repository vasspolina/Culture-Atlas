"""Yokosuka Museum of Art (2007): a low glass box sunk into the hillside, with a walk of curving deck over its roof.

The outline is OpenStreetMap's, which agrees with the city's 3D model (Project PLATEAU, 2020). That model gives the measured
heights used here: front range, side range and workshop wing 3.6 m, glass box 7.5 m, roof deck with its rail 9 m, roof pavilion
11.3 m. The curves of the deck are traced from the aerial picture of Japan's mapping agency. Photographs on tecture.jp,
yokosuka-moa.jp, casabrutus.com and yokosuka-kanko.com show the lawn side, the roof and an aerial from the land side.
The ground is drawn flat at the level of the lawn's upper edge: it really rises behind to the deck and falls to the sea in front,
where the workshop wing shows a lower storey. A small detached service block to the east is left out.
`along` runs north-west (310.2 degrees), along the front; `out` runs north-east, to the lawn and the sea.
"""

def draw(h):
    s = h.site(310.2, 35.259442, 139.737936)
    deck = [(7.5, 0.6), (8.5, 7.8), (10, 13.6), (12.6, 15.6), (14.6, 13), (15.9, 8.5), (18.2, 4), (22.4, 2.3), (26.7, 4.5), (29.3, 9.1), (28.3, 13),
            (24.7, 16.9), (22.1, 20.2), (22.4, 23.4), (26, 27.3), (28.9, 31.9), (28.9, 36.4), (25.4, 39.4), (20.8, 39), (18.2, 35.8), (16.9, 30.6),
            (14.3, 24.7), (11.7, 23.1), (8.5, 24.7), (5.9, 28.6), (4, 30.6), (4, 26.2), (-4.6, 26.2), (-3.9, 23.4), (-0.9, 20.2), (-1.3, 15.6),
            (-3.9, 12.4), (-6.9, 8.5), (-5.9, 4.6), (-2, 2.6), (2.6, 2.6), (4.8, 0.6)]
    p = [
        h.part(s.box(-12.3, 34.3, -3.2, 45.7), 0, 7.5),                # the glass box
        h.part(s.ring(deck), 7.5, 9),                                  # the deck on its roof
        h.part(s.box(4.8, 7.6, -9, 0.6), 7.5, 9),                      # the bridge to the hill
        h.part(s.box(-6.2, 4, 26.2, 32), 7.5, 11.3),                   # the roof pavilion
        h.part(s.box(-24.4, -17.8, -8.5, 51.3), 0, 3.6),               # the side range
        h.part(s.box(-17.8, -12.3, 23.4, 28.4), 0, 3.6),               # its link to the box
        # The front range: glass under a roof that stands out over the lawn and at the open north-west end.
        h.part(s.box(-55.5, 46.4, 45.7, 55.5), 3, 3.6),
        h.part(s.box(-55.5, 34.3, 45.7, 53.8), 0, 3),
        h.part(s.box(-37.3, -30.7, 55.5, 90.8), 0, 3.6),               # the workshop wing down the lawn
        h.part(s.box(-43.8, -37.3, 61.1, 67.6), 0, 6),
    ]
    o = [(-24.4, -8.5), (-17.8, -8.5), (-17.8, 23.4), (-12.3, 23.4), (-12.3, -3.2), (34.3, -3.2), (34.3, 45.7), (46.4, 45.7), (46.4, 55.5), (-30.7, 55.5), (-30.7, 90.8),
         (-37.3, 90.8), (-37.3, 67.6), (-43.8, 67.6), (-43.8, 61.1), (-37.3, 61.1), (-37.3, 55.5), (-55.5, 55.5), (-55.5, 45.7), (-24.4, 45.7)]
    mark = ['.....##....',
            '.....##....',
            '...#######.',
            '...#.#.#.#.',
            '...#.#.#.#.',
            '###########',
            '#..#..#..#.',
            '#..#..#..#.']
    return {'o': [s.ring(o)], 'p': p, 'v': 235, 'g': mark}
