"""Maison Bonaparte, Ajaccio: Napoleon's birthplace, a plain old-town house on the little place Letizia.

Outline: OpenStreetMap (from the French cadastre), which carries the museum's name; the pin lies about 25 m west of it.
Heights: measured on the IGN LiDAR HD height model: the tall house 13.2 m to the eaves on the square and 15.4 m at the
ridge, its north-east part a separate shallow slope from 13.5 to 14.7 m; behind it, along the lane, the low gallery wing
7.5 to 9.1 m; the raised terrace in the corner between them 3.1 m. Photographs seen: the front on the square and the
wall with the door (Flickr), and IGN and Esri views from above. Estimated: where one roof slope stops and the next
begins, to about a metre. `along` runs south-east from the square, into the block; `out` runs south-west, to the lane.
"""


def draw(h):
    s = h.site(140.65, 41.918009, 8.738471)
    part = h.part

    def slope(ring, base, top, roof, down):
        return [[ring], base, top, roof, 'skillion', down, 0]
    outline = s.ring([(0, 0), (28.7, 0), (29, -6), (24.2, -6.2), (24.4, -10.9), (14.6, -11.4), (14.3, -15), (5.7, -15.3),
                      (5.8, -16.8), (-1.3, -16.7)])
    p = [
        # the house on the square: hipped over the south-west part, a shallow slope up from the square over the rest
        part(s.ring([(0, 0), (11.2, 0), (11.2, -12), (-1, -12)]), 0, 15.4, 2.2, 'hipped'),
        slope(s.ring([(-1, -12), (11.2, -12), (11.2, -15.1), (5.7, -15.3), (5.8, -16.8), (-1.3, -16.7)]), 0, 14.7, 1.2, 320.65),
        part(s.box(5, 6.2, -9.6, -8), 13, 16.3),
        # the gallery wing along the lane, falling to it
        slope(s.ring([(11.2, 0), (28.7, 0), (29, -6), (24.2, -6.4), (11.2, -6.6)]), 0, 9.1, 1.6, 230.65),
        # the terrace behind, and the passage on its far side
        part(s.ring([(11.2, -6.6), (24.2, -6.4), (24.4, -10.4), (11.2, -10.4)]), 0, 3.1),
        part(s.ring([(11.2, -10.4), (24.4, -10.4), (24.4, -11), (14.6, -11.8), (11.2, -11.8)]), 0, 5.7),
    ]
    mark = ['.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.###.###.#',
            '#####.#####']
    # Seen from the place Letizia, looking south-east at the front.
    return {'o': [outline], 'p': p, 'v': 141, 'g': mark}
