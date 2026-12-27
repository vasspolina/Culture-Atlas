"""Kaliningrad Regional Museum of History and Arts, the former Stadthalle of Königsberg, Klinicheskaya 21, Kaliningrad.

A white hall building under tall red roofs: a long main block with lower, narrower ends and front bays, a round stair
turret in the angle, and a lower wing towards the street with the entrance under a balustraded terrace. From two
photographs (forecourt, park side) and a satellite picture.

Measured on the satellite picture, corrected for its lean and laid on OpenStreetMap: the plans. OpenStreetMap's own
outline follows the roofs and lies about 4 m to the north. Estimated from the photographs, against the end block's
width (about 16 m): the heights (main eaves 15.5 m, ridge 22.5 m, wing eaves 11 m, wing ridge 15 m). The far
north-west end and the back are known only from above.

`along` runs down the main block to its south-east end, on the forecourt; `out` goes towards the street (south-west).
"""


def draw(h):
    s = h.site(128.6, 54.71380, 20.51825)
    part = h.part
    p = []

    def block(a0, a1, o0, o1, eave, top, kink=2.0):
        """Walls, eaves, the steep foot of the roof, and the hipped roof on it."""
        p.append(part(s.box(a0, a1, o0, o1), 0, eave))
        p.append(part(s.box(a0 - 0.5, a1 + 0.5, o0 - 0.5, o1 + 0.5), eave, round(eave + 0.5, 2)))
        p.append(part(s.box(a0 + 0.3, a1 - 0.3, o0 + 0.3, o1 - 0.3), eave + 0.5, round(eave + 0.5 + kink, 2)))
        p.append(part(s.box(a0 + 0.8, a1 - 0.8, o0 + 0.8, o1 - 0.8), eave + 0.5 + kink, top, round(top - eave - 0.5 - kink, 2), 'hipped'))

    # The main block, its two ends, and the bays on the front.
    block(-23, 26, -3.5, 19.0, 15.5, 22.5)
    block(26, 32.5, 0.5, 15.8, 15.5, 19.6)
    block(-34, -23, 0.5, 15.8, 13.5, 18.0)
    block(12.5, 24.5, 19.0, 21.0, 14.0, 16.6, 1.0)
    p.append(part(s.box(-31, -18, 15.8, 21.2), 0, 9.5))
    p.append(part(s.box(-31.2, -17.8, 20.9, 21.4), 9.5, 10.4))
    # Two gabled dormers on the back roof.
    for a in (-19.0, 19.0):
        p.append(part(s.box(a - 3.2, a + 3.2, -4.3, 2.0), 0, 18.6, 2.6, 'hipped'))
    # The round stair turret in the angle, and the flat stair front beside it.
    p.append(part(s.circle(11.2, 20.2, 2.8, 20), 0, 14.6))
    p.append(part(s.circle(11.2, 20.2, 3.1, 20), 14.6, 15.1))
    p.append(part(s.box(18.5, 23.5, 21.0, 22.2), 0, 12.6))
    # The wing towards the street.
    block(-7, 8, 19.0, 44.5, 11.0, 15.0, 1.7)
    # The terrace over the entrance, its balustrade, and the portal; the terrace on the other side.
    p.append(part(s.box(8, 12.4, 21.0, 34.0), 0, 8.8))
    p.append(part(s.box(8, 12.7, 21.0, 34.3), 8.8, 9.2))
    p.append(part(s.box(12.0, 12.4, 22.5, 34.0), 9.2, 10.2))
    p.append(part(s.box(8.5, 12.0, 33.6, 34.0), 9.2, 10.2))
    p.append(part(s.box(12.4, 14.4, 28.4, 29.4), 0, 5.6))
    p.append(part(s.box(12.4, 14.4, 32.4, 33.4), 0, 5.6))
    p.append(part(s.box(12.4, 14.4, 28.4, 33.4), 4.4, 6.0))
    p.append(part(s.box(-13.0, -7, 19.0, 34.5), 0, 7.5))
    # Chimneys.
    for a, o, z in ((-12.0, 7.8, 25.0), (10.0, 7.8, 25.0), (0.5, 35.0, 16.8)):
        p.append(part(s.box(a - 0.9, a + 0.9, o - 0.7, o + 0.7), 13.0, z))
    # The basement storey, a little proud.
    p.append(part(s.box(-7.3, 8.3, 34.0, 44.8), 0, 1.3))
    p.append(part(s.box(26, 32.8, 0.2, 16.1), 0, 1.3))
    o = [s.ring([(-34, 0.5), (-23, 0.5), (-23, -3.5), (26, -3.5), (26, 0.5), (32.5, 0.5), (32.5, 15.8), (26, 15.8), (26, 19), (24.5, 19), (24.5, 21), (12.4, 21),
                 (12.4, 34), (8, 34), (8, 44.5), (-7, 44.5), (-7, 34.5), (-13, 34.5), (-13, 19), (-18, 19), (-18, 21.2), (-31, 21.2), (-31, 15.8), (-34, 15.8)])]
    # Its mark: the low wing with its door, and the tall end block under its high roof.
    mark = ['.......#...',
            '......####.',
            '.#...######',
            '####.######',
            '######....#',
            '#..####.#.#',
            '#..##.....#',
            '#..##.#.#.#',
            '#.###.#.#.#',
            '#.#.#.....#',
            '###.#######']
    return {'o': o, 'p': p, 'v': 330, 'g': mark}
