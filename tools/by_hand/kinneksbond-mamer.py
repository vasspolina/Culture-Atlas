"""Kinneksbond, centre culturel, Mamer (architect Jim Clemes, as archi-guide.com and the architect's site credit it): a long low concrete foyer
range, the hall standing over it, and the higher stage block behind.

Plan and heights: Luxembourg's open 0.5 m lidar surface of 2024 less its terrain, checked against OpenStreetMap's outline (way 98675174, named
"Kinneksbond"), which lies about a metre off it, and against photographs of the south-west front and the corner by the street. Heights are the wall
tops: 6.1 m for the low range, 10.3 m for the hall, 12.5 m for the stage block, above the forecourt (293.3 m above sea).
Left out: the music school at the corner of the road and the glass link that has joined it to the south-west front since; they are not the centre.

`along` runs north-east (bearing 36.2) from the front's south corner, `out` south-east; the building lies at out -37 to 0.
"""


def draw(h):
    s = h.site(36.2, 49.628423, 6.030959)
    r, part = s.ring, h.part
    # The low range stands back from the street wall where the hall rises, between along 10.5 and 37.
    low = [(-.5, 0), (73.5, 0), (86, -12.8), (66.5, -12.8), (62.8, -18.2), (45.7, -37.3), (37, -37.3), (37, -34.7), (10.5, -34.7), (10.5, -37.3), (.8, -37.3)]
    p = [part(r(low), 0, 6.1),
         part(s.box(10.5, 39.5, -34.7, -13.8), 0, 10.3),
         part(r([(37, -37.3), (45.7, -37.3), (62.8, -18.2), (56.8, -10.6), (37, -10.6), (37, -13.8), (39.5, -13.8), (39.5, -34.7), (37, -34.7)]), 0, 12.5)]
    return {'o': [r(low)], 'p': p, 'v': 62,
            'g': ['.####......',
                  '.####......',
                  '.#######...',
                  '.#######...',
                  '###########',
                  '#.#.#...#.#',
                  '#.#.#...###',
                  '#.#.#...###']}
