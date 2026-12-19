"""Etihad Museum, 1 Jumeirah Road, Dubai (Moriyama & Teshima Architects, opened 2 December 2016), with Union House
(Dar Al Etihad, the round guest building where the UAE was declared on 2 December 1971) and the Guest House beside it.

Sources: ArchDaily's project page (photographs by Felix Loechner of the long south-west front, the curled ends and the
eye-shaped end opening; the long and cross sections; the site plan), Werner Sobek's project page (a pavilion of about
2,000 m2 over a museum that lies underground; a glass-fin facade up to 12 m high leaning 21 degrees from the vertical;
seven oblique columns inside it, one for each founding emirate; a roof with a large overhang), Wikimedia Commons views
from the flag park and inside the hall, Esri aerial imagery, and OpenStreetMap's footprints (way 509425385, the pavilion;
509425383, Union House; 552228963, the Guest House), which match the aerial view.
Published: the 12 m glass height and its 21 degree lean. Estimated from the sections, scaled to the mapped footprint:
the roof's crown at about 15.5 m, its tip at the west end at about 12.4 m, the curl over the east end down to about
3.5 m, the curl along the north-east side down to about 5.7 m, the lower plate that runs out of the ground at the west
end to about 5.6 m. Union House (27 m across) and the Guest House are one storey; their heights are estimates.
The pavilion is drawn as slices across its length, each with the roof's height at that point, and the glass body under
the roof as three bands that widen upwards, as the leaning glass does. The seven columns stand behind the glass and are
not drawn. Most of the museum is underground and is not drawn.
`along` runs east-south-east down the pavilion's long south-west front, from its west corner; `out` runs square to it,
towards the south-west, so the pavilion lies at negative out (its north-east side at about out = -30 to -37).
"""


