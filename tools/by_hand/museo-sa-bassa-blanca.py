"""Museo Sa Bassa Blanca, Alcudia: the white fort-like house by Hassan Fathy, 1978 (Wikipedia, read in a search result),
round a garden court.

A long two-storey wing with a high parapet closes the north side, with a taller tower and turret at its east end. Low wings with roof
terraces close the west and south sides, the south one an arcade to the garden; a block with a white dome stands at the south-east
corner. Tiled outbuildings lean on the north-west corner.

Sources: aerial and court photographs and a drawn section on the museum's site (msbb.org), more aerials from tourism and press sites;
IGN's aerial photograph and lidar heights; the Catastro's outlines.
Measured by lidar, to about a metre: long wing 8 m with its parapet about 9 m, tower 11.5 m, turret 13 m, low wings 4.6 to 5 m, block
with the dome 7.6 m, tiled pavilion 8.5 m, outbuildings 3 to 4 m. The plan is the Catastro's.
Estimated: the dome (2.4 m above its roof), the parapets, the arcade's piers, the stair to the tower.
Left out: the toothed edge of the parapets, small domes, and the galleries sunk in the park, which hardly show above ground.

Frame: h.site(73) at the pin: `along` runs east-north-east with the long wing, `out` south-south-east across the court, in metres.
"""


def draw(h):
    s = h.site(73, 39.843028, 3.178528)
    P, b, r = h.part, s.box, s.ring

    def rim(a0, a1, o0, o1, z0, z1, t=.5):               # parapet round a flat roof
        return [P(b(a0, a1, o0, o0 + t), z0, z1), P(b(a0, a1, o1 - t, o1), z0, z1),
                P(b(a0, a0 + t, o0 + t, o1 - t), z0, z1), P(b(a1 - t, a1, o0 + t, o1 - t), z0, z1)]

    p = [P(b(-2.3, 28.2, -5.9, 2.6), 0, 8)] + rim(-2.3, 28.2, -5.9, 2.6, 8, 9.1)            # long wing
    p += [P(b(28.2, 38.6, -7, 5.6), 0, 10.7)] + rim(28.2, 38.6, -7, 5.6, 10.7, 11.7)        # tower
    p += [P(b(28.7, 34.3, .2, 5.6), 10.7, 13.2),                                            # turret
          P(b(38.6, 40.2, -1.7, 5.8), 0, 4.7),
          P(b(3, 22.7, 2.6, 4.1), 0, 4.6),                                                  # terrace along the court
          # west wing
          P(r([(-4, 2.6), (4.2, 2.6), (4.4, 20.8), (8.7, 20.8), (8.7, 26.3), (-1.6, 26.5), (-2.8, 25), (-3, 9.8), (-4, 9.8)]), 0, 4.7),
          P(b(-2.8, 2, 14.4, 19.1), 4.7, 8.5, 1.5, 'pyramidal'),
          # east wing and the stair to the tower
          P(b(30.1, 38, 5.6, 16.7), 0, 4.8), P(b(38, 41, 11.3, 14.5), 0, 4.8),
          [[b(30.1, 31.7, 5.6, 11)], 4.8, 7.8, 3, 'skillion', 163, 0],
          # block with the dome
          P(b(26.4, 32.8, 22, 28.3), 0, 7), P(b(31.9, 42, 16.7, 28.3), 0, 7.6),
          P(s.circle(35.7, 22.6, 2.7, 24), 7.6, 10, 2.4, 'dome'),
          # south arcade
          P(b(8.7, 26.4, 24.5, 28.3), 4, 4.8), P(b(8.7, 26.4, 27.7, 28.3), 0, 4), P(b(5, 8.7, 26.3, 28.4), 0, 4.8)]
    p += [P(b(a, a + .8, 24.5, 25.2), 0, 4) for a in (8.7 + 3.38 * i for i in range(6))]
    # tiled outbuildings
    p += [P(r([(-13.3, -17.6), (-8.4, -17.7), (-8, -5), (-10.5, -4.5), (-13.7, -10.2)]), 0, 3.2),
          P(r([(-10.7, -4.8), (-2.3, -5.3), (-2.3, .3), (-9.3, .4)]), 0, 4.2, 1.2, 'gabled'),
          P(r([(-10.1, -31.4), (-1.6, -28.2), (-3.7, -20.8), (-11.6, -23.8)]), 0, 4, 1.3, 'hipped'),
          P(r([(-1.6, -28.2), (9.2, -24), (6.9, -16.6), (-3.7, -20.6)]), 0, 4.2, 1.4, 'hipped'),
          P(r([(8.4, -20.4), (15.6, -18.1), (14.8, -14.6), (7.2, -16.7)]), 0, 3.4, .9, 'gabled')]
    o1 = [(-9.3, .4), (-10.5, -4.5), (-13.7, -10.2), (-13.3, -17.6), (-8.4, -17.7), (-8, -5), (28.2, -5.9), (28.2, -7), (38.6, -7), (38.6, -1.7),
          (40.2, -1.7), (40.2, 5.8), (38, 5.8), (38, 11.3), (41, 11.3), (41, 14.5), (42, 16.7), (42, 28.3), (5, 28.4), (5, 26.3), (-1.6, 26.5),
          (-2.8, 25), (-3, 9.8), (-4, 9.8), (-4, .3)]
    o2 = [(-10.1, -31.4), (9.2, -24), (8.4, -20.4), (15.6, -18.1), (14.8, -14.6), (6.9, -16.6), (-11.6, -23.8)]
    return {'o': [r(o1), r(o2)], 'p': p, 'v': 175, 'g': [
        '.##........',
        '####.......',
        '####.......',
        '####.#.#.#.',
        '###########',
        '#.##.#.#.##',
        '####.#.#.##',
        '###########',
        '#####.#.#.#',
        '#####.#####',
        '#####.#####']}
