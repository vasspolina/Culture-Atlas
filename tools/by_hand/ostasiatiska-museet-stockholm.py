"""Ostasiatiska museet, the Museum of Far Eastern Antiquities, in Tyghuset, the old arsenal on Skeppsholmen, Stockholm.

One narrow yellow house 194 m long and 11.3 m deep. It was built from 1663 as a rope walk for the navy, rebuilt as stables
by Nicodemus Tessin the Younger and later as an arsenal. A storey was added in 1855, and another in 1916 over the northern
part, which the museum has used since 1963: that part, 81 m long, stands a storey above the rest. A plain front with
small windows, a low gabled roof with a row of little triangular dormers and two square ventilators.

Sources: OpenStreetMap way 24968447 and its parts (plan and the step); Flickr photographs 14182418359 (the north gable),
4157093406 and 17323997075 (the museum's front), 51802870714 and 3025207995 (from across the water), 53471319729 (the
step); an aerial view (Esri World Imagery). History: Wikipedia, Tyghuset.
Changed from OpenStreetMap: its heights (ridges at 22.5 and 18 m) are too great. The gable, scaled by its mapped width,
is 14 m to the eaves and 2.7 m more to the ridge; the lower part is one storey (3.2 m) less, an estimate. Estimated:
the places of the ventilators and dormers. The southern part, which holds other users, is drawn plain.

`along` runs southeast down the house (bearing 141.9), `out` runs southwest towards the museum's yard and the water.
"""


def draw(h):
    D = 141.9
    s = h.site(D, 59.327, 18.08245)
    part, b = h.part, s.box
    N, M, S, O0, O1 = -83.7, -2.4, 110.4, 2.1, 13.4      # north gable, step, south gable, back, front
    p = [part(b(N, M, O0, O1), 0, 16.7, 2.7, 'gabled'), part(b(M, S, O0, O1), 0, 13.5, 2.7, 'gabled')]
    mid = (O0 + O1) / 2
    # The two ventilators on the ridge, each under a small cap.
    for a in (N + 33, N + 41):
        p.append(part(b(a - 1.0, a + 1.0, mid - 0.2, mid + 1.8), 15.2, 17.5))
        p.append(part(b(a - 1.35, a + 1.35, mid - 0.55, mid + 2.15), 17.5, 17.9, 0.4, 'pyramidal'))
    # The dormers on the front slope.
    for a in (N + 6, N + 15, N + 24, N + 49, N + 58, N + 67, N + 76):
        q = part(b(a - 0.9, a + 0.9, mid + 1.6, mid + 4.0), 14.7, 15.9, 0.9, 'gabled')
        q[5] = D
        p.append(q)
    # The plinth terrace with the steps before the museum's door.
    p.append(part(b(N + 24, N + 36, O1, O1 + 2.6), 0, 0.9))
    outline = b(N, S, O0, O1)
    # Its mark: the north gable with its lunette, and the long front with its rows of small windows.
    mark = ['..#........',
            '.###.#.#...',
            '###########',
            '#.#########',
            '###.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # From across the water to the west, the gable at the left end.
    return {'o': [outline], 'p': p, 'v': 85, 'g': mark}
