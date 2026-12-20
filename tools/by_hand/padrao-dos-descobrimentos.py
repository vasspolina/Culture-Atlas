"""Padrão dos Descobrimentos, Belém, Lisbon (José Cottinelli Telmo, architect, and Leopoldo de Almeida, sculptor; 1940
in plaster, rebuilt in concrete and stone and inaugurated 9 August 1960).

From photographs on Wikimedia Commons: the labelled east and west profiles ("Padrão Descobrimentos labels (eastern
side).jpg", "(Western side).jpg"), the west side whole ("Padrão Descobrimentos April 2009-3c.jpg") and the river front
("56 Meter hoch ist das Denkmal der Entdeckungen in Lissabon. 03.jpg"), and the English Wikipedia article. A tall slab
stands lengthwise on the bank; three nested curved sails step down from it on each side; under them a hull rises as two
ramps toward the river and ends in the prow, with sixteen figures on each ramp and Henry the Navigator at its tip.
Published: the height (52 m as OpenStreetMap maps it; Wikipedia gives 56 m), 33 figures. The footprint is
OpenStreetMap's outline, made symmetric: 42.5 m from the prow to the rear face, 20 m wide, the rear stair 2.2 m
further. Estimated from the side photographs, scaled by the height: the hull 15 m at the prow falling to 4 m at the
rear, the sails' tops at 34, 36 and 38.5 m and their curves, the slab 7 m thick and 21.7 m long, the figures 6.5 m.
`along` runs from the prow tip inland (north-north-west, bearing 347); `out` runs across, to the east; the axis is
out = 0.
"""


def draw(h):
    s = h.site(347, 38.693394, -9.205632)
    part = h.part
    p = []

    def hw(a):
        """The hull's half-width at `along` a, from OpenStreetMap's outline."""
        for (a0, w0), (a1, w1) in (((0, 2.0), (10.2, 6.6)), ((10.2, 6.6), (24.2, 10.0)), ((24.2, 10.0), (99, 10.0))):
            if a <= a1:
                return w0 + (w1 - w0) * (a - a0) / (a1 - a0)

    def ramp(a):
        """The top of the hull: 15 m at the prow, falling inland."""
        return 15.0 - 0.30 * a

    def slice_ring(a0, a1, inner, outer_less):
        """A strip along one side between a0 and a1, from `inner` out to the hull edge less `outer_less` (east side)."""
        return [(a0, inner), (a1, inner), (a1, hw(a1) - outer_less), (a0, hw(a0) - outer_less)]

    # The hull, in slices that step down from the prow along the ramps.
    edges = [0, 4, 9, 14, 19, 25, 31, 37]
    for a0, a1 in zip(edges, edges[1:]):
        p.append(part(s.ring([(a0, -hw(a0)), (a1, -hw(a1)), (a1, hw(a1)), (a0, hw(a0))]), 0, round(ramp((a0 + a1) / 2), 1)))
    # The low rear of the hull, the entrance level, and the double stair to it on the north face.
    p.append(part(s.box(37, 42.5, -10, 10), 0, 4.0))
    p.append(part(s.box(42.5, 44.7, -2.6, 2.6), 0, 2.5))
    # The slab, and the sloping foot behind it.
    p.append(part(s.box(15.7, 37.4, -3.5, 3.5), 0, 52.0))
    p.append(part(s.box(37.4, 40.0, -3.5, 3.5), 0, 12.0))
    p.append(part(s.box(40.0, 42.0, -3.0, 3.0), 4.0, 7.0))
    # The sails: three on each side, nested, each a quarter-ellipse falling toward the prow from its flat top.
    for half, top, flat, front, foot in ((6.0, 34.0, 31.2, 20.3, 16.0), (5.0, 36.0, 24.6, 14.9, 17.0), (4.2, 38.5, 20.0, 10.2, 19.0)):
        p.append(part(s.box(flat, 37.4, -half, half), 0, top))
        n = 5
        for i in range(n):
            a0 = front + (flat - front) * i / n
            a1 = front + (flat - front) * (i + 1) / n
            t = 1 - ((a0 + a1) / 2 - front) / (flat - front)       # 1 at the front, 0 at the top
            z = foot + (top - foot) * (1 - t * t) ** 0.5
            p.append(part(s.box(a0, a1, -half, half), 0, round(z, 1)))
    # The figures on the two ramps, a band climbing toward the prow.
    fe = [5, 10, 15, 20, 26, 31, 36]
    for a0, a1 in zip(fe, fe[1:]):
        base, top = round(ramp(a1), 1), round(ramp((a0 + a1) / 2) + 6.5, 1)
        east = slice_ring(a0, a1, max(3.0, hw(a0) - 4.5), 0.6)
        p.append(part(s.ring(east), base, top))
        p.append(part(s.ring([(a, -o) for a, o in east]), base, top))
    # Henry the Navigator at the tip, the tallest figure, holding his caravel.
    p.append(part(s.box(1.2, 4.2, -1.6, 1.6), 14.0, 23.3))
    # The ground the monument covers: OpenStreetMap's outline, made symmetric.
    half_ring = [(0, 2.0), (10.2, 6.6), (24.2, 10.0), (42.5, 10.0), (42.5, 2.6), (44.7, 2.6)]
    o = s.ring(half_ring + [(a, -w) for a, w in reversed(half_ring)])
    # Its mark: the profile from the west, the slab inland, the sails stepping down, the prow and Henry to the right.
    mark = ['###........',
            '###........',
            '###........',
            '####.......',
            '#####......',
            '######.....',
            '#######....',
            '#######..#.',
            '########.##',
            '###########',
            '.#########.']
    # Seen from the west, a little toward the river: the camera looks east-north-east at the ramp and the prow.
    return {'o': [o], 'p': p, 'v': 65, 'g': mark}
