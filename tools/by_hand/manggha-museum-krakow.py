"""Manggha Museum of Japanese Art and Technology, Krakow (Arata Isozaki with Krzysztof Ingarden, Jacek Ewy and JET
Atelier, 1993-1994).

A long low building of sandstone on the river bank under one waving roof: two sheets of metal that part along a curved
line, the western one lifted over the eastern so that a glazed crescent opens between them, and a third, lower sheet
over the entrance. From fourteen photographs from every side (archiweb.cz) and the view from above (Esri World
Imagery), which shows the curves of the roof.

Measured: the outline and the terrace (OpenStreetMap, ways 233371578 and 1286609603); the line where the roofs part,
from above. No height was found published. Those here are estimates, scaled from doors, railings and parasols in the
photographs: walls from 6 to 10 m, the high points of the roof at 10.5; which end of each wave is high and which low is
as photographed. The ground, which falls to the river, is drawn flat. The new building across the forecourt is left out.

`along` runs south-southeast with the road and `out` toward it, away from the river, from the pin.
"""


def lerp(t, x):
    for (x0, y0), (x1, y1) in zip(t, t[1:]):
        if x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return t[-1][1]


def wave(t, x):
    """As lerp, eased at each point, so the edge swells and dips instead of folding."""
    for (x0, y0), (x1, y1) in zip(t, t[1:]):
        if x <= x1:
            u = (x - x0) / (x1 - x0)
            return y0 + (y1 - y0) * u * u * (3 - 2 * u)
    return t[-1][1]


# Seen from above, `along` to `out`: the edge to the road, the line where the roofs part, the edge to the river.
ROAD = [(-43.5, -9.1), (-25.9, -9.1), (-20.6, -8.6), (-16.5, -7.3), (-12.1, -5.2), (-9.6, -3.4), (0, 4.3), (3, 6.2), (6.7, 7.8),
        (10.5, 8.8), (14.7, 9.2), (29.3, 9)]
PART = [(-43.5, -20), (-36, -22), (-27.8, -23), (-20, -22), (-13.1, -20), (-1, -14.1), (10.6, -6.7), (20, -.6), (29.3, 4.9)]
RIVER = [(-43.5, -21.9), (-36.6, -26.8), (-32.7, -29), (-29.7, -29.5), (-26.3, -28.8), (-21.3, -27.1), (-17.4, -27.7), (-13.6, -30.7),
         (-11.3, -31.3), (-9.7, -30.5), (29.3, -2.4)]
# Heights along the same lines: the wall to the road; the western sheet and the eastern where they part; the river edge.
Z_ROAD = [(-43.5, 7.2), (-27, 7.8), (-9, 6.2), (3, 7), (29.3, 10.2)]
Z_WEST = [(-43.5, 8.2), (-26, 9), (-13, 8.2), (8, 10.5), (29.3, 10.4)]
Z_EAST = [(-43.5, 8), (-26, 7.2), (-12, 8), (3, 7), (29.3, 10.2)]
Z_RIVER = [(-43.5, 8), (-25, 6.6), (-10.5, 8.6), (8, 6), (29.3, 10)]


def draw(h):
    s = h.site(158.6)
    part = h.part
    cuts = [-43.5, -37, -31, -25, -19, -13, -7, -1, 5, 11, 17, 23, 29.3]
    p = []

    def strip(edge0, edge1, z, a0, a1, base=0):
        """A slice of roof and what stands under it, sloping along the building from z(a0) to z(a1)."""
        ring = s.ring([(a0, edge0(a0)), (a1, edge0(a1)), (a1, edge1(a1)), (a0, edge1(a0))])
        z0, z1 = round(z(a0), 2), round(z(a1), 2)
        hi, lo = max(z0, z1), min(z0, z1)
        if hi - lo < .08:
            return [[ring], base, hi, 0, '', None, 0]
        return [[ring], base, hi, round(hi - lo, 2), 'skillion', 158.6 if z1 < z0 else 338.6, 0]

    road, cut, river = (lambda t: (lambda a: lerp(t, a)))(ROAD), (lambda a: lerp(PART, a)), (lambda a: lerp(RIVER, a))
    mid = lambda a: (road(a) + cut(a)) / 2
    for a0, a1 in zip(cuts, cuts[1:]):
        # West of the parting line: an outer strip that follows the wall, an inner one lifted over the eastern sheet.
        p.append(strip(road, mid, lambda a: .7 * wave(Z_ROAD, a) + .3 * wave(Z_WEST, a), a0, a1))
        p.append(strip(mid, cut, lambda a: wave(Z_WEST, a), a0, a1))
        # East of it, down to the river.
        p.append(strip(cut, river, lambda a: (wave(Z_EAST, a) + wave(Z_RIVER, a)) / 2, a0, a1))
    # The terrace of the cafe over the river, with its stone wall.
    edge = [(a, o) for a, o in RIVER if a < -9.6]
    p.append(part(s.ring(edge + [(-9.7, -33.5), (-43.5, -33.6)]), 0, 3))
    # The south end: the open stair below the prow.
    p.append(part(s.ring([(29.3, 9), (34, 9), (32.3, -.3), (29.3, -2.4)]), 0, 3))
    # The porch over the doors, on the road side.
    p.append(part(s.box(-30, -21, -9.2, -7.6), 4.2, 5))
    o = s.ring([(-43.5, -33.6), (-9.8, -33.5), (-9.7, -30.5), (29.4, -2.4), (32.3, -.3), (34, 9)] + ROAD[::-1])
    # From the river: the two waves of the roof over the long stone wall.
    mark = ['...........',
            '.......##..',
            '.##..######',
            '########..#',
            '..####..###',
            '###..######',
            '###########',
            '###########']
    return {'o': [o], 'p': p, 'v': 235, 'g': mark}
