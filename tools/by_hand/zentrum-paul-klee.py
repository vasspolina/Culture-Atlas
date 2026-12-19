"""Zentrum Paul Klee, Monument im Fruchtland 3, Bern (Renzo Piano Building Workshop with arb Architekten; 2002-2005).

Three steel-ribbed hills in a row along the A6 motorway, joined by a low glazed street along their west side. The
roof of each hill is an arch across the row, a wave that runs down to the ground between the hills, and it falls
eastwards from the glazed main facade until it meets the raised ground of the field.

Sources: the Fondazione Renzo Piano project sheet (height 16.32 m; north hill five floors, middle and south two;
main facade elevation 4.70.30; cross-sections of the north and middle hills; roof plan 5.04.02), SWISSIMAGE aerial
tiles from swisstopo, and OpenStreetMap way 248205594 (named Zentrum Paul Klee), whose outline follows the clad
roofs in the aerial and is kept here as it is. Published: the north hill's 16.32 m. Estimated from the facade
elevation, scaled by the rib spans measured on the aerial (about 70, 50 and 42 m): the middle hill 14.5 m, the south
hill 12.3 m, the glazed street 4.7 m. Estimated from the cross-sections: the roof falls to about 0.55 of its height
at the clad roof's east edge. The open ribs beyond the cladding are left out.

`along` runs up the row from the south hill to the north (bearing 352); `out` runs east, away from the motorway and
the main facade (at out = -36 to -41) into the field.
"""
import math


