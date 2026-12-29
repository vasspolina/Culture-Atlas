"""Vabamu Museum of Occupations and Freedom, Toompea 8b, Tallinn.

A low flat-roofed glass box on a concrete base at the corner of Toompea street and Kaarli puiestee. At the north-east
corner the base lifts off the ground, its underside sloping up to the corner, and one walks in under it to a small open
courtyard with birches.

Sources: the Estonian Land Board's building register (ETAK 576693: outline, courtyard, height 8 m; the same outline as
OpenStreetMap relation 11493744), its orthophoto, and three Flickr photographs, from the north-east under the
raised corner, from the north-east across the street and from the south-east. Estimated from the photographs: the underside
of the corner at 3.4 m, where the slopes begin, and the height of the concrete base (1.1 m). The slopes are drawn as steps.

`along` runs east-north-east with Kaarli puiestee, `out` runs south-south-east to it.
"""


def draw(h):
    s = h.site(69.6, 59.4326, 24.73942)
    part = h.part
    ring = [(-26.1, 9.5), (15.5, 9.5), (18.8, -9.0), (3.3, -12.0), (-26.0, -11.9)]
    court = [(4.2, -4.6), (12.7, -5.2), (14.5, -4.4), (14.7, -3.8), (12.5, 5.2), (11.3, 6.6), (9.8, 6.4), (3.0, -2.1), (3.0, -3.3)]
    p = []

    def holed(outer, base, top):
        q = part(s.ring(outer), base, top)
        q[0].append(s.ring(court))
        p.append(q)
    # The lower part, solid except under the north-east corner.
    p.append(part(s.ring([(-26.1, 9.5), (15.5, 9.5), (16.4, 4.5), (12.7, 4.5), (12.4, 5.4), (11.3, 6.6), (9.8, 6.4), (3.0, -2.1), (3.0, -3.3),
                          (3.6, -4.5), (3.3, -12.0), (-26.0, -11.9)]), 0, 3.4))
    # The underside rising along Toompea street from the south, and along the north side from the west.
    e = lambda o: 16.4 + (4.5 - o) * 0.178
    for i in range(4):
        o1, o0 = 4.5 - i * 1.7, 4.5 - (i + 1) * 1.7
        c = lambda o: 12.7 + (4.5 - o) * 0.236
        p.append(part(s.ring([(c(o1), o1), (e(o1), o1), (e(o0), o0), (c(o0), o0)]), 1.6 + i * 0.5, 3.4))
    n = lambda a: -12.0 + (a - 3.3) * 0.1935
    for i in range(4):
        a0, a1 = 3.4 + i * 2.1, 3.4 + (i + 1) * 2.1
        p.append(part(s.ring([(a0, n(a0)), (a1, n(a1)), (a1, -5.1), (a0, -4.7)]), 0.5 + i * 0.75, 3.4))
    # The concrete base that shows below the glass on the solid sides, the glass storey, the roof's thin edge.
    p.append(part(s.ring([(-26.3, 9.7), (15.7, 9.7), (16.6, 4.5), (12.7, 4.5), (3.0, -2.1), (3.3, -12.2), (-26.2, -12.1)]), 0, 1.1))
    holed(ring, 3.4, 7.6)
    holed([(-26.4, 9.8), (15.8, 9.8), (19.1, -9.2), (3.3, -12.3), (-26.3, -12.2)], 7.6, 8.0)
    # The two roof lights that the orthophoto shows.
    p.append(part(s.box(-9.0, -7.2, -7.8, -6.0), 8.0, 8.5))
    p.append(part(s.box(-6.2, -4.4, -7.8, -6.0), 8.0, 8.5))
    mark = ['###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '####....###',
            '###......##',
            '##........#']
    # From across Toompea street at the raised corner.
    return {'o': [s.ring(ring), s.ring(court)], 'p': p, 'v': 226, 'g': mark}
