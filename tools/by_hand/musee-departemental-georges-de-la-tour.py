"""Musée départemental Georges de La Tour, place Jeanne-d'Arc, Vic-sur-Seille (Moselle).

A tall plain block under one pitched roof, its gable to the square with the museum's name across it; a glazed strip set a little back
joins it to the bakery next door, and a lower-roofed block stands behind. OpenStreetMap names the building (way 227335819).

Sources: IGN LiDAR HD for the heights, the mapped outline for the walls (the scan lies 0.7 m north of it, otherwise they agree), the
IGN aerial, and photographs with the sign: the gable and both front corners (moselannette.eu, museesgrandest.org, sitlor.fr, tripadvisor).
Measured above the square: eaves 12.2 on the lane and 11.9 on the far side, ridge 15.2, glazed strip 9.0, block behind 12.1 and 12.9.
The eaves agree with the four rows of windows. The roof's long glazed ridge is drawn as part of the slopes.

`along` runs north along the square, `out` east towards it, from the pin, which stands at the building's north edge.
"""


def draw(h):
    s = h.site(344.3, 48.781943, 6.531089)
    L, C, R, N = -13.4, -7.8, -3.7, -1.5      # lane side, ridge, north end of the gable, north wall behind the glazed strip
    B, G, F = -13.7, 4.7, 9.8                 # back, start of the glazed strip, front
    low = 15.2 - (R - C) / (N - C) * 3.3      # the north slope where the gable ends
    p = [h.part(s.ring([(L, B), (C, B), (C, F), (L, 10.2)]), 0, 12.2),
         h.part(s.box(C, N, B, G), 0, 11.9),
         h.part(s.ring([(C, G), (R, G), (R, 9.4), (C, F)]), 0, round(low, 2)),
         s.slope([(L, B), (L, 10.2)], [(C, B), (C, F)], 12.2, 15.2),
         s.slope([(N, B), (N, G)], [(C, B), (C, G)], 11.9, 15.2),
         s.slope([(R, G), (R, 9.4)], [(C, G), (C, F)], round(low, 2), 15.2),
         # glazed strip, then the block behind
         h.part(s.ring([(R, G), (-1.1, G), (-1.1, 8.1), (R, 8.7)]), 0, 9.0),
         h.part(s.ring([(-4.9, -19), (-0.3, -19), (-0.4, B), (-4.9, B)]), 0, 12.1),
         h.part(s.ring([(N, B), (-0.4, B), (-0.5, -10.2), (N, -10.2)]), 0, 12.9)]
    o = [(L, B), (L, 10.2), (R, 9.4), (R, 8.7), (-1.1, 8.1), (-1.1, G), (N, G), (N, -10.2), (-0.5, -10.2), (-0.3, -19), (-4.9, -19), (-4.9, B)]
    return {'o': [s.ring(o)], 'p': p, 'v': 290, 'g': [
        '....#....',
        '..#####..',
        '#########',
        '#.#.#.#.#',
        '#########',
        '#.#.#.#.#',
        '#########',
        '#.#.#.#.#',
        '#.#.#.#.#',
    ]}