def draw(h):
    s = h.site(352)
    part = h.part
    # OpenStreetMap's outline (way 248205594), as (along, out) in this frame.
    ring = [(-47.9, -39.2), (-46.7, -37.0), (-46.0, -34.6), (-45.4, -32.3), (-44.9, -30.4), (-27.7, -28.8),
            (-26.6, -30.8), (-25.4, -32.9), (-24.1, -35.0), (-23.0, -37.1), (-9.2, -35.4), (3.6, -36.3), (4.4, -34.2),
            (5.5, -31.9), (6.4, -29.6), (7.6, -26.9), (18.5, -27.6), (28.6, -28.3), (29.5, -30.4), (30.6, -32.8),
            (31.6, -35.1), (32.5, -37.1), (52.1, -37.2), (68.7, -40.8), (70.3, -38.6), (71.5, -36.8), (73.0, -34.7),
            (74.3, -32.7), (74.6, -30.5), (75.3, -25.5), (75.9, -20.8), (76.6, -15.7), (77.3, -10.9), (77.9, -5.8),
            (78.3, -3.4), (77.9, -0.9), (77.1, 4.3), (76.3, 9.6), (75.5, 14.7), (74.6, 20.0), (73.8, 25.0),
            (73.3, 27.6), (41.6, 31.1), (39.9, 26.1), (38.3, 21.3), (36.7, 16.4), (35.0, 11.6), (33.3, 6.5),
            (31.6, 1.5), (30.8, -0.8), (30.4, -5.9), (30.0, -10.9), (29.6, -15.8), (29.1, -21.6), (7.7, -20.4),
            (8.0, -7.8), (8.2, -0.4), (8.2, 1.7), (7.1, 7.2), (6.1, 12.2), (5.0, 17.3), (4.0, 22.3), (2.9, 27.4),
            (1.8, 32.9), (-21.0, 32.4), (-22.4, 26.8), (-23.6, 21.8), (-24.8, 16.8), (-26.1, 11.5), (-27.4, 6.4),
            (-28.6, 1.4), (-28.9, -1.2), (-28.7, -6.2), (-28.5, -11.2), (-28.3, -16.1), (-28.0, -21.2), (-27.9, -24.0),
            (-45.3, -25.4), (-45.8, -20.5), (-46.3, -15.2), (-46.8, -10.3), (-47.0, -8.0), (-49.0, -3.2), (-51.0, 1.8),
            (-52.9, 6.6), (-54.9, 11.6), (-55.8, 16.3), (-56.4, 19.1), (-71.2, 17.3), (-72.1, 12.0), (-73.0, 6.7),
            (-73.8, 1.6), (-74.7, -3.8), (-74.2, -8.5), (-73.6, -13.6), (-73.0, -18.6), (-72.4, -23.6),
            (-71.8, -28.5), (-71.2, -33.5), (-69.5, -35.6), (-66.4, -39.5), (-64.7, -41.6), (-56.2, -40.0)]
    i = {pt: n for n, pt in enumerate(ring)}
    def cut(a, b):
        return ring[i[a]:i[b] + 1]
    north = cut((28.6, -28.3), (29.1, -21.6))
    middle = cut((7.7, -20.4), (-27.9, -24.0)) + cut((-27.7, -28.8), (7.6, -26.9))
    south = cut((-45.3, -25.4), (-56.2, -40.0)) + cut((-47.9, -39.2), (-44.9, -30.4))
    p = []
    # The glazed street along the west side, where it runs between the hills.
    street = 4.7
    p.append(part(s.ring([(7.6, -26.9), (18.5, -27.6), (28.6, -28.3), (29.1, -21.6), (7.7, -20.4)]), 0, street))
    p.append(part(s.ring([(-44.9, -30.4), (-27.7, -28.8), (-27.9, -24.0), (-45.3, -25.4)]), 0, street))

    def span(poly, o):
        """Where the line out = o crosses a hill's clad outline: (lowest along, highest along), or None."""
        xs = []
        for (a1, o1), (a2, o2) in zip(poly, poly[1:] + poly[:1]):
            if (o1 <= o < o2) or (o2 <= o < o1):
                xs.append(a1 + (a2 - a1) * (o - o1) / (o2 - o1))
        return (min(xs), max(xs)) if len(xs) >= 2 else None

    def hill(poly, c, w, top, levels, ow):
        """One hill: the clad outline up to the street's height, then slices of the wave above it; ow: the main facade."""
        p.append(part(s.ring(poly), 0, levels[0]))
        oe = max(q[1] for q in poly)
        def height(o):       # the crown, falling eastwards to 0.55 of itself
            return top * (1 - 0.45 * (o - ow) / (oe - ow))
        for z0, z1 in zip(levels, levels[1:]):
            zm = (z0 + z1) / 2
            left, right = [], []
            n = 40
            for k in range(n + 1):
                o = ow + 0.3 + (oe - ow - 0.6) * k / n
                hgt = height(o)
                if hgt <= zm:
                    break
                hw = w / 2 * math.acos(2 * zm / hgt - 1) / math.pi
                sp = span(poly, o)
                if not sp:
                    continue
                a0, a1 = max(c - hw, sp[0]), min(c + hw, sp[1])
                if a1 - a0 < 1.0:
                    continue
                left.append((a0, o))
                right.append((a1, o))
            if len(left) >= 2:
                p.append(part(s.ring(left + right[::-1]), z0, z1))

    # The north hill: auditorium, Creaviva and conference rooms, the tallest at 16.32 m.
    hill(north, 53.0, 70.0, 16.32, [4.0, 6.5, 9.0, 11.0, 12.8, 14.3, 15.5, 16.32], -37.4)
    # The middle hill: the collection's galleries.
    hill(middle, -9.0, 50.0, 14.5, [4.0, 6.5, 8.8, 10.8, 12.4, 13.6, 14.5], -35.4)
    # The south hill: research and offices.
    hill(south, -57.0, 42.0, 12.3, [4.0, 6.2, 8.2, 9.9, 11.2, 12.3], -40.1)

    o = s.ring(ring)
    # Its mark: the three waves seen from the motorway, falling from north to south.
    mark = ['.###.......',
            '#####.##...',
            '#####.##.#.',
            '#####.####.',
            '###########']
    # The camera looks east at the glazed main facade, the view from the motorway and the Monument im Fruchtland.
    return {'o': [o], 'p': p, 'v': 82, 'g': mark}
