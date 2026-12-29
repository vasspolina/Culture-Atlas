"""Muzeul de Arta Cluj-Napoca, Banffy Palace, Piata Unirii 30: four two-storey wings round a square court.

The front wing on the square is the tall one: a steep tiled slope, a step, then a long upper slope to the ridge. A shallow porch with a
columned balcony over three gates stands at the middle of the front under a small lead roof. The rear wing is as deep as the front one;
the two side wings are narrower and lower, and the neighbours stand against the north and south sides.

Plan: OpenStreetMap relation 15427149, which fits the foot of the walls in the 2025 Esri aerial (the roofs there lean about 5 m to the
north-east). The porch is narrower than OpenStreetMap has it: 11.6 m, from the photographs.
Heights: solved from four photographs of the front together (visitcluj.ro two, puterea.ro, clujtourism.ro) with the photographer's eye
at 1.6 m on the street, good to about 0.4 m: top of the front balustrade 11.2, of the porch 11.4, step in the roof 15.2, ridge 20.0.
Estimated: eaves on the court (10.2) and the ridges of the rear and side wings, from the aerial's lean and one view of the court.
Left out: chimneys, dormers, the statues and arms on the front, the gates and the arcades of the court.

`along` runs in from the square (bearing 67.5), `out` runs along the front to the south; 0, 0 is 46.77056111, 23.59083056.
"""


def draw(h):
    s = h.site(67.5, 46.77056111, 23.59083056)
    P, B = h.part, s.box

    def roof(box, eave, top, shape, facing):
        q = P(B(*box), eave, top, round(top - eave, 2), shape)
        q[5] = facing
        return q
    p = [
        # The front wing: walls, balustrade, lower slope, step, upper slope, slope to the court.
        P(B(-41.8, -22.7, -34.2, 13.0), 0, 10.2), P(B(-41.9, -41.3, -34.2, 13.0), 10.2, 11.2),
        roof((-41.3, -38.6, -34.2, 13.0), 10.2, 15.0, 'skillion', 247.5), P(B(-38.6, -32.0, -34.2, 13.0), 10.2, 15.2),
        roof((-38.9, -32.0, -34.2, 13.0), 15.2, 20.0, 'skillion', 247.5),
        roof((-32.0, -22.2, -34.2, 13.0), 10.2, 20.0, 'skillion', 67.5),
        # The porch and its roof.
        P(s.ring([(-41.8, -16.6), (-43.2, -16.2), (-44.6, -14.6), (-44.8, -10.3), (-44.6, -6.0), (-43.2, -4.4), (-41.8, -4.0)]), 0, 11.4),
        roof((-44.2, -39.0, -15.4, -5.2), 11.4, 14.0, 'hipped', 247.5),
        # The rear wing.
        P(B(3.6, 24.0, -34.0, 12.3), 0, 10.2), roof((3.1, 24.5, -34.0, 12.3), 10.2, 18.5, 'gabled', 67.5),
        # The side wings.
        P(B(-22.7, 3.6, -34.0, -24.6), 0, 10.2), roof((-28.5, 9.5, -34.0, -24.1), 10.2, 14.8, 'gabled', 157.5),
        P(B(-22.7, 3.6, 3.1, 12.6), 0, 10.2), roof((-28.5, 9.5, 2.6, 12.6), 10.2, 14.8, 'gabled', 157.5)]
    o = s.ring([(-41.8, -34.2), (-41.8, -16.6), (-43.2, -16.2), (-44.6, -14.6), (-44.8, -10.3), (-44.6, -6.0), (-43.2, -4.4),
                (-41.8, -4.0), (-41.8, 13.0), (24.0, 12.3), (24.0, -34.0)])
    return {'o': [o], 'p': p, 'v': 40,
            'g': ['..#######..',
                  '.#########.',
                  '###########',
                  '...........',
                  '###########',
                  '#.#.....#.#',
                  '###.#.#.###',
                  '###########',
                  '#.#.....#.#',
                  '###.#.#.###',
                  '###.#.#.###']}
