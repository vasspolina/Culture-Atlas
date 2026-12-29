"""Musée Ingres Bourdelle, Montauban: the former bishops' palace at the head of the old bridge over the Tarn.

A brick palace round three sides of a court, closed to the town by a gateway. On the river front two square towers carry
tall steep roofs, each with a small turret at its outer corner; toward the town the two wings end in taller pavilions.
Sources: OpenStreetMap's outline; the IGN's lidar surface, terrain and orthophoto; photographs from the bridge, the town
side and the court (Wikimedia Commons, through French Wikipedia) and from the air (montauban-tourisme.com).
Measured (lidar, above the street and court at about 93.5 m): wings 14.2 m at the eaves and 16.3 m at the ridge, pavilions
17.8 and 19.5 m, river range 14.5 and 19.5 m, gateway 9.6 m, its walls 5.8 m, bell 21.2 m.
Estimated: the towers, whose roofs the lidar missed: eaves 17.6 m, tips 29 m, turrets 22.3 m, scaled in the bridge photograph
from the river range. The ground falls some 12 m to the river road; the map is flat, so the storey below is not drawn.
`along` runs down the river front from the bridge; `out` runs toward the river, and the town side is at out = -37.5.
"""


def draw(h):
    import math
    s = h.site(160.4, 44.016944 + 6 / 111320, 1.351667 - 24 / (math.cos(math.radians(44.016944)) * 111320))
    part, box = h.part, s.box
    p = []

    def block(a0, a1, o0, o1, eave, top, shape='hipped', over=0.5):
        p.append(part(box(a0, a1, o0, o1), 0, eave))
        p.append(part(box(a0 - over, a1 + over, o0 - over, o1 + over), eave - 0.4, top, top - eave, shape))
    # The two wings, and the taller pavilions that end them on the town side.
    block(0, 11.2, -26, -11, 14.2, 16.3, 'gabled')
    block(27, 38.3, -26, -11, 14.2, 16.2, 'gabled')
    block(-1.0, 11.2, -37.6, -26, 17.8, 19.4)
    block(27, 39.7, -37.4, -25.6, 17.8, 19.7)
    p.append(part(box(4.6, 5.8, -31.6, -30.6), 18, 21.2))
    p.append(part(box(33, 34.2, -29.8, -28.8), 18, 21.4))
    # The gateway between them: rounded pediment over the arch, low curved walls on both sides.
    p.append(part(box(11.2, 27, -36, -26.4), 0, 5.8))
    p.append(part(box(15.4, 22.8, -36.8, -26.4), 0, 7.0))
    p.append(part(box(15.4, 22.8, -36.8, -33), 7.0, 8.2))
    p.append(part(box(16.4, 21.8, -36.8, -33), 8.2, 9.0))
    p.append(part(box(17.6, 20.6, -36.8, -33), 9.0, 9.6))
    # The river range, with its clock gable and bell on the court and a dormer on the river.
    block(11, 28.2, -12.4, 1.4, 14.5, 19.5)
    p.append(part(box(17.0, 21.0, -12.9, -9.4), 0, 17.0))
    p.append(part(box(17.9, 20.1, -12.7, -10), 17.0, 19.0))
    p.append(part(box(18.5, 19.5, -11.9, -10.9), 19.0, 21.2))
    p.append(part(box(17.5, 19.5, -1.5, 2.2), 0, 17.4, 1.0, 'round'))
    # The two great towers, their dormers and chimneys.
    for a0, a1, dormers in ((0, 11, (5.6,)), (28.2, 38.4, (33.0,))):
        block(a0, a1, -11.6, 1.8, 17.6, 29.0, over=0.6)
        for a in dormers:
            p.append(part(box(a - 1.1, a + 1.1, -0.6, 1.9), 17.6, 20.8, 0.9, 'round'))
        for a in (a0 + 5.4 - 0.7, a0 + 5.4 + 0.7):
            p.append(part(box(a - 0.12, a + 0.12, -5.0, -4.7), 27.6, 31.0))
    p.append(part(box(-0.1, 2.3, -6.2, -4.0), 17.6, 20.8, 0.9, 'round'))
    p.append(part(box(29.4, 31.0, -11.6, -9.6), 17.6, 24.2))
    p.append(part(box(35.4, 37.0, -11.6, -9.6), 17.6, 24.2))
    p.append(part(box(27.8, 29.4, -4.8, -2.8), 14.5, 23.0))
    # The turrets on their outer corners.
    for a0, a1, o0, o1 in ((-1.6, 2.2, -0.6, 3.2), (36.6, 40.3, -2.7, 1.5)):
        block(a0, a1, o0, o1, 17.6, 22.6, 'pyramidal', 0.4)
        c, d = (a0 + a1) / 2, (o0 + o1) / 2
        p.append(part(box(c - 0.12, c + 0.12, d - 0.12, d + 0.12), 22, 24.0))
    o = [(-1.0, -37.6), (11.2, -37.6), (11.2, -36), (15.4, -36.8), (22.8, -36.8), (27, -36), (27, -37.4), (39.7, -37.4), (39.7, -25.6), (38.3, -25.6),
         (38.3, -2.7), (40.3, -2.7), (40.3, 1.5), (28.2, 1.8), (2.2, 1.8), (2.2, 3.2), (-1.6, 3.2), (-1.6, -0.6), (0, -0.6), (0, -26), (-1.0, -26)]
    court = [(11.2, -26.4), (27, -26.4), (27, -12.4), (11.2, -12.4)]
    mark = ['..#.....#..',
            '..#.....#..',
            '.###...###.',
            '.###...###.',
            '.###...###.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # From the old bridge, as in the best-known photograph: the river front, turned to show the north side.
    return {'o': [s.ring(o), s.ring(court)], 'p': p, 'v': 95, 'g': mark}
