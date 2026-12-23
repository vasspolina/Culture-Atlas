"""SITE Santa Fe, 1606 Paseo de Peralta, in the Railyard: a former beer warehouse (concrete block in adobe dress)
turned into galleries by Richard Gluckman in 1995, renovated and extended by SHoP Architects in 2017, who filled the
inner corner of the L-shaped plan, pushed the building out to Paseo de Peralta and wrapped the street corner in a
long wedge of folded, perforated aluminium that ends in an open prow over the entry plaza at the east corner.

Sources: OpenStreetMap way 207798524 (named SITE Santa Fe; outline only, two parts at one height of 8 m), Esri World
Imagery of the site, the SHoP ground-floor plan and the Gluckman/SHoP photographs published by ArchDaily (2018), and
the Metropolis (2017) and Pasatiempo (2016) descriptions: about 10,000 to 14,000 sq ft added, no added height at the
rear, the prow cantilevering more than 50 ft.

The mapped outline matches the aerial view and the plan (its notch at the east corner is the entry plaza under the
open prow), so it is kept; the prow's point is taken from the aerial view, where its dark roof triangle reaches about
47 m east of the north corner along Paseo de Peralta. Published: the plan form and the prow's cantilever. Estimated
from the photographs (people and cars for scale): the main gallery block 8.5 m, the south-west wing 6 m with two
raised roof bands, the 2017 lobby and cafe 5 m (with the roof deck reached by the stair under the prow), and the
aluminium wedge rising from about 6.5 m at the north corner to 11 m at the prow, its underside lifting from 1 m to
4.5 m over the glazed entrance.

`along` runs north-east (bearing 37) with Callejon and the rail line, on the building's long north-west side;
`out` runs south-east towards the Railyard Park. The origin is the north corner, where Callejon meets Paseo de
Peralta. The wedge is laid out in a second frame from the same corner along Paseo de Peralta (bearing 91.8, `p`
along the street, `d` inward to the south). The pin stands on the main gallery block.
"""

N_LAT, N_LON = 35.681661, -105.949782   # the north corner (OpenStreetMap)
TIP = 47.2                               # the prow's point, along Paseo de Peralta from the north corner


def clip(poly, p0, p1):
    """The part of a polygon (p, d) between p0 and p1."""
    for lo, keep in ((p0, lambda q: q[0] >= p0), (p1, lambda q: q[0] <= p1)):
        out = []
        for i, a in enumerate(poly):
            b = poly[(i + 1) % len(poly)]
            if keep(a):
                out.append(a)
            if keep(a) != keep(b):
                t = (lo - a[0]) / (b[0] - a[0])
                out.append((lo, a[1] + t * (b[1] - a[1])))
        poly = out
    return poly


def draw(h):
    s = h.site(37, N_LAT, N_LON)
    t = h.site(91.8, N_LAT, N_LON)
    part = h.part
    osm = [[-105.949782, 35.681661], [-105.949429, 35.68164], [-105.949472, 35.681597], [-105.949346, 35.681519],
           [-105.949743, 35.681163], [-105.949908, 35.681005], [-105.950188, 35.681], [-105.950187, 35.681018],
           [-105.950254, 35.681059], [-105.950248, 35.681064], [-105.950301, 35.681097]]
    pts = [s.of(q) for q in osm]
    # The ground covered: the mapped outline with the plaza under the prow added.
    tip = s.of(t.at(TIP, 0))
    outline = s.ring(pts[:1] + [pts[1], tip, pts[3]] + pts[4:])
    p = []
    # The main gallery block, the old warehouse's tall hall.
    p.append(part(s.ring([(0, 0), (-40.0, -0.2), pts[4], (-1.0, 40.0)]), 0, 8.5))
    # The south-west wing: offices, workshop, the multipurpose hall; two raised bands on its roof.
    p.append(part(s.ring([(-40.0, -0.2), pts[10], pts[9], pts[8], pts[7], pts[6], pts[5], pts[4]]), 0, 6.0))
    p.append(part(s.box(-73.0, -44.0, 3.0, 5.5), 6.0, 7.5))
    p.append(part(s.box(-70.0, -46.0, 8.0, 10.0), 6.0, 7.3))
    # The 2017 addition at the street corner: lobby, cafe, SITE Lab, with the roof deck.
    p.append(part(s.ring([(0, 0), pts[1], pts[2], pts[3], (-1.0, 40.0)]), 0, 5.0))

    # The aluminium wedge along Paseo de Peralta, in slices rising to the east: a screen 1.5 m deep, then the prow,
    # a triangle reaching back to the south-east wall at the point.
    def top(x):
        return round(6.5 + 4.5 * x / TIP, 2)

    def under(x):
        return round(1.0 + 3.5 * x / TIP, 2)
    band = [(0, 0), (26.0, 0), (26.0, 1.5), (0, 1.5)]
    prow = [(26.0, 0), (TIP, 0), (36.8, 15.2), (26.0, 1.5)]
    cuts = [0, 6, 12, 18, 23, 26, 30, 34, 38, 42, TIP]
    for x0, x1 in zip(cuts, cuts[1:]):
        poly = clip(band if x1 <= 26 else prow, x0, x1)
        if len(poly) < 3:
            continue
        mid = (x0 + x1) / 2
        hi = top(x1)
        p.append([[t.ring(poly)], under(mid), hi, round(hi - top(x0), 2), 'skillion', 271.8, 0])
    return {
        'o': [outline],
        'p': p,
        'v': 200,
        'g': [
            '##.........',
            '####.......',
            '######.....',
            '#.######...',
            '.#.#######.',
            '..#..######',
            '...#...####',
        ],
    }
