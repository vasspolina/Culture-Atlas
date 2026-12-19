"""Denver Art Museum, 100 West 14th Avenue Parkway: the Lanny & Sharon Martin Building (Gio Ponti with James Sudler
Associates, 1971, the former North Building; renovated 2021 by Machado Silvetti and Fentress), the Sie Welcome Center
(Machado Silvetti and Fentress, 2021) and the Frederic C. Hamilton Building (Daniel Libeskind with Davis Partnership,
2006) across West 13th Avenue, joined by a bridge over the street.

The Clyfford Still Museum south-west of the Hamilton Building and the Byers-Evans House in the Martin Building's
south-west corner are separate records and buildings, and are left out.

Sources: OpenStreetMap (the Martin Building's outline with the Sie Welcome Center's east side and the bridge, its
towers and podium as parts, all at 5 to 23 m; the Hamilton Building's outline at one height of 23 m with the prow at
26 m); the Esri aerial view (the Sie Welcome Center's oval and the Hamilton Building's roof planes, read off a 10 m grid
and moved back for the lean of tall roofs in that picture, about 0.24 m east and 0.16 m south per metre of height, as
measured on the Central Library and the Clyfford Still Museum); photographs on Wikimedia Commons: "Denver Art Museum -
Martin Building 01.jpg" and "02.jpg" (the towers from 13th Avenue and Bannock Street), "Denver Art Museum - Sie Welcome
Center 01.jpg" (from 13th Avenue), "Denver Art Museum Denver Colorado 2024.jpg" (the prow standing over the Sie
Welcome Center's roof, seen from the north), "Denver Art Museum - Frederic C. Hamilton building. View from
north-east.jpg", "Denver Art Museum (54940437051).jpg" (the prow over 13th Avenue) and "South-east view of Denver Art
Museum - Frederic C. Hamilton building.jpg" (the overhangs on the east side).

Published: the Martin Building has seven storeys and 210,000 sq ft, in two joined square towers; the Sie Welcome Center
has two storeys, its upper glass 25 ft (7.6 m) high; the Hamilton Building has four storeys, and its prow reaches out
over the street with its point about 100 ft (30 m) above it (Wikipedia, Architect magazine). Estimated: the towers
40 m to the top of the crenellated parapet (from the photographs against the Byers-Evans House and the lean of the roof
in the aerial view; OpenStreetMap's 8.5 to 23 m are too low for seven gallery storeys), the podium 8 m, the link beside
the Byers-Evans House 10 m, the Sie Welcome Center 5 m to its canopy and 14 m to its roof, the bridge 6 to 10 m; the
Hamilton Building's shards 18 to 24 m, its prow rising from 22 m at its root to 30 m at the point, its underside
rising from the ground south of 13th Avenue to the point. Plans: the Martin Building's towers, podium and outline as
OpenStreetMap maps them; the Hamilton Building's outline as mapped, its prow point moved a little north-west to where
the aerial view puts it; the shards from the aerial view.

`along` runs north, `out` runs east, from 39.7370 N, 104.9895 W (on the south side of the Sie Welcome Center); the
middle of West 13th Avenue is at along = -16.5. The pin stands on the Martin Building's podium beside the towers.
"""
import math

