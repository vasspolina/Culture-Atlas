"""MuTRA, the Historical Gallery of Transylvania, Florești near Cluj (UNITH2B, Hildegard Brandl and Anca Brandiburg;
opened 30 August 2026).

Two brick boxes on one long base set into a hillside: the exhibition hall, almost without windows, and the block of
laboratories; a terrace on columns runs along the valley side, and a bridge joins the terrace to the road above.

Measured from the architects' two plans and west elevation, with their scale bar (awards.share-architects.com): the base is
82 by 39 m, the hall 34 by 39, the laboratories 25 by 30. The elevation's own bar disagrees with the plans, so its heights
were scaled by the laboratories' width: base 3.1 m, terrace 8.8, hall 13.8, laboratories 16.1, all from the valley side.
The plans' north arrow gives the bearing; laid so that their middle is the pin, their roads fall on OpenStreetMap's.
OpenStreetMap's own outline is a plain 76 by 39 m rectangle about six degrees off. The aerial image predates the building.
Checked against the architects' aerial photograph of the site and a press photograph of the opening (actualdecluj.ro).
The ground rises to the road, so on the hill side the base is really buried; it is drawn on level ground. The bridge's
thickness and the depth of the roof parapets are estimates.

`along` runs south-east with the long side and `out` south-west, to the hill, from the middle of the base.
"""


def draw(h):
    s = h.site(124.4)
    part = h.part
    b = s.box

    def walls(a0, a1, o0, o1, z0, z1, t):  # a parapet round a flat roof
        return [[b(a0, a1, o0, o1), b(a0 + t, a1 - t, o0 + t, o1 - t)[::-1]], z0, z1, 0, '', None, 0]

    p = []
    p.append(part(b(-41.3, 41.3, -19.8, 19.4), 0, 3.1))
    # The exhibition hall.
    p.append(part(b(7.1, 41.3, -19.8, 19.4), 3.1, 13))
    p.append(walls(7.1, 41.3, -19.8, 19.4, 13, 13.8, .6))
    # The laboratories: the ground floor's wall stands back under the leaning brick piers, and the parapet is deep.
    p.append(part(b(-26.6, -2.6, -9.7, 19), 3.1, 7))
    p.append(part(b(-27, -2.2, -10.1, 19.4), 7, 14))
    p.append(walls(-27, -2.2, -10.1, 19.4, 14, 16.1, .6))
    # The entrance hall between them, its skylight, and the bridge to the road.
    p.append(part(b(-2.2, 7.1, -10.1, 19.4), 3.1, 8.2))
    p.append(part(b(.4, 7.1, -1.7, 11.4), 8.2, 9.4))
    p.append(part(b(-2.2, 7.1, 19.4, 36.6), 6.7, 8.2))
    p.append(part(b(12.6, 15, 31.3, 35.4), 0, 11.5))
    # The terrace on its columns.
    p.append(part(b(-41.3, 7.1, -19.8, -10.1), 6.7, 8.8))
    for i in range(10):
        a = -41.3 + i * 4.86
        p.append(part(b(a, a + .7, -19.8, -18.8), 3.1, 6.7))
    for i in range(3):
        a = -41.3 + i * 4.86
        p.append(part(b(a, a + .7, -11.1, -10.1), 3.1, 6.7))
    outline = b(-41.3, 41.3, -19.8, 19.4)
    # The laboratories' front: blank brick over two rows of narrow windows, the terrace to the left.
    mark = ['..#########',
            '..#########',
            '..#########',
            '..#########',
            '..#.#.#.#.#',
            '###.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 165, 'g': mark}
