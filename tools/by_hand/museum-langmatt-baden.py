"""Museum Langmatt, Baden: a villa under steep tiled roofs, with a timbered veranda wing to the east, a long gallery wing behind it with a
colonnade to the garden and a small lantern, the low former service wing that is now the entrance, and the glass pavilion opened with
the renovated museum in May 2026.

Measured: plan of the roofs and every roof height of the villa and gallery, from swisstopo's lidar surface (2020) less its terrain
model, above the garden and forecourt at the house (381.3 m above sea): ridges 15.7 m (main house), 12.8 (veranda wing), 12.9 and 12.2 (north
wings), 11.7 (gallery), 14.2 (south gable), 6.95 (entrance wing). OpenStreetMap's outline agrees but shows an older service block where the
pavilion stands.
From the architects' published section and plan (Ernst Niklaus Fausch), scaled by those ridges: the pavilion (eaves 3.3 m, ridge 4.4)
and the new lean-to of the entrance wing; the state aerial shows the pavilion's floor slab in the same place. The pavilion's own floor lies
about 0.9 m lower than the garden; that step is not drawn.
Estimated from photographs and the plan: wall lines under the eaves, columns, porch, bays. The curved feet of the roofs are drawn straight (up to
0.6 m off). Left out: chimneys, small dormers, finials, steps, garden, gardener's house.

`along` runs east (bearing 98.9) with the garden front, `out` south.
"""
import math

B = 98.9


