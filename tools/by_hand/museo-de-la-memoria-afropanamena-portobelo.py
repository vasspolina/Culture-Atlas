"""Real Aduana, Portobelo: the Spanish customs house of the 1630s, restored as the Museo de la Memoria Afropanameña
(opened 21 June 2023, La Prensa).

One long two-storey block under a single gabled tile roof, a stone gable at each end. To the bay, on the north, a timber
loggia on two floors between two solid end blocks; to the town square, on the south, an open arcade under the upper
floor; at the west end a walled yard.

The outline is OpenStreetMap's (54 x 21 m), which includes the yard; the place of the west gable, 12.7 m in, is read from
Esri World Imagery (coarse here, about 0.5 m a pixel). Heights are estimates, none is published: scaled from
photographs of the bay side against the 41 m length (eaves about 9 m, ridge 13.8 m, yard wall 4.3 m). The number of
posts and arches is approximate. The photographs seen were taken before the restoration.

`along` runs with the long side, a little north of east (73 degrees); `out` runs south to the square.
"""


def draw(h):
    s = h.site(73)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    w, e, n, t = -14.4, 27.1, -10.4, 10.4             # west and east gables, bay side, town side
    b0, b1 = w + 6.5, e - 8.0                         # where the end blocks stop
    # The end blocks, full height, with the thin course between the floors.
    for a0, a1 in ((w, b0), (b1, e)):
        box(a0, a1, n, t, 0, 8.7)
        box(a0 - (0.2 if a0 == w else 0), a1 + (0.2 if a1 == e else 0), n - 0.2, t + 0.2, 4.7, 5.0)
    # The middle: set back behind the loggia and the arcade below, out to the street above the arcade.
    box(b0, b1, n + 4.0, t - 4.0, 0, 8.7)
    box(b0, b1, t - 4.0, t, 4.1, 8.7)
    # The arcade's piers.
    k = 10
    for i in range(1, k):
        a = b0 + (b1 - b0) * i / k
        box(a - 0.35, a + 0.35, t - 0.7, t, 0, 4.1)
    # The loggia: its floor and rail, and the posts from the ground to the eaves.
    box(b0, b1, n + 0.1, n + 4.0, 4.6, 4.9)
    box(b0, b1, n + 0.1, n + 0.25, 4.9, 5.9)
    k = 9
    for i in range(1, k):
        a = b0 + (b1 - b0) * i / k
        box(a - 0.15, a + 0.15, n + 0.1, n + 0.4, 0, 8.7)
    # The roof: one tiled gable over all, past the walls by most of a metre.
    box(w - 0.5, e + 0.5, n - 0.9, t + 0.9, 8.7, 13.8, 4.9, 'gabled')
    # The yard at the west end: walls round open ground.
    y0 = -27.0
    box(y0, w, n, n + 0.6, 0, 4.3)
    box(y0, w, t - 0.6, t, 0, 4.3)
    box(y0, y0 + 0.6, n + 0.6, t - 0.6, 0, 4.3)
    # Its mark: the bay side, the big roof over the loggia between two blocks.
    mark = ['.#########.',
            '###########',
            '###########',
            '##.......##',
            '##.#.#.#.##',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##']
    # From the bay, off the north-east corner: the camera looks south-south-west.
    return {'o': [s.box(y0, e, n, t)], 'p': p, 'v': 190, 'g': mark}
