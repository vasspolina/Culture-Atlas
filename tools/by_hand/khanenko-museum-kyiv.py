"""Khanenko Museum, Kyiv: the Khanenko mansion (Tereshchenkivska 15) and the taller house that joins it (no. 17), the
museum's two buildings facing the park.

The plans are OpenStreetMap's outlines, checked on the aerial picture (Esri), which also gives the ridges, the skylights
of the mansion and its lower back rooms. No height is published: they are scaled from square views of both street fronts
(Wikimedia Commons) against the mapped widths, 29.7 m and 23 m. Mansion: cornice 14.5 m, balustrade 15.6. No. 17: cornice
17 m, middle gable about 20. The roofs' rise and everything at the back is estimated from the aerial picture.
`along` runs north-north-east up the street (bearing 14), `out` runs away from it, into the courtyard.
"""


def draw(h):
    s = h.site(14, 50.441111, 30.514444)
    part, ring, box = h.part, s.ring, s.box

    def roof(r, base, top, rise, shape, down):
        q = part(r, base, top, rise, shape)
        q[5] = down
        return q

    p = [
        # The mansion: the street range, with the gateway open at its south end, and the balustrade on the cornice.
        part(ring([(24.7, -6.0), (-1.5, -6.7), (-1.7, 4.0), (24.3, 4.6)]), 0, 14.5),
        part(ring([(-1.5, -6.7), (-4.3, -6.8), (-4.5, 2.5), (-1.7, 2.6)]), 6.3, 14.5),
        part(ring([(-4.3, -6.8), (-5.0, -6.8), (-5.2, 2.5), (-4.5, 2.5)]), 0, 14.5),
        part(ring([(24.7, -6.0), (-5.0, -6.8), (-5.0, -6.3), (24.7, -5.5)]), 14.5, 15.6),
        roof(ring([(24.6, -5.0), (-5.0, -5.8), (-5.2, 2.5), (24.4, 4.0)]), 14.5, 16.4, 1.9, 'hipped', 104),
        # The rooms behind: skylights over the middle, a second ridge, the lower terrace at the very back.
        part(ring([(24.3, 4.6), (1.6, 4.1), (1.4, 11.0), (17.6, 11.4), (24.2, 11.6)]), 0, 14.0),
        part(box(5.0, 8.6, 3.6, 7.8), 14.0, 15.6, 1.2, 'gabled'),
        part(box(12.6, 15.2, 4.2, 8.4), 14.0, 15.6, 1.2, 'gabled'),
        roof(ring([(17.6, 11.0), (-5.4, 10.6), (-5.6, 18.4), (17.4, 19.0)]), 0, 15.5, 2.2, 'hipped', 104),
        part(ring([(17.4, 19.0), (-5.6, 18.4), (-5.8, 26.0), (17.3, 26.9)]), 0, 7.0),
        # The double stair to the door, and the door's gabled frame.
        part(box(12.1, 17.7, -8.9, -6.3), 0, 3.0),
        part(ring([(21.6, -8.9), (17.7, -8.9), (17.7, -7.2), (21.6, -7.2)]), 0, 1.5),
        part(ring([(12.1, -8.9), (8.2, -8.9), (8.2, -7.2), (12.1, -7.2)]), 0, 1.5),
        roof(box(13.0, 16.8, -7.1, -6.3), 3.0, 7.9, 1.0, 'gabled', 14),
        # No. 17: the taller front with its middle gable, the iron porch, the wing into the yard.
        roof(ring([(-5.0, -6.8), (-28.1, -6.8), (-28.1, 12.4), (-21.7, 12.4), (-21.7, 11.1), (-5.4, 11.1)]), 0, 19.6, 2.6, 'hipped', 104),
        part(box(-20.2, -14.0, -7.0, -6.0), 17.0, 18.4),
        roof(box(-18.8, -15.4, -7.0, -5.6), 18.4, 20.2, 0.9, 'gabled', 14),
        part(box(-20.4, -13.8, -9.4, -6.8), 7.4, 8.6),
        part(box(-20.4, -20.0, -9.4, -9.0), 0, 7.4),
        part(box(-14.2, -13.8, -9.4, -9.0), 0, 7.4),
        part(box(-18.6, -15.6, -10.4, -6.8), 0, 2.0),
        roof(box(-21.7, -12.8, 11.1, 26.8), 0, 13.5, 2.0, 'hipped', 14),
    ]
    outline = ring([(24.7, -6.0), (-5.0, -6.8), (-28.1, -6.8), (-28.1, 12.4), (-21.7, 12.4), (-21.7, 26.8), (-12.8, 26.8),
                    (-12.8, 11.1), (-5.4, 11.1), (-5.8, 26.0), (17.3, 26.9), (17.6, 11.4), (24.2, 11.6)])
    # The mansion's front: balustrade, the row of tall arched windows, the door on its double stair, the gateway.
    mark = ['#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#...#.#.#',
            '###...###.#',
            '##.###.##.#',
            '#.#####.#.#']
    return {'o': [outline], 'p': p, 'v': 118, 'g': mark}
