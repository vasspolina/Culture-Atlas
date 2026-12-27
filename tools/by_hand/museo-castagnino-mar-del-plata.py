"""Museo Castagnino, the Villa Ortiz Basualdo, Mar del Plata: a half-timbered seaside villa under a cluster of steep slate spires.

Louis Dubois and Pablo Pater, 1909; remodelled in 1919 by G. Camus (national monument decree and a local study).
Measured: the plan, 19 by 18 m with the porch on Avenida Colon, from OpenStreetMap's outline. The decree gives four levels.
Read from photographs, scaled by the width of the front: the floors, the eaves at 13 to 14 m, the corner turrets at 20 m and
the main tower at 25 m, its finial above. Each could be out by a metre or two. Seen in photographs: the Colon front, the
south corner from a high window, the north-west side from the garden. Estimated: the north-east side, the exact place of the
main tower behind the front, and the crested roof at the back, seen only past the turrets. The service pavilion behind the
house is left out: no photograph shows it clearly.

`along` runs south-east along Avenida Colon, `out` runs south-west to the avenue.
"""


def draw(h):
    s = h.site(155, -38.0104, -57.5357)
    p = []

    def flat(ring, top, base=0):
        p.append(h.part(ring, base, top))

    def roof(ring, base, top, rise, shape, fall=None):
        p.append([[ring], base, top, rise, shape, fall, 0])

    def body(a0, a1, o0, o1, c, base, top):
        """A floor with its north-west corners cut."""
        flat(s.ring([(a0 + c, o0), (a1, o0), (a1, o1), (a0 + c, o1), (a0, o1 - c), (a0, o0 + c)]), top, base)

    # Two floors of banded masonry, two of timber, with a slate skirt over each pair of windows.
    body(1.8, 21.1, -13.1, 4.5, 1.8, 0, 6.4)
    body(1.3, 21.6, -13.6, 5.0, 1.9, 6.4, 6.8)
    body(2.3, 21.1, -13.1, 4.2, 2.0, 6.8, 9.8)
    body(1.8, 21.6, -13.6, 4.8, 2.1, 9.8, 10.1)
    flat(s.box(4.3, 20.6, -12.6, 3.4), 13.4, 10.1)
    roof(s.box(3.8, 20.6, -13.1, 3.4), 13.4, 16.2, 2.8, 'hipped')
    # The crested roof at the back, flat on top.
    roof(s.box(8.5, 16.0, -12.8, -5.8), 13.4, 17.6, 4.2, 'mansard')
    flat(s.box(10.0, 14.5, -11.4, -7.2), 18.2, 17.6)
    # The clipped gable over the north end of the front.
    roof(s.box(3.6, 9.0, -1.6, 4.2), 10.1, 16.0, 2.9, 'half-hipped', 65)
    # The middle bay of the front, over the balcony, its gable clipped.
    flat(s.box(8.6, 14.2, 3.0, 5.3), 9.8, 6.8)
    flat(s.box(8.2, 14.6, 3.0, 6.2), 10.2, 9.8)
    roof(s.box(8.3, 14.5, -0.5, 6.3), 10.2, 16.6, 3.2, 'half-hipped', 155)
    # The small gable between it and the corner turret.
    roof(s.box(14.7, 16.9, 0.5, 4.6), 10.1, 15.3, 1.8, 'gabled', 155)
    # The large bay on the garden side, and a small gable beside it.
    flat(s.box(0.6, 4.5, -8.6, -2.6), 13.2, 0)
    roof(s.box(0.0, 8.0, -9.2, -2.0), 13.2, 16.5, 3.3, 'half-hipped', 65)
    roof(s.box(3.7, 6.5, -12.0, -10.0), 13.2, 14.9, 1.7, 'gabled', 65)

    def spire(a, o, w, e, inner, eave, flare, top, tip, base):
        """A square tower: shaft, the roof's flared foot, the steep part, the finial."""
        flat(s.box(a - w, a + w, o - w, o + w), eave, base)
        roof(s.box(a - e, a + e, o - e, o + e), eave, flare, flare - eave, 'mansard')
        roof(s.box(a - inner, a + inner, o - inner, o + inner), flare, top, top - flare, 'pyramidal')
        flat(s.box(a - 0.12, a + 0.12, o - 0.12, o + 0.12), tip, top - 0.4)

    spire(11.3, -3.2, 2.8, 4.1, 2.67, 18.2, 19.8, 25.0, 26.6, 13.0)
    spire(19.1, 2.7, 2.0, 2.8, 1.82, 14.0, 15.2, 19.8, 21.2, 0)
    spire(19.1, -7.4, 2.0, 2.8, 1.82, 14.0, 15.2, 19.8, 21.2, 0)
    # The arched porch of the entrance, its slate roof and the balcony on top.
    for a in (8.1, 13.1):
        for o in (4.5, 7.2):
            flat(s.box(a, a + 1.3, o, o + 1.3), 2.8)
    flat(s.box(8.1, 14.4, 4.5, 8.5), 4.0, 2.8)
    roof(s.box(7.5, 15.1, 4.5, 9.2), 4.0, 5.4, 1.4, 'mansard')
    flat(s.box(8.9, 13.7, 4.5, 7.6), 6.7, 5.4)
    flat(s.ring([(8.9, 4.5), (13.7, 4.5), (13.7, 5.9), (12.6, 6.9), (10.0, 6.9), (8.9, 5.9)]), 7.6, 6.7)
    ground = s.ring([(1.8, -13.1), (21.1, -13.1), (21.1, 4.5), (15.1, 4.5), (15.1, 9.2), (7.5, 9.2), (7.5, 4.5), (3.6, 4.5), (1.8, 2.7)])
    mark = ['.....#.....',
            '.....#.....',
            '....###..#.',
            '....###..#.',
            '...#####.#.',
            '.##.###.###',
            '#####.#####',
            '.#.##.##.#.',
            '###########',
            '##.#...#.##',
            '####...####']
    # Seen from Avenida Colon, from the south-west.
    return {'o': [ground], 'p': p, 'v': 48, 'g': mark}
