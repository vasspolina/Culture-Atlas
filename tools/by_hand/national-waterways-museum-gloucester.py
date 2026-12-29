"""National Waterways Museum Gloucester, in Llanthony Warehouse, Gloucester Docks: warehouse of 1873 by Capel N. Tripp (listing entry).

A six-storey brick warehouse under two gables side by side, with gabled hoist housings on the eaves of its long sides and two short roofs
across the valley between the ridges, a dark glazed entrance box in front of the end gable and a low brick range with its own gable
along the quay.

Seen: four photographs (British Listed Buildings: the end gable, the quay side, the view across the dock; Nissen Richards Studio: the
end gable with the entrance box), satellite picture. The plan is OpenStreetMap's. Measured on the Environment Agency's open 1 m lidar,
above the paving at the entrance (11.25 m above sea): ridges 20.8 m, eaves 17.3, hoist housings 19.5, roofs across the valley 20.5,
entrance box 6.6 and its depth of 4 m (the map has 2), low range 5 at the ridge. The place of the housings and of the roofs across the
valley is the lidar's too. Estimated: how far down the wall the housings reach. Left out: cranes, boats, chimneys, the weather vane.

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

    p = [roof(b(-24.4, 12.7, -9.4, 1.8), 0, 17.3, 20.8, 206), roof(b(-24.4, 12.7, 1.8, 13), 0, 17.3, 20.8, 206),
         roof(b(12.7, 29.5, -9.4, -3.7), 0, 3.5, 5, 206), P(b(12.7, 16.7, .8, 11.7), 0, 6.6)]
    for a in (-13.8, .6):                                 # hoist housings
        p += [roof(b(a - 1.8, a + 1.8, -10.6, -5.6), 15.5, 18, 19.5, 116), roof(b(a - 1.8, a + 1.8, 9.2, 14.2), 15.5, 18, 19.5, 116)]
    for a in (-19.6, 6.8):                                # roofs across the valley
        p.append(roof(b(a - 2, a + 2, -3.8, 7.4), 17.3, 19, 20.5, 116))
    o = [(-24.4, -9.4), (29.5, -9.4), (29.5, -3.7), (12.7, -3.7), (12.7, .8), (16.7, .8), (16.7, 11.7), (12.7, 11.7), (12.7, 13), (-24.4, 13)]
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
