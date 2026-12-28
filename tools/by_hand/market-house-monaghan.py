"""The Market House, Monaghan: a small neoclassical market hall of 1792 standing free in Market Square, now a venue and gallery.

One storey, five bays long, a pitched slate roof with a pedimented gable at each end, and on each long side a three-bay centre
that steps forward under a pediment of its own, its roof running into the main one (Buildings of Ireland, reg. no. 41303099).
Plan: OpenStreetMap's outline, 20 m by 10 m. Estimated: eaves 6.2 m and ridge 8.8 m, between the proportions of a straight-on
photograph of the gable and the length of the building's shadow on a dated aerial (Esri, 21 April 2024); the width of the centre
(8.8 m) and its step forward (0.6 m), from the same aerial and photographs of both sides. Left out: carving, copings, flower boxes.
`along` runs with the long side (bearing 32), `out` to its right, from 54.24752 N, 6.97227 W.
"""


def draw(h):
    s = h.site(32, 54.24752, -6.97227)
    body = s.box(-8.4, 11.6, -5, 3.9)
    centre = s.box(-2.8, 6, -5.6, 4.5)
    p = [h.part(body, 0, 8.8, 2.6, 'gabled'), h.part(centre, 0, 8.5, 2.3, 'gabled')]
    o = [(-8.4, -5), (-2.8, -5), (-2.8, -5.6), (6, -5.6), (6, -5), (11.6, -5), (11.6, 3.9), (6, 3.9), (6, 4.5), (-2.8, 4.5), (-2.8, 3.9), (-8.4, 3.9)]
    # The long side: three arches under the middle pediment.
    mark = ['.....#.....',
            '...#####...',
            '###########',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###']
    return {'o': [s.ring(o)], 'p': p, 'v': 325, 'g': mark}
