"""Jehangir Art Gallery, Kala Ghoda, Mumbai (Durga Bajpai for G. M. Bhuta & Associates, opened 21 January 1952).

OpenStreetMap (way 206808197, "Jehangir Art Gallery") outlines the building as an L about 12.5 m wide: a straight
leg some 37 m long along Mahatma Gandhi Road (its west wall on the road), which bends at its north end and runs on
north-east, behind the trees in front of the Chhatrapati Shivaji Maharaj Vastu Sangrahalaya, for about 30 m. The
outline agrees with the roofs on aerial imagery (Esri World Imagery) where the trees leave them visible, and it is kept.
Photographs (Wikimedia Commons, "JAG From Outside.jpg", "Jehangir Art Gallery,Fort,Mumbai.jpg", "Jehangir Art Gallery
illuminated.jpg", "Terrace gallery of Jehangir Art Gallery, Mumbai.jpg") show a stone-clad two-storey front, curved,
with the name along the parapet and the wavy cantilevered concrete canopy over the entrance steps; to its north-east a
taller blank wall with pilasters (the hall, seen on the aerial image as the high block in the north-east leg); and on
the roof the Terrace Gallery, a low curved pavilion. No heights are published: all are estimates from the photographs,
scaled by people, the steps and a bus: front block and road leg 10.5 m to the parapet, the canopy at about 4.5 to
5 m and some 3 m deep, the hall 14 m, the low end block at the north-east tip 8 m, the Terrace Gallery 3.5 m above
the roof. Where the entrance sits on the curve and the Terrace Gallery's extent on the road leg are read from the
photographs and the aerial image and are approximate.

`along` runs north and `out` east, from the outline's north-east tip (OSM node 1, the origin); the road leg lies at
out = -26 to -13.7, along = -68 to -33.
"""


def _clip(poly, f):
    """The part of a polygon (along, out) where f(point) >= 0, f linear."""
    res = []
    n = len(poly)
    for i in range(n):
        p, q = poly[i], poly[(i + 1) % n]
        fp, fq = f(p), f(q)
        if fp >= 0:
            res.append(p)
        if (fp >= 0) != (fq >= 0):
            t = fp / (fp - fq)
            res.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return res


def draw(h):
    s = h.site(0, 18.9275912, 72.8317943)
    part = h.part
    plan = [(0, 0), (-5.8, -10.4), (-13.9, -20.5), (-18.7, -24.5), (-24.1, -26.0), (-30.8, -26.3), (-68.3, -26.0),
            (-68.0, -13.6), (-33.5, -13.9), (-20.0, 4.1), (-11.4, 9.4), (-4.2, 10.2), (-0.4, 7.8)]
    outline = [s.ring(plan)]
    # Position along the north-east leg (bearing about 53 degrees), from its inner corner.
    def t(p):
        return (p[0] + 33.5) * 0.602 + (p[1] + 13.9) * 0.799
    north = lambda p: p[0] + 31.5
    south = lambda p: -(p[0] + 31.5)
    road_leg = _clip(plan, south)
    bend = _clip(_clip(plan, north), lambda p: 8.5 - t(p))
    hall = _clip(_clip(_clip(plan, north), lambda p: t(p) - 8.5), lambda p: 26.0 - t(p))
    tip = _clip(_clip(plan, north), lambda p: t(p) - 26.0)
    p = []
    p.append(part(s.ring(road_leg), 0, 10.5))
    p.append(part(s.ring(bend), 0, 10.5))
    p.append(part(s.ring(hall), 0, 14.0))
    p.append(part(s.ring(tip), 0, 8.0))
    # The Terrace Gallery on the road leg's roof, a low pavilion under a shallow roof.
    p.append(part(s.ring([(-58.0, -21.5), (-36.0, -21.5), (-31.0, -19.0), (-31.0, -15.0), (-58.0, -15.0)]),
                  10.5, 14.0, 0.8, 'hipped'))
    # The wavy canopy over the entrance, cantilevered about 3 m out from the curved front: scallops as short pieces.
    front = [(-31.0, -26.3), (-27.5, -26.3), (-24.1, -26.0), (-21.3, -25.3), (-18.7, -24.5), (-16.3, -22.6)]
    for (a0, o0), (a1, o1) in zip(front, front[1:]):
        da, do = a1 - a0, o1 - o0
        L = (da * da + do * do) ** 0.5
        na, no = do / L, -da / L   # outward, to the west and north-west
        quad = [(a0, o0), (a1, o1), (a1 + 3.0 * na, o1 + 3.0 * no), (a0 + 3.0 * na, o0 + 3.0 * no)]
        p.append(part(s.ring(quad), 4.5, 5.1))
    # Its mark: the parapet with the name, the scalloped canopy, the door under it.
    mark = ['###########',
            '#.........#',
            '###########',
            '###########',
            '#.##.##.###',
            '#.........#',
            '#...###...#',
            '#...#.#...#',
            '#...#.#...#']
    # Seen from Mahatma Gandhi Road and the Kala Ghoda corner, looking east-south-east at the entrance front.
    return {'o': outline, 'p': p, 'v': 110, 'g': mark}
