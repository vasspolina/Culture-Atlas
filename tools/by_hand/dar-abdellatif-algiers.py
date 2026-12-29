"""Dar Abdellatif (Villa Abd-el-Tif, Djenane Abd el Tif), Algiers: an Ottoman-era country house on the slope above the
Jardin d'Essai, a residence for painters from 1907 to 1962 and now for artists again.

Sources: the site plan and the photograph of the restorers' model in "Reuse of Djenane Abd el-Tif" (Journal of Islamic
Architecture, ejournal.uin-malang.ac.id), which name the parts: main house, studios, douira, portico, riyad, ateliers;
Flickr photographs of the garden court, the portico, the porch and the roof terrace; Esri's aerial view.
Measured: the plan of the house, studios and portico (aerial view, set to OpenStreetMap's position, good to about 2 m
under the trees); the riyad and the ateliers (OpenStreetMap). No height is published. Estimated from storeys, doors and
the model: arcades 4.6 m, studios 7.4 m, the terrace round the patio 10.6 m, the floor above it 14.2 m, ateliers 7 m.
The ground falls steeply to the north-east; everything stands here on one level.
`along` runs south-east along the slope (bearing 139) from the north corner of the main house; `out` runs uphill, to the
south-west, so the garden court and the portico lie at out < 0.
"""


def draw(h):
    s = h.site(139, h.pin[0] - 32.7 / 111320, h.pin[1] + 13.7 / 89200.0)
    p = []

    def add(a0, a1, o0, o1, lo, hi, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), lo, hi, roof, shape))

    def arches(a0, a1, o, n, top=4.6):                         # an arcade of n arches running along the slope
        w = (a1 - a0) / n
        for i in range(n + 1):
            add(a0 + i * w - 0.25, a0 + i * w + 0.25, o - 0.25, o + 0.25, 0, top - 1.2)
        add(a0 - 0.25, a1 + 0.25, o - 0.25, o + 0.25, top - 1.2, top)

    # the main house: rooms round a patio on the first floor, open to the sky
    A, W = 14.6, 17.6
    a0, a1, o0, o1 = 4.8, 9.4, 7.9, 13.6                       # the patio
    add(a0, a1, o0, o1, 0, 5.0)
    add(0, a0, 0, W, 0, 10.6)
    add(a1, A, 0, W, 0, 10.6)
    add(a0, a1, 0, o0, 0, 10.6)
    add(a0, a1, o1, W, 0, 10.6)
    for q in ((a0 - 0.4, a1 + 0.4, o0 - 0.4, o0), (a0 - 0.4, a1 + 0.4, o1, o1 + 0.4), (a0 - 0.4, a0, o0, o1), (a1, a1 + 0.4, o0, o1)):
        add(*q, 10.6, 11.5)                                    # its parapet
    add(-0.8, 3.0, -0.8, 3.2, 0, 11.2)                         # the two corner bays
    add(11.8, 15.4, -0.8, 3.2, 0, 11.2)
    add(A, 17.6, 8.4, 13.4, 0, 10.6)                           # the bay on the south-east side
    add(0, 4.2, W, 22.6, 0, 10.6)
    add(4.2, A, 14.4, 22.8, 0, 14.2)                           # the floor above, at the back
    # the porch tower, open below on three sides
    for x in (4.7, 8.5):
        add(x, x + 0.9, -4.6, -3.7, 0, 3.6)
        add(x, x + 0.9, -0.9, 0, 0, 3.6)
    add(4.7, 9.4, -4.6, 0, 0, 0.6)
    add(4.7, 9.4, -4.6, 0, 3.6, 11.6, 0.9, 'dome')
    add(-3.4, 0, 6.9, 15.2, 0, 5.2)                            # the low annexe
    add(-17.8, -3.0, 2.0, 8.4, 0, 7.4)                         # the studios
    # the douira, with the arched way into the court
    add(-18.3, -14.8, -13.8, -9.2, 0, 6.4)
    add(-18.3, -14.8, -5.6, 2.0, 0, 6.4)
    add(-18.3, -14.8, -9.2, -5.6, 3.6, 6.4)
    # the portico: arcade, domed pavilion, then the deeper part with its pergola and basin
    add(-14.8, -4.8, -15.2, -14.2, 0, 4.8)
    add(-14.8, -4.8, -14.2, -11.4, 4.4, 4.8)
    arches(-14.6, -5.2, -11.4, 5)
    for x in (-4.8, -1.2):
        add(x, x + 0.7, -15.4, -10.6, 0, 3.4)
    add(-4.8, -0.5, -15.4, -10.6, 3.4, 5.6, 0.5, 'dome')
    add(-0.5, 13.6, -15.2, -14.2, 0, 4.8)
    add(-0.5, 13.6, -14.2, -10.4, 4.4, 4.8)
    arches(0, 13.2, -10.4, 6)
    arches(0, 13.2, -6.2, 6)
    for i in range(7):                                         # the pergola's beams
        add(0.9 + 1.9 * i, 1.1 + 1.9 * i, -10.4, -6.2, 4.4, 4.6)
    # the riyad: two wings round a tank
    add(-41.5, -34.8, -7.6, 1.6, 0, 4.8)
    add(-49.9, -34.8, 1.6, 6.3, 0, 4.8)
    for q in ((-49.9, -41.5, -7.6, -7.0), (-49.9, -49.3, -7.0, 1.6)):
        add(*q, 0, 1.0)
    # the ateliers, a long range with four shallow bays behind
    add(-70.4, -30.2, 11.0, 19.2, 0, 7.0)
    for a in (-66, -57, -48, -39):
        add(a, a + 5, 19.2, 20.2, 0, 6.6)
    court = [(-18.3, -13.8), (-14.8, -15.2), (13.6, -15.2), (13.6, -0.8), (15.4, -0.8), (15.4, 8.4), (17.6, 8.4), (17.6, 13.4), (A, 13.4), (A, 22.8), (0, 22.8), (0, 15.2), (-3.4, 15.2), (-3.4, 8.4), (-18.3, 8.4)]
    riyad = [(-49.9, -7.6), (-34.8, -7.6), (-34.8, 6.3), (-49.9, 6.3)]
    mark = ['..#######..',
            '..#.....#..',
            '###########',
            '#.#..#..#.#',
            '#...###...#',
            '#.#.#.#.#.#',
            '#...###...#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [s.ring(court), s.ring(riyad), s.box(-70.4, -30.2, 11.0, 20.2)], 'p': p, 'v': 225, 'g': mark}