# OpenStreetMap: the Martin Building's outline, with the Sie Welcome Center's east side and the bridge over 13th Avenue.
MARTIN = [(-104.989763, 39.737921), (-104.98959, 39.737797), (-104.989589, 39.737597), (-104.989584, 39.737593), (-104.989543, 39.737625), (-104.989502, 39.737594), (-104.989542, 39.737562), (-104.989347, 39.737403), (-104.989282, 39.73745), (-104.98917, 39.737361), (-104.989128, 39.737339), (-104.989092, 39.737311), (-104.98904, 39.737251), (-104.989024, 39.737204), (-104.989021, 39.73716), (-104.989032, 39.73712), (-104.989058, 39.737085), (-104.989089, 39.737059), (-104.989127, 39.737043), (-104.989164, 39.737035), (-104.989209, 39.737032), (-104.989312, 39.737049), (-104.989393, 39.73699), (-104.989411, 39.736981), (-104.989374, 39.736853), (-104.989417, 39.736795), (-104.989473, 39.736982), (-104.989513, 39.737023), (-104.989512, 39.73709), (-104.98958, 39.73709), (-104.989581, 39.737158), (-104.989665, 39.737157), (-104.989665, 39.737249), (-104.990087, 39.737249), (-104.990087, 39.73735), (-104.99002, 39.737409), (-104.990012, 39.737603), (-104.989933, 39.737667), (-104.990082, 39.737776), (-104.990083, 39.73787), (-104.989978, 39.73787), (-104.989842, 39.73798), (-104.989756, 39.737946), (-104.989763, 39.737921)]
# Its two towers: the north one and the south one, which meet along a short shared side.
TOWER_N = [(-104.990083, 39.73787), (-104.989978, 39.73787), (-104.989842, 39.73798), (-104.989756, 39.737946), (-104.989763, 39.737921), (-104.98959, 39.737797), (-104.98959, 39.73774), (-104.989651, 39.73774), (-104.989712, 39.73769), (-104.989833, 39.737594), (-104.989897, 39.737641), (-104.989917, 39.737656), (-104.989933, 39.737667), (-104.990082, 39.737776), (-104.990083, 39.73787)]
TOWER_S = [(-104.989712, 39.73769), (-104.989669, 39.737658), (-104.989743, 39.737599), (-104.989518, 39.737434), (-104.98952, 39.7374), (-104.989668, 39.73728), (-104.989663, 39.737276), (-104.989697, 39.737249), (-104.989835, 39.737249), (-104.989836, 39.737282), (-104.989995, 39.737395), (-104.989994, 39.737595), (-104.989917, 39.737656), (-104.989897, 39.737641), (-104.989833, 39.737594), (-104.989712, 39.73769)]
# The low podium round the towers' feet, with the lobby between them and the Sie Welcome Center.
PODIUM = [(-104.989712, 39.73769), (-104.989651, 39.73774), (-104.98959, 39.73774), (-104.989589, 39.737597), (-104.989361, 39.737414), (-104.989486, 39.737293), (-104.989515, 39.737341), (-104.989568, 39.737341), (-104.989566, 39.737179), (-104.989515, 39.737179), (-104.989512, 39.73709), (-104.98958, 39.73709), (-104.989581, 39.737158), (-104.989665, 39.737157), (-104.989665, 39.737249), (-104.990087, 39.737249), (-104.990087, 39.73735), (-104.99002, 39.737409), (-104.990012, 39.737603), (-104.989933, 39.737667), (-104.989833, 39.737594), (-104.989712, 39.73769)]
# The round entrance pavilion on the north plaza.
DRUM = [(-104.989584, 39.737593), (-104.989543, 39.737625), (-104.989502, 39.737594), (-104.989542, 39.737562), (-104.989584, 39.737593)]
# The bridge over 13th Avenue.
BRIDGE = [(-104.989512, 39.73709), (-104.989473, 39.736982), (-104.989464, 39.736954), (-104.989435, 39.736852), (-104.989417, 39.736795), (-104.989374, 39.736853), (-104.989403, 39.736954), (-104.989411, 39.736981), (-104.989447, 39.73709), (-104.989512, 39.73709)]
# OpenStreetMap: the Hamilton Building's outline.
HAMILTON = [(-104.989432, 39.736776), (-104.989429, 39.736763), (-104.989408, 39.736677), (-104.989537, 39.736352), (-104.989425, 39.736325), (-104.989355, 39.736308), (-104.989528, 39.736105), (-104.989414, 39.735952), (-104.989454, 39.735861), (-104.989398, 39.735827), (-104.98935, 39.735799), (-104.989363, 39.735785), (-104.989047, 39.735597), (-104.989021, 39.735913), (-104.98902, 39.735919), (-104.98899, 39.735918), (-104.988823, 39.735843), (-104.988911, 39.736175), (-104.988868, 39.736281), (-104.988935, 39.736356), (-104.988883, 39.736673), (-104.989035, 39.736744), (-104.989048, 39.736654), (-104.989071, 39.736723), (-104.989084, 39.736762), (-104.989113, 39.736851), (-104.989147, 39.736954), (-104.989192, 39.737091), (-104.989297, 39.736954), (-104.989374, 39.736853), (-104.989417, 39.736795), (-104.989432, 39.736776)]

LEAN = (0.16, 0.24)   # metres south and east per metre of height, by which roofs lean in the aerial view


def ring(pts):
    r = [list(p) for p in pts]
    return r if r[0] == r[-1] else r + [r[0]]


