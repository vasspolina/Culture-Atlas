"""Tampere Art Museum, Puutarhakatu 34: a square two-storey brick block, once the crown's granary, with a low hipped roof and a square glazed
lantern in the middle of it. The new museum planned in the park beside it is not drawn.

Measured: every height and the edges of both roofs, from the National Land Survey's open laser scan of 2023, above the foot of the entrance
steps (105.9 m above sea): eaves 8.5 m, the roof meeting the lantern at about 11, lantern eaves 13.2, top 14.7, landing at the door 1.0.
The plan is OpenStreetMap's, which agrees with the scan to about half a metre.
Estimated: the size of the stone doorway and of the steps, from photographs; the lantern's wall under its eaves.
Left out: the finial, lamps, banners and the sculpture on the lawn.

`along` runs east-north-east with the entrance front (bearing 77.1), `out` south-south-east, towards the Puutarhakatu.
"""
B = 77.1


def draw(h):
    s = h.site(B, 61.498593, 23.743753)      # middle of the block
    p = []

    def sq(r):
        return s.box(-r, r, -r, r)
    p.append(h.part(sq(10.9), 0, 8))
    p.append(h.part(sq(11.4), 8, 13, 4.5, 'pyramidal'))
    p.append(h.part(sq(4.5), 10, 12.9))
    p.append(h.part(sq(4.95), 12.9, 14.7, 1.5, 'pyramidal'))
    # stone doorway, landing and steps
    p.append(h.part(s.box(-1.7, 1.7, 10.9, 11.2), 1, 5.1))
    p.append(h.part(s.box(-2.6, 2.6, 10.9, 13.1), 0, 1))
    for i in range(4):
        p.append(h.part(s.box(-2.6, 2.6, 13.1 + i * .4, 13.5 + i * .4), 0, round(.8 - i * .2, 1)))
    o = [(-10.9, -10.9), (10.9, -10.9), (10.9, 10.9), (2.6, 10.9), (2.6, 14.7), (-2.6, 14.7), (-2.6, 10.9), (-10.9, 10.9)]
    return {'o': [s.ring(o)], 'p': p, 'v': 322,
            'g': ['...#####...',
                  '...#.#.#...',
                  '.#########.',
                  '###########',
                  '#.#.....#.#',
                  '#.........#',
                  '#.#.###.#.#',
                  '#...#.#...#',
                  '#####.#####']}