def draw(h):
    s = h.site(122, 25.2413754, 55.2688586)
    part = h.part
    # OpenStreetMap's pavilion outline, as (along, out).
    ring = [(0.0, 0.0), (67.8, 2.3), (72.7, -0.9), (79.5, -7.9), (79.0, -17.1), (73.5, -28.7), (69.4, -37.4),
            (56.8, -39.6), (44.6, -38.1), (31.7, -35.6), (19.4, -34.8), (8.9, -35.5), (1.9, -33.8), (-1.0, -30.3)]

    def span(a):
        """The outline's extent in `out` at a given `along`: (north-east edge, south-west edge)."""
        hits = []
        n = len(ring)
        for i in range(n):
            (a0, o0), (a1, o1) = ring[i], ring[(i + 1) % n]
            if (a0 - a) * (a1 - a) <= 0 and a0 != a1:
                hits.append(o0 + (o1 - o0) * (a - a0) / (a1 - a0))
        if len(hits) < 2:
            return None
        return min(hits), max(hits)

    def strip(a0, a1, ne=0.0, sw=0.0, ne_only=None):
        """A slice of the outline between two `along`s, set in from the north-east and south-west edges."""
        e0, e1 = span(a0), span(a1)
        q0 = (e0[0] + ne, e0[1] - sw)
        q1 = (e1[0] + ne, e1[1] - sw)
        if ne_only is not None:      # a band along the north-east edge only, ne_only metres wide
            q0 = (e0[0] + ne, e0[0] + ne + ne_only)
            q1 = (e1[0] + ne, e1[0] + ne + ne_only)
        return s.ring([(a0, q0[0]), (a1, q1[0]), (a1, q1[1]), (a0, q0[1])])

    # The roof's crown and underside along the pavilion, read off the long section.
    prof = [(0, 12.4, 10.0), (5, 13.0, 10.6), (17, 13.8, 11.2), (35, 14.8, 12.0), (58, 15.5, 12.8), (70, 14.6, 12.0),
            (74, 13.5, 11.0)]

    def roof_at(a):
        for (x0, t0, u0), (x1, t1, u1) in zip(prof, prof[1:]):
            if x0 <= a <= x1:
                f = (a - x0) / (x1 - x0)
                return t0 + (t1 - t0) * f, u0 + (u1 - u0) * f
        return prof[-1][1], prof[-1][2]

    p = []
    cuts = [0.3, 5, 11, 17, 26, 35, 46, 58, 64, 70, 74]
    for a0, a1 in zip(cuts, cuts[1:]):
        top, under = roof_at((a0 + a1) / 2)
        # The roof shell, over the whole width.
        p.append(part(strip(a0, a1), under, round(top, 1)))
        # The upper band of leaning glass, almost as wide as the roof.
        g0, g1 = max(a0, 2.0), min(a1, 71.0)
        if g1 > g0:
            p.append(part(strip(g0, g1, ne=0.5, sw=1.5), 8.0, round(under, 1)))
        # The curl along the north-east side: the roof rolls down to about 5.7 m there.
        if a0 >= 5:
            p.append(part(strip(a0, a1, ne=0.3, ne_only=4.5), 5.7, 8.0))
    # The two lower bands of glass, set further in, as the glass leans out going up.
    p.append(part(strip(4.0, 68.5, ne=2.0, sw=3.0), 4.0, 8.0))
    p.append(part(strip(6.0, 66.0, ne=3.5, sw=4.5), 0, 4.0))
    # The east end: the roof curls down over the entrance to a tip at about 3.5 m.
    p.append(part(strip(74, 77, ne=1.0, sw=1.0), 8.5, 13.0))
    p.append(part(strip(76.5, 78.8, ne=3.0, sw=3.0), 5.5, 9.0))
    p.append(part(strip(78.5, 79.4, ne=8.0, sw=6.0), 3.5, 6.0))
    # The west end: the white lower plate that rises out of the pool and ends in a lip at about 5.6 m.
    p.append(part(strip(0.3, 5, ne=2.5, sw=2.0), 4.0, 5.6))
    p.append(part(strip(5, 10, ne=2.5, sw=2.0), 2.6, 4.4))
    p.append(part(strip(10, 15, ne=2.5, sw=2.0), 1.0, 3.0))

    # Union House: the round one-storey building, 27 m across, with its roof slab, as OpenStreetMap places it.
    u = h.site(0, 25.2407238, 55.2687434)
    p.append(part(u.circle(0, 0, 13.4), 0, 4.6))
    p.append(part(u.circle(0, 0, 13.8), 4.6, 5.4))
    # The Guest House beside it to the south-east, one storey, on OpenStreetMap's outline.
    guest = [(55.2688665, 25.2406946), (55.2689027, 25.2406671), (55.2689401, 25.2406396), (55.2689646, 25.2406322),
             (55.2690101, 25.240684), (55.2690557, 25.2407188), (55.269016, 25.2407822), (55.2690942, 25.2408276),
             (55.2691747, 25.2406977), (55.2691292, 25.2406745), (55.2690697, 25.2406206), (55.2690136, 25.240552),
             (55.2689798, 25.2404749), (55.2689611, 25.2403904), (55.2689576, 25.2403746), (55.2687895, 25.2403894),
             (55.2688, 25.2404812), (55.2688829, 25.2404738), (55.2688957, 25.2405224), (55.2689202, 25.2405847),
             (55.2688548, 25.2406185), (55.268828, 25.2406344), (55.2688488, 25.2406583)]
    g = [[round(x, 6), round(y, 6)] for x, y in guest]
    g.append(g[0])
    p.append(part(g, 0, 5.0))

    o = [s.ring(ring), u.circle(0, 0, 13.8), g]
    # Its mark: the long south-west front, the roof sweeping up from the west tip and curling down at the east end,
    # the glass under it and the lower plate running into the ground.
    mark = ['......####.',
            '..########.',
            '#########.#',
            '.#.......##',
            '.#.......#.',
            '###......#.',
            '..#######..']
    # Seen from the lawn to the south-west, as in the photographs: the camera looks north-north-east at the long front.
    return {'o': o, 'p': p, 'v': 32, 'g': mark}
