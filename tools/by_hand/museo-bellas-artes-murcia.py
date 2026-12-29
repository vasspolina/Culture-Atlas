"""Museo de Bellas Artes de Murcia: the museum building of 1910 by Pedro Cerdan (opened 10 September 1910, turismoregiondemurcia.es) and,
across a paved passage, the Contraste pavilion with a red vaulted hall, joined by a tall wall that holds an old stone gateway.

The Cerdan building is a long brick and stone block under a hipped metal roof, with a shallower body and its upper row of columns on the
passage (north) side; a plain modern brick block with stairs and lifts stands against its back. The Contraste pavilion is a flat-roofed
block entered through an old stone doorway, with the red hall, roofed by a low vault, beside it.

Sources: photographs from Calle Obispo Frutos, the passage and the square behind (press, tourism, Region de Murcia's building awards);
a section and elevation of the pavilion on cultura.gob.es; the Catastro's outlines; IGN's aerial photograph and lidar heights.
Measured, to about a metre: the plan, the Cerdan building 15 m at the parapet and 17.5 m at the ridge, back block 14 m, low parts at
the back 6 to 8 m, flat block 11.3 m, gateway wall 14.4 m. Read off the section: vault 12.2 to 14.2 m, low wall in front of it 7.2 m.
Estimated: the row of columns (its height, depth and number), the low wall at the west end of the back, the gateway's opening. Left
out: the school across the passage, the box with the museum's name, plant on the roofs.

Frame: h.site(67.5) at 37.986847, -1.123975: `along` runs east-north-east with the long front, `out` to the square behind, in metres.
"""


def draw(h):
    s = h.site(67.5, 37.986847, -1.123975)
    P, b, r = h.part, s.box, s.ring
    main = [(-12.4, -.8), (21.8, -.1), (22.3, 8.4), (-12.4, 8.2)]
    hall = [(34.3, -1.4), (48.9, -1.4), (49.4, 4.1), (47.7, 11.6), (41.4, 12.1), (38.9, 10.6), (38.9, 9.1), (34.3, 9.1)]
    p = [
        # Cerdan building
        P(r(main), 0, 15.2),
        P(b(-11.4, 21.2, .2, 7.6), 15.2, 17.6, 2.4, 'hipped'),
        P(b(-8.7, 18.3, -4.8, 0), 0, 7.4),                                           # body on the passage
        P(b(-8.7, 18.3, -3.8, 0), 7.4, 11.8),
        P(b(-8.7, -4.4, -4.8, -3.8), 7.4, 11.8), P(b(14, 18.3, -4.8, -3.8), 7.4, 11.8),
        P(b(-8.7, 18.3, -4.8, 0), 11.8, 14.9),
        # modern back
        P(b(-4.5, 6, 8.2, 12.2), 0, 14),
        P(b(6, 7.2, 8.2, 11.2), 0, 13.2),
        P(b(7.2, 13.6, 8.2, 12.2), 0, 14.5),
        P(b(13.6, 22.4, 8.2, 12.3), 0, 7),
        P(b(-12.5, -4.5, 8.2, 12.2), 0, 3.3),
        # Contraste pavilion
        P(b(33.1, 48.7, -13.2, -1.4), 0, 11.3),
        P(b(33.1, 34.3, -1.4, 9.1), 0, 7.2),
        P(r(hall), 0, 12.2),
        P(b(34.3, 48.9, -1.4, 10.4), 12.2, 14.2, 2, 'round'),
        # gateway wall
        P(b(22.2, 24.6, 7.8, 9.1), 0, 14.4), P(b(27.8, 33.6, 7.8, 9.1), 0, 14.4), P(b(24.6, 27.8, 7.8, 9.1), 5.6, 14.4)]
    p += [P(b(a - .25, a + .25, -4.7, -4.2), 7.4, 11.8) for a in (-4.4 + 18.4 * i / 7 for i in range(8))]    # its row of columns
    o1 = [(-12.4, -.8), (-8.7, -.8), (-8.7, -4.8), (18.3, -4.8), (18.3, -.1), (21.8, -.1), (22.4, 12.3), (-12.5, 12.2)]
    o2 = [(33.1, -13.2), (48.7, -13.2)] + hall[1:7] + [(33.1, 9.1)]
    return {'o': [r(o1), r(o2)], 'p': p, 'v': 125, 'g': [
        '###########',
        '#.........#',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '#.#.###.#.#',
        '#.#.#.#.#.#',
        '#####.#####',
        '#####.#####']}