def draw(h):
    s = h.site(B, 47.4813834, 8.30753512)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def plane(pts):
        """A roof slope over corners (along, out, height); the first three set the plane."""
        (x0, y0, z0), (x1, y1, z1), (x2, y2, z2) = pts[:3]
        d = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        gx = ((z1 - z0) * (y2 - y0) - (z2 - z0) * (y1 - y0)) / d
        gy = ((x1 - x0) * (z2 - z0) - (x2 - x0) * (z1 - z0)) / d
        lo, hi = min(c[2] for c in pts), max(c[2] for c in pts)
        q = h.part(s.ring([c[:2] for c in pts]), lo, hi, round(hi - lo, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(-gy, -gx))) % 360, 1)
        p.append(q)

    def hip(a0, a1, o0, o1, r0, r1, eave, top):
        """Four slopes from the eaves up to the ridge line r0-r1; a ridge end on the edge makes a gable."""
        c = [(a0, o0, eave), (a1, o0, eave), (a1, o1, eave), (a0, o1, eave)]
        r0, r1 = r0 + (top,), r1 + (top,)
        ew = abs(r1[0] - r0[0]) > abs(r1[1] - r0[1])
        if ew:
            plane([c[0], c[1], r1, r0])
            plane([c[2], c[3], r0, r1])
            ends = ((c[3], c[0], r0), (c[1], c[2], r1))
        else:
            plane([c[3], c[0], r0, r1])
            plane([c[1], c[2], r1, r0])
            ends = ((c[0], c[1], r0), (c[2], c[3], r1))
        for t in ends:
            i = 0 if ew else 1
            if abs(t[0][i] - t[2][i]) > .1:
                plane(list(t))

    # walls
    box(-8, 9.2, -9.8, 1.3, 7.2)
    box(9.2, 13, -5.9, .9, 7.3)
    box(-8, 0, -15.6, -9.8, 7.3)
    box(3.3, 10.2, -26.8, -9.8, 6.9)
    box(0, 3.3, -15.8, -9.8, 4.2)
    box(10.2, 29.3, -26.5, -15.2, 4.4)
    # main roof, north wings, gallery
    hip(-8.8, 10.2, -10.6, 1.8, (-2.6, -4.4), (4, -4.4), 7.2, 15.7)
    hip(-8.8, .8, -16.4, -8, (-4, -12.3), (-4, -8), 7.3, 12.9)
    hip(2.7, 11, -28, -8, (6.9, -23.9), (6.9, -8), 6.9, 12.2)
    hip(7, 29.9, -27.5, -12.4, (7, -20), (25.2, -20), 4.4, 11.7)
    box(15.4, 17.2, -20.9, -19.1, 13.2, 10.5)
    p.append(h.part(s.box(15.4, 17.2, -20.9, -19.1), 13.2, 14, .8, 'pyramidal'))
    # veranda wing: gable cut back at the top by a small hip
    m, k = -2.6, (12.8 - 7.3) / 4.2
    n = round(12.8 - k * 1.6, 2)
    for t in (-1, 1):
        plane([(4, m + 4.2 * t, 7.3), (13.8, m + 4.2 * t, 7.3), (13.8, m + 1.6 * t, n), (12.7, m, 12.8), (4, m, 12.8)])
    plane([(13.8, m - 1.6, n), (13.8, m + 1.6, n), (12.7, m, 12.8)])
    p.append(h.part(s.ring([(13.8, m - 1.6), (13.8, m + 1.6), (12.7, m)]), 7.3, n))
    # south gable, dormer
    box(-2.4, 4.4, -2.5, 1.4, 10.1)
    hip(-3.1, 5.1, -3.4, 1.8, (1, -3.4), (1, 1.8), 10.1, 14.2)
    box(5.9, 8.1, -.8, 1.1, 10.8, 7.2)
    # west corner bay with its round lantern, porch, bow window
    box(-9, -8, -3.6, -.6, 7.2)
    p.append(h.part(s.circle(-6.7, -2, 1.1, 16), 7.2, 10))
    p.append(h.part(s.circle(-6.7, -2, 1.1, 16), 10, 10.9, .9, 'dome'))
    box(-10.2, -8, -6.5, -3.8, 3.5, 3.1)
    for o in (-6.3, -4):
        box(-10.1, -9.7, o - .2, o + .2, 3.1)
    p.append(h.part(s.circle(6.1, 1.1, 1.5, 12), 0, 3.8))
    # colonnade and terrace
    box(10.2, 29.3, -15.2, -12.9, .8)
    box(10.2, 12.9, -12.9, -5.9, .8)
    for a in (12.9, 15.9, 18.9, 21.8, 24.7, 27.6):
        box(a - .25, a + .25, -13.4, -12.9, 4.4, .8)
    # entrance wing with its lean-to
    box(-11.2, -4.2, -23, -14.5, 2.7)
    box(-15, -11.2, -22.7, -14.5, 2.4)
    plane([(-15.2, -23, 2.45), (-15.2, -14.4, 2.45), (-11.2, -14.4, 3.3), (-11.2, -23, 3.3)])
    plane([(-11.2, -24, 3.3), (-11.2, -14.4, 3.3), (-7.5, -14.4, 6.95), (-7.5, -24, 6.95)])
    plane([(-2.9, -24, 2.7), (-2.9, -15, 2.7), (-7.5, -15, 6.95), (-7.5, -24, 6.95)])
    p.append(h.part(s.box(-11.2, -7.5, -23, -14.5), 2.7, 3.3))
    # pavilion
    box(-40.7, -21.8, -22.8, -14.8, 3.1)
    box(-43.5, -15, -24.4, -13.2, 3.3, 3.1)
    hip(-43.5, -15, -24.4, -13.2, (-37.6, -18.8), (-21.7, -18.8), 3.3, 4.4)
    villa = [(-8, -14.5), (-8, 1.3), (9.2, 1.3), (9.2, .9), (13, .9), (13, -12.9), (29.3, -12.9), (29.3, -26.5), (10.2, -26.5), (10.2, -26.8),
             (3.3, -26.8), (3.3, -15.8), (-4.2, -15.6), (-4.2, -23), (-15, -23), (-15, -14.5)]
    return {'o': [s.ring(villa), s.box(-40.7, -21.8, -22.8, -14.8)], 'p': p, 'v': 325,
            'g': ['...#.......',
                  '..###...#..',
                  '.#####.....',
                  '#######.##.',
                  '#######.###',
                  '###########',
                  '#.#.#.#####',
                  '#######....',
                  '#.#.#.##.#.',
                  '#.#.#.##.#.',
                  '###########']}
