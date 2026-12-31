"""The Neeld and Town Hall, Chippenham: the ashlar town hall on the High Street that James Thomson built for Joseph Neeld (completed
1834, Wikipedia), three tall bays over arches with a raised centre and a wider bay to the right, and behind it the cheese hall of
1848-50, now the Neeld Hall, with the hipped stone hall and the low entrance beside it on Borough Parade.

Measured: heights and plan, from the Environment Agency's 1 m lidar, counted from the High Street pavement: roof ridge of the front
block 13.4 m, right bay 13.2 (12 at its front parapet), back block 9.6 to 11.6, long hall 10.7 at its ridge and 6 at its eaves, hipped hall 11. The front's
cornice (11 m) and raised centre (13 m) also come out of two photographs of the front, whose cameras were solved against that plan.
The plan lies up to 1.6 m from OpenStreetMap's way 35041614 along the street; the drawing is set between the two.
Seen in photographs: the front, the entrance on Borough Parade with the hipped hall behind it and the long hall's plain south gable.
Estimated: the eaves of the entrance building. The ground at that end is about 1.5 m higher than the street, so its walls are lower
than drawn. The ranges to the west of the long hall and the flat shops to the east are other premises and are left out, as is
the coat of arms.

`along` runs west-north-west with the High Street (bearing 298), `out` runs north-north-east, to the street.
"""
from math import atan2, cos, degrees, radians, sin


def draw(h):
    s = h.site(298, 51.45858, -2.116159)
    A, O = .8, -1.9          # from the lidar's grid to the map's
    p = []

    def ring(pts):
        return s.ring([(a + A, o + O) for a, o in pts])

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(ring([(a0, o0), (a1, o0), (a1, o1), (a0, o1)]), base, top))

    def plane(low, high, a, b, *rest):
        """A roof slope: `low` along a-b, rising to `high` at the farthest of the other corners."""
        q = h.part(ring([a, b] + list(rest)), low, high, round(high - low, 2), 'skillion')
        n = (b[1] - a[1], a[0] - b[0])
        if n[0] * (rest[0][0] - a[0]) + n[1] * (rest[0][1] - a[1]) > 0:
            n = (-n[0], -n[1])
        t = radians(298)
        q[5] = round(degrees(atan2(n[0] * sin(t) + n[1] * cos(t), n[0] * cos(t) - n[1] * sin(t))) % 360, 1)
        p.append(q)

    def hipped(a0, a1, o0, o1, eave, ridge, h0, h1):
        """A roof with its ridge along `out`, hipped by h0 and h1 metres at its two ends (0: a gable)."""
        box(a0, a1, o0, o1, eave)
        m = (a0 + a1) / 2
        r0, r1 = (m, o0 + h0), (m, o1 - h1)
        plane(eave, ridge, (a0, o0), (a0, o1), r1, r0)
        plane(eave, ridge, (a1, o0), (a1, o1), r1, r0)
        if h0:
            plane(eave, ridge, (a0, o0), (a1, o0), r0)
        if h1:
            plane(eave, ridge, (a0, o1), (a1, o1), r1)

    # the High Street block: gabled roof along the street, raised centre, right bay
    box(-8, 9, 6.2, 17.8, 11.0)
    plane(11.0, 13.4, (-8, 17.8), (9, 17.8), (9, 12), (-8, 12))
    plane(11.0, 13.4, (-8, 6.2), (9, 6.2), (9, 12), (-8, 12))
    box(-3, 3.8, 17.0, 18.4, 11.0)
    box(-3, 3.8, 17.0, 18.4, 13.0, 11.0)
    box(9, 16.4, 6.8, 18.4, 12.0)
    box(9, 15.9, 7.5, 16.8, 13.2, 12.0)
    # the rooms behind it
    box(-7.3, 9, -1.4, 6.2, 9.7)
    box(-1.5, 3.2, -1.4, 6.2, 11.6)
    box(5.8, 9, 2.6, 6.2, 11.6)
    # the long hall, hipped towards the town hall, a gable at the far end
    hipped(-5.3, 8.7, -42.2, -1.6, 6.0, 10.7, 0, 6.5)
    # the hipped stone hall beside it and the entrance building
    hipped(-12.4, -4.0, -42.5, -26.0, 9.0, 11.0, 4.2, 4.2)
    box(-14, -4.5, -48.4, -42.5, 4.6)
    plane(4.6, 6.0, (-14, -48.4), (-4.5, -48.4), (-7.0, -44.6), (-11.5, -44.6))
    plane(4.6, 6.0, (-14, -48.4), (-14, -42.5), (-11.5, -42.5), (-11.5, -44.6))
    plane(4.6, 6.0, (-4.5, -48.4), (-4.5, -42.5), (-7.0, -42.5), (-7.0, -44.6))
    box(-11.5, -7.0, -44.6, -42.5, 6.0)
    o = ring([(-8, 17.8), (-3, 17.8), (-3, 18.4), (3.8, 18.4), (3.8, 17.8), (9, 17.8), (9, 18.4), (16.4, 18.4), (16.4, 6.8), (9, 6.8), (9, -1.5),
              (8.7, -1.6), (8.7, -42.2), (-4.5, -42.2), (-4.5, -48.4), (-14, -48.4), (-14, -42.5), (-12.4, -42.5), (-12.4, -26), (-5.3, -26),
              (-5.3, -1.6), (-7.3, -1.4), (-7.3, 6.2), (-8, 6.2)])
    mark = ['...####....',
            '...####....',
            '###########',
            '#.##.##.###',
            '#.##.##.#.#',
            '#.##.##.#.#',
            '###########',
            '#.##.##.###',
            '...#..#.#.#',
            '...#..#.#.#',
            '...#..#.###']
    # From the High Street, looking south at the front.
    return {'o': [o], 'p': p, 'v': 195, 'g': mark}
