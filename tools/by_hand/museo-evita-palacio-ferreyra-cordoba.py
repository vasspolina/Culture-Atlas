"""Museo Superior de Bellas Artes Evita, Palacio Ferreyra, Av. Hipolito Yrigoyen 511, Cordoba: a French town palace alone in
its park. Ernest Sanson, built between 1912 and 1916, a museum since 2007 (press and Wikipedia).

Measured: OpenStreetMap's outline, 37 by 38.5 m with the entrance porch, which agrees with the photographs. The terrace on
the park side and the glass roof over the hall are placed from an aerial photograph (Esri World Imagery), where the roof
leans 8.5 m west and 3 m south of the outline. Read from photographs on Flickr of the south, east and north sides: a basement
of 3 m, two tall storeys, the cornice at 14 m, the balustrade with its urns, the slate roof with its crest set back behind it,
a pediment on the north and one on the east side, the porch with the glass box of 2007 on top. Heights are scaled by the
37 m of the entrance front and could be out by a metre. Estimated: the height of the hall's roof and the steps of the
terrace; the west side was seen only from above, where it shows a shallow bow that is left out.

`along` runs east-north-east with the entrance front, `out` runs south-south-east, to the entrance.
"""


def draw(h):
    s = h.site(68.5, -31.42702778, -64.18497222)
    p = []

    def flat(ring, top, base=0):
        p.append(h.part(ring, base, top))

    def box(a0, a1, o0, o1, top, base=0):
        flat(s.box(a0, a1, o0, o1), top, base)

    def roof(a0, a1, o0, o1, base, top, rise, shape, fall=None):
        p.append([[s.box(a0, a1, o0, o1)], base, top, rise, shape, fall, 0])

    def plan(d):
        """The palace's outline, moved out by d."""
        return s.ring([(-16.8 - d, 10.5 + d), (-16.8 - d, -19.2 - d), (-9.6 - d, -19.2 - d), (-9.6 - d, -27.9 - d), (13.7 + d, -27.9 - d),
                       (13.7 + d, -19.7 - d), (20.4 + d, -19.7 - d), (20.4 + d, 10.5 + d)])

    flat(plan(0.2), 3.0)
    flat(plan(-0.1), 13.2, 3.0)
    flat(plan(0.7), 14.0, 13.2)
    flat(plan(0), 15.4, 14.0)
    # The slate roof behind the balustrade, and the glass over the hall.
    roof(-13.8, 17.4, -16.8, 7.6, 15.4, 17.2, 1.8, 'mansard')
    roof(-6.8, 10.9, -25.0, -16.0, 15.4, 17.2, 1.8, 'mansard')
    roof(-7.5, 8.0, -17.5, 0, 17.2, 18.8, 1.4, 'hipped', 158.5)
    # The pediments: pilasters, then the gable; north and east.
    for a in (-3.2, 0.1, 3.4, 6.7):
        box(a - 0.1, a + 0.9, -28.3, -27.7, 13.2, 3.0)
    roof(-4.0, 8.4, -28.9, -26.0, 14.0, 17.0, 3.0, 'gabled', 68.5)
    for o in (-10.4, -7.1, -3.8, -0.5):
        box(20.2, 20.8, o - 0.1, o + 0.9, 13.2, 3.0)
    roof(18.5, 21.4, -11.2, 1.2, 14.0, 17.0, 3.0, 'gabled', 158.5)
    # The urns on the corners of the balustrade.
    for a, o in ((-16.2, 9.9), (-9.6, 9.9), (-0.9, 9.9), (6.0, 9.9), (14.8, 9.9), (19.8, 9.9), (19.8, 2.4), (19.8, -12.4), (19.8, -19.1),
                 (13.1, -27.3), (9.4, -27.3), (-5.0, -27.3), (-9.0, -27.3), (-16.2, -18.6)):
        flat(s.circle(a, o, 0.55, 8), 17.0, 15.4)
    # The entrance porch with its arch, and the glass box on it.
    box(-1.2, 0.7, 10.4, 17.5, 8.8)
    box(4.7, 6.6, 10.4, 17.5, 8.8)
    box(0.7, 4.7, 10.4, 17.5, 8.8, 6.6)
    box(-1.6, 7.0, 10.4, 17.9, 9.4, 8.8)
    box(0.2, 5.2, 11.2, 16.4, 13.2, 9.4)
    # The terrace on the park side, its balustrade and the steps at both ends.
    terrace = [(20.4, -16.5), (24.5, -15.5), (29.5, -12.8), (30.3, -9), (30.3, 1), (29.5, 5.0), (20.4, 5.5)]
    flat(s.ring(terrace), 3.0)
    flat(s.ring([(24.5, -15.5), (29.5, -12.8), (30.3, -9), (30.3, 1), (29.5, 5.0), (29.0, 4.6), (29.8, 1), (29.8, -9), (29.1, -12.4), (24.4, -15)]), 4.0, 3.0)
    for i in range(3):
        box(29.4 + 1.8 * i, 31.2 + 1.8 * i, -14.6, -12.0, 2.3 - 0.75 * i)
        box(29.4 + 1.8 * i, 31.2 + 1.8 * i, 4.0, 6.6, 2.3 - 0.75 * i)
    ground = s.ring([(-16.8, 10.5), (-16.8, -19.2), (-9.6, -19.2), (-9.6, -27.9), (13.7, -27.9), (13.7, -19.7), (20.4, -19.7), (20.4, -16.5),
                     (24.5, -15.5), (29.4, -14.6), (34.8, -14.6), (34.8, -12), (30.0, -12), (30.3, -9), (30.3, 1), (29.8, 4), (34.8, 4), (34.8, 6.6),
                     (29.4, 6.6), (29.4, 5.0), (20.4, 5.5), (20.4, 10.5), (6.6, 10.5), (6.6, 17.5), (-1.2, 17.5), (-1.2, 10.5)])
    mark = ['.....#.....',
            '#..#####..#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the park, from the south-east: the entrance front and the terrace.
    return {'o': [ground], 'p': p, 'v': 310, 'g': mark}
