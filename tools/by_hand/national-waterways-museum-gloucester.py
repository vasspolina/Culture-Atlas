"""National Waterways Museum Gloucester, in Llanthony Warehouse, Gloucester Docks: warehouse of 1873 by Capel N. Tripp (listing entry).

A six-storey brick warehouse under two gables side by side, with gabled hoist housings on the eaves of its long sides, a dark glazed entrance
box in front of the end gable and a low brick range with its own gable along the quay.

Seen: four photographs (British Listed Buildings: the end gable, the quay side, the view across the dock; Nissen Richards Studio: the
end gable with the entrance box), satellite picture. The plan is OpenStreetMap's. The heights are measured on the straight-on photograph
of the end gable, whose width (22.4 m) is known from the map: ridges about 21.5 m, eaves 17.5, entrance box 7.5, low range 5.3 at the ridge. The
lidar service refused more requests, so these could be out by a metre. Estimated: the size of the hoist housings and
of the box. Left out: cranes, boats, the weather vane.

Frame: h.site(116) at 51.861846, -2.252648: `along` runs east-south-east from the dock basin to the yard, `out` south-south-west away from the
quay, in metres.
"""


def draw(h):
    s = h.site(116, 51.861846, -2.252648)
    P, b = h.part, s.box

    def roof(ring, base, eaves, ridge, down):
        q = P(ring, base, ridge, round(ridge - eaves, 2), 'gabled')
        q[5] = down                                       # 206: ridge runs with `along`; 116: with `out`
        return q

    p = [roof(b(-24.4, 12.7, -9.4, 1.8), 0, 17.5, 21.5, 206), roof(b(-24.4, 12.7, 1.8, 13), 0, 17.5, 21.5, 206),
         roof(b(12.7, 29.5, -9.4, -3.7), 0, 3.3, 5.3, 206), P(b(12.7, 15, .8, 11.7), 0, 7.5)]
    for a in (-9.5, 5.5):
        p += [roof(b(a - 1.8, a + 1.8, -10.2, -5.4), 16.4, 18.6, 20.2, 116), roof(b(a - 1.8, a + 1.8, 9, 13.8), 16.4, 18.6, 20.2, 116)]
    o = [(-24.4, -9.4), (29.5, -9.4), (29.5, -3.7), (12.7, -3.7), (12.7, .8), (15, .8), (15, 11.7), (12.7, 11.7), (12.7, 13), (-24.4, 13)]
    return {'o': [s.ring(o)], 'p': p, 'v': 278, 'g': [
        '..#.....#..',
        '.###...###.',
        '#####.#####',
        '###########',
        '##.#.#.#.##',
        '###########',
        '##.#.#.#.##',
        '###########',
        '##.#.#.#.##',
        '######...##',
        '######...##']}