def draw(h):
    s = h.site(0, 39.7370, -104.9895)
    part = h.part
    p = []

    def roof(pts, height):
        """A roof outline read off the aerial view (north, east), moved back to stand over its walls."""
        return s.ring([(n - LEAN[0] * height, e + LEAN[1] * height) for n, e in pts])

    def oval(n, e, rn, re, k=40):
        return s.ring([(n + rn * math.cos(2 * math.pi * i / k), e + re * math.sin(2 * math.pi * i / k)) for i in range(k)])

    # The Martin Building: two joined square towers with folded corners, clad in grey glass tile, 40 m to the
    # crenellated parapet; the crenels and slots are left out.
    p.append(part(ring(TOWER_N), 0, 40.0))
    p.append(part(ring(TOWER_S), 0, 40.0))
    # The low podium round their feet and the lobby towards the Sie Welcome Center.
    p.append(part(ring(PODIUM), 0, 8.0))
    p.append(part(ring(DRUM), 0, 4.5, 2.0, 'round'))
    # The two-storey link between the Byers-Evans House and the Sie Welcome Center, which the bridge lands on.
    p.append(part(s.ring([(2.5, -13.5), (27.7, -13.5), (30.0, -6.0), (14.0, 4.0), (2.5, 2.0)]), 0, 10.0))
    # The Sie Welcome Center: a recessed glass ground floor, a thin canopy all round, and the upper glass oval.
    sn, se = 24.0, 21.5
    p.append(part(oval(sn, se, 15.5, 15.0), 0, 5.0))
    p.append(part(oval(sn, se, 20.0, 19.5), 5.0, 5.6))
    p.append(part(oval(sn, se, 18.0, 17.5), 5.6, 14.0, 0.6, 'round'))
    # The bridge over 13th Avenue, from the Hamilton Building to the link.
    p.append(part(ring(BRIDGE), 6.0, 10.0))

    # The Hamilton Building. A body at the walls' height on the mapped outline (less the prow) ...
    body = [(-36.0, 7.8), (-72.2, -3.2), (-75.2, 6.4), (-77.1, 12.4), (-99.7, -2.4), (-116.7, 7.3), (-126.8, 3.9),
            (-135.2, 11.7), (-156.2, 38.8), (-121.0, 41.0), (-128.8, 58.0), (-91.9, 50.4), (-80.1, 54.1),
            (-71.7, 48.3), (-36.4, 52.8), (-28.5, 39.8), (-30.9, 36.7)]
    p.append(part(s.ring(body), 0, 12.0))
    # ... and the titanium shards on it, each standing out over the walls below.
    p.append(part(roof([(-24.5, 30.0), (-23.4, 45.7), (-64.0, 42.5), (-65.0, 29.0)], 22.0), 0, 22.0))      # the long box on the east side
    p.append(part(roof([(-69.7, 27.3), (-78.3, 50.3), (-102.4, 38.8), (-100.1, 20.5), (-74.9, 20.5)], 18.0), 0, 18.0))  # the atrium
    p.append(part(roof([(-70.9, 10.7), (-74.3, 19.9), (-101.3, 18.2), (-97.8, 2.7)], 24.0), 0, 24.0))      # the square block
    p.append(part(roof([(-42.0, 8.0), (-44.0, 16.0), (-105.0, 0.0), (-98.0, -8.0)], 20.0), 6.0, 20.0))     # the shard to the south-west
    p.append(part(roof([(-101.3, 4.4), (-116.2, 37.7), (-152.9, 35.4), (-124.2, -0.2)], 22.0), 6.0, 22.0)) # the shard pointing south
    p.append(part(roof([(-100.7, 20.5), (-102.4, 38.8), (-88.7, 49.1), (-123.1, 52.0), (-116.2, 37.7)], 21.0), 8.0, 21.0))  # the overhang pointing south-east

    # The prow: a wedge narrowing in plan to its point over the Sie Welcome Center, its roof rising from 22 m to
    # 30 m and its underside from the ground south of 13th Avenue to the point; built in slices.
    tip, w0, e0 = (13.0, 25.0), (-38.0, 7.0), (-38.0, 37.0)
    def edge(a, n):
        t = (n - a[0]) / (tip[0] - a[0])
        return a[1] + (tip[1] - a[1]) * t
    cuts = [-38.0, -33.0, -28.0, -23.0, -18.0, -13.0, -8.0, -3.0, 1.0, 5.0, 9.0, 12.0]
    for n0, n1 in zip(cuts, cuts[1:]):
        mid = (n0 + n1) / 2
        under = max(0.0, 30.0 * (mid + 33.0) / 46.0) if mid > -33.0 else 0.0
        top = 22.0 + 8.0 * (n1 + 38.0) / 51.0
        p.append(part(s.ring([(n0, edge(w0, n0)), (n0, edge(e0, n0)), (n1, edge(e0, n1)), (n1, edge(w0, n1))]),
                      round(min(under, top - 1.5), 1), round(top, 1)))
    p.append(part(s.ring([(12.0, edge(w0, 12.0)), (12.0, edge(e0, 12.0)), tip]), 28.5, 30.0))

    mark = [
        '...........',
        '##........#',
        '##......##.',
        '##....###..',
        '##..####...',
        '##.####....',
        '#######....',
        '########...',
        '#########..',
        '##########.',
        '###########',
    ]
    return {'o': [ring(MARTIN), ring(HAMILTON)], 'p': p, 'v': 255, 'g': mark}
