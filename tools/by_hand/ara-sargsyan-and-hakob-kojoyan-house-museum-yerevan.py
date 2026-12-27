"""Ara Sargsyan and Hakob Kojoyan House-Museum, 70 Pushkin Street, Yerevan (Varazdat Arevshatyan, 1935, by the city's
tourist office): a plain two-storey house on a high basement, a studio floor with tall windows raising its south-east half.

The outline is OpenStreetMap's (25 by 14 m), which Esri's satellite picture confirms; the roof's ridge, hips and step are
read from that picture. The heights are estimates from two Wikimedia Commons photographs (the north-west corner by the
gate, and the yard side), scaled on a car: eaves about 8.8 m on the lower half and 9.9 m on the higher. The south-east end
was not seen from the ground. The yard's walls and gate are left out: their line could not be placed.
`along` runs 134 degrees, down the length of the house (north-west to south-east); `out` runs 224 degrees, to the yard.
"""


def draw(h):
    s = h.site(134, 40.186019444, 44.508672222)
    part, box = h.part, s.box
    a0, a1, st = -15.2, 9.8, -1.9
    n, y = -10.3, 3.6
    m = (n + y) / 2
    lo, hi, rise = 8.8, 9.9, 2.4
    p = [part(box(a0, a1, y, y + .15), 0, 1.5),          # basement on the yard
         part(box(a0, st, n + 1.4, y), 0, lo),                       # the lower half
         part(box(a0, -11.6, n, n + 1.4), 0, lo),                    # its back wall, with a tall slot of balconies
         part(box(-9.6, st, n, n + 1.4), 0, lo),
         part(box(-11.6, -9.6, n, n + 1.4), 2.7, 2.9),
         part(box(-11.6, -9.6, n, n + 1.4), 5.9, 6.1),
         part(box(st, a1, n, y), 0, hi - .5),                        # the higher half and its cornice
         part(box(st, a1 + .3, n - .3, y + .3), hi - .5, hi)]
    for z in (2.9, 6.1):
        p.append(part(box(-11.6, -9.6, n, n + .1), z, z + .9))       # balcony railings

    def lean(pts, base, way):
        q = part(s.ring(pts), base, base + rise, rise, 'skillion')
        q[5] = way
        p.append(q)

    e = .4
    k0, k1 = a0 + 6.6, a1 - 4.5        # where the hips meet the ridge
    lean([(a0 - e, y + e), (st, y + e), (st, m), (k0, m)], lo, 224)
    lean([(a0 - e, n - e), (st, n - e), (st, m), (k0, m)], lo, 44)
    lean([(a0 - e, y + e), (a0 - e, n - e), (k0, m)], lo, 314)
    lean([(st, y + e), (a1 + e, y + e), (k1, m), (st, m)], hi, 224)
    lean([(st, n - e), (a1 + e, n - e), (k1, m), (st, m)], hi, 44)
    lean([(a1 + e, y + e), (a1 + e, n - e), (k1, m)], hi, 134)
    # The long house with its raised studio half.
    mark = ['.....#####.',
            '.##########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [box(a0, a1, n, y)], 'p': p, 'v': 95, 'g': mark}
