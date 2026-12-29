"""Museum Frello, Varde: the long brick house beside St James's church, once the Varde Museum, on the square named after
the painter Otto Frello. Two storeys over a whitewashed base, with a tiled roof whose gables are cut back at the top.
The door is in the middle of the long east side, up five steps.

From the map: the outline. From dated aerials: the half-hipped ends and the ridge along the middle. Estimated from a
photograph from the north-east (Danish Wikipedia's, seen as a search thumbnail) and one of the door: the eaves, the
ridge and the steps. Left out: roof windows and the smaller doorstep on the west side. The house with a columned
porch gable that several travel sites show under this name is another building of the same museum group.

`along` runs north along the house, `out` runs east, towards the church.
"""


def draw(h):
    s = h.site(0, 55.620125, 8.4785)
    b, part = s.box, h.part
    n0, n1, w, e, c = -16.9, 14.7, -4.9, 8.2, 1.65      # the ends, the sides, the ridge
    k, r0, r1 = 3.05, -13.9, 11.7                       # half the width of the cut at the gables, the ridge's ends

    def slope(pts, low, way):
        return [[s.ring(pts)], 0, 11.5, round(11.5 - low, 2), 'skillion', way, 0]

    p = [slope([(n0, w), (n1, w), (n1, c - k), (r1, c), (r0, c), (n0, c - k)], 7.2, 270),    # the two long slopes
         slope([(n0, e), (n1, e), (n1, c + k), (r1, c), (r0, c), (n0, c + k)], 7.2, 90),
         slope([(n1, c - k), (n1, c + k), (r1, c)], 9.5, 0),                                 # the cut tops of the gables
         slope([(n0, c - k), (n0, c + k), (r0, c)], 9.5, 180),
         part(b(-2.2, 2.6, 8.2, 10.3), 0, 0.4),
         part(b(-1.8, 2.2, 8.2, 9.8), 0.4, 0.8),
         part(b(-1.3, 1.7, 8.2, 9.3), 0.8, 1.2)]
    # Its mark: the long front with its two rows of windows and the door in the middle.
    mark = ['.#########.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####',
            '#####.#####']
    # From the north-east: the front and the gable towards the street.
    return {'o': [b(-16.9, 14.7, -4.9, 8.2)], 'p': p, 'v': 232, 'g': mark}
