"""Kröller-Müller Museum, Houtkampweg 6, Otterlo, in the Hoge Veluwe National Park (Henry van de Velde, opened
13 July 1938; additions by Van de Velde in 1953; extension by Wim Quist, first phase 1971, completed 1977).

The record stands for the whole museum building, which OpenStreetMap maps as one multipolygon (relation 3629288,
"Kröller-Müller Museum", from the Dutch BAG register, no heights): a footprint about 230 m across, with two courts.
Its outline is kept here, cut into parts by height. Positions and the split into parts come from that outline and
from the Esri World Imagery aerial (leaf-off, low sun), which matches the outline to a few metres. Photographs seen:
Wikimedia Commons "20160906 Kroller-Muller Museum" and "2019-02-24 Kröller-Müller Museum 01" to "05": the closed
brown-brick front of Van de Velde's building seen across the lawn with Mark di Suvero's red K-piece in front, and a
glass corridor of Quist's wing among the trees.

What is drawn:
- Van de Velde's building, to the south-west: a long, almost windowless brick range running west-south-west to
  east-north-east. In the middle is a taller block round a cross-shaped court, which the aerial shows by its stepped
  shadow on the lawn. At its east end stand a wider skylit hall and a hall with a polygonal end. The aerial shows that
  hall's flat white roof; it is probably part of the 1953 additions, but that is not established.
- Quist's wing and the later buildings (flat roofs, glass, white trim): a low arm runs north from the old building
  into the sculpture garden, made of glass corridors and dark-roofed gallery blocks, and ends in a large square hall
  with a glazed roof. East of the old building is a skylit gallery block round a small court. Behind it are a dark
  office and workshop range, a service block, and a corridor to a second square hall with a glazed roof, to the
  south-east. The aerial shows the north hall about 38 m square. The OpenStreetMap outline covers only its western 21 m,
  so the hall is drawn from the aerial.
Not drawn: Rietveld's Sonsbeek pavilion stands in the sculpture garden about 90 m north-east of the arm, apart
from the museum. The planned extension, mostly underground and not yet built (construction from 2027), is not drawn.

Published: none of the heights. Estimated from the photographs (the brick front is about four people high) and the
aerial's shadows: the brick ranges 7 m, the block round the court 10 m, the east halls 8 to 8.5 m, the square glazed
halls 9 m, Quist's gallery blocks 5 to 7 m, the corridors 4.5 m.

Frame: h.site(65) at the pin. `along` runs east-north-east with the old building's long front; `out` runs
south-south-east, square to it. The old building's lawn front is at about out = 27 to 36, the north hall at out = -80.
"""

# OpenStreetMap's outline (relation 3629288, outer way 271882222) as (along, out) in metres from the pin.
OUTER = [(-143.7, 31.7), (-134.4, 31.9), (-134.5, 34.9), (-109.4, 35.3), (-109.3, 30.7), (-104.6, 30.8), (-104.5, 26.5),
         (-88.0, 26.8), (-88.0, 30.8), (-83.4, 30.9), (-83.4, 35.6), (-58.8, 36.2), (-58.7, 33.0), (-48.8, 33.2),
         (-49.3, 38.8), (-31.2, 39.2), (-31.4, 50.7), (-6.7, 51.2), (-5.8, 7.7), (-13.5, 7.5), (-13.5, 4.9), (-13.4, 2.6),
         (-5.7, 2.8), (-5.1, -22.4), (-26.8, -22.8), (-26.4, -45.1), (-5.2, -44.6), (-5.3, -42.3), (2.5, -42.1),
         (2.7, -58.4), (10.7, -57.8), (10.8, -64.4), (11.2, -81.0), (32.2, -80.5), (31.8, -64.0), (31.5, -50.6),
         (31.4, -43.5), (23.4, -43.7), (22.9, -21.5), (17.5, -21.7), (17.1, -0.0), (9.1, -0.2), (8.4, 21.9), (4.9, 21.8),
         (-2.0, 21.7), (-2.6, 53.1), (-1.6, 53.2), (-1.8, 63.9), (2.0, 64.0), (1.8, 72.2), (9.7, 72.7), (9.5, 83.7),
         (12.4, 83.8), (11.9, 108.6), (0.3, 108.3), (-0.4, 141.6), (7.4, 141.8), (7.2, 147.4), (33.0, 147.9),
         (32.5, 172.9), (6.3, 172.2), (6.7, 155.6), (-4.1, 155.3), (-3.9, 146.9), (-7.4, 146.8), (-7.0, 124.5),
         (-20.1, 124.2), (-19.9, 114.2), (-65.8, 113.1), (-66.2, 133.4), (-85.6, 133.0), (-85.2, 112.9), (-79.0, 113.1),
         (-78.6, 96.6), (-75.9, 96.6), (-75.7, 92.7), (-70.6, 92.9), (-70.7, 96.7), (-17.2, 97.9), (-16.6, 68.6),
         (-21.9, 68.4), (-21.5, 54.7), (-32.6, 54.0), (-32.9, 62.8), (-31.2, 62.9), (-32.6, 83.6), (-35.9, 87.0),
         (-45.8, 86.8), (-49.4, 83.3), (-49.3, 76.0), (-49.7, 75.9), (-49.4, 62.8), (-69.5, 62.5), (-69.3, 52.7),
         (-83.7, 52.3), (-83.8, 57.3), (-88.4, 57.1), (-88.5, 61.4), (-105.2, 60.9), (-105.2, 56.7), (-109.9, 56.5),
         (-109.8, 51.9), (-124.0, 51.7), (-124.2, 60.5), (-139.4, 60.2), (-139.3, 54.5), (-144.2, 54.4)]

# The north hall, from the aerial (OpenStreetMap has only its western part).
NORTH_HALL = (11.0, 49.0, -80.4, -43.0)

# Zones (along0, along1, out0, out1) and their heights; each part is the outline clipped to its zone. The courts are
# left open by cutting the zones round them.
ZONES = [
    # Van de Velde's building
    ([(-150, -112, 20, 66)], 7.0),                                     # west wing
    ([(-112, -80, 20, 32.8), (-112, -80, 54.2, 66),                    # the taller block round the cross-shaped court
      (-112, -105.9, 32.8, 54.2), (-84.3, -80, 32.8, 54.2),
      (-105.9, -100.5, 32.8, 38.3), (-105.9, -101, 48.6, 54.2),
      (-89.9, -84.3, 32.8, 38.7), (-90.1, -84.3, 49.4, 54.2)], 10.0),
    ([(-80, -71, 20, 66)], 7.0),                                       # east wing
    ([(-71, -51, 20, 66)], 8.5),                                       # wide skylit hall at the east end
    ([(-51, -30, 30, 90)], 8.0),                                       # the hall with the polygonal end
    # Quist's wing and the later buildings
    ([(-30, 0, 23, 66)], 5.0),                                         # link and the glass corridor north
    ([(-14, 10, 1.5, 23)], 5.0),                                       # the arm: gallery blocks
    ([(-7, 24, -21, 1.5)], 5.0),
    ([(-30, -4, -46, -21)], 6.0),
    ([(-4, 24, -44, -21)], 5.5),
    ([(-4, 10.6, -59, -44)], 5.0),
    ([(-22, 14, 66, 88.6), (-18.5, -10.5, 88.6, 100.3),                # skylit block round the east court
      (0.7, 14, 88.6, 100.3), (-18.5, 14, 100.3, 108)], 7.0),
    ([(-80, -18.5, 92, 112.5), (-66, -18.5, 112.5, 126),               # office and workshop range
      (-18.5, -3, 108, 124)], 7.0),
    ([(-90, -66, 112.5, 135)], 6.0),                                   # service block to the south-west
    ([(-3, 14, 108, 124), (-8, 14, 124, 147.2), (-8, 6.9, 147.2, 156)], 4.5),      # corridor to the south-east
    ([(6.9, 35, 147.2, 175)], 9.0),                                    # south-east hall, glazed roof
]


def clip(poly, a0, a1, o0, o1):
    """The polygon cut to a box (Sutherland-Hodgman; the box is convex)."""
    for axis, lim, keep_above in ((0, a0, True), (0, a1, False), (1, o0, True), (1, o1, False)):
        out = []
        n = len(poly)
        for i in range(n):
            p, q = poly[i], poly[(i + 1) % n]
            pin = (p[axis] >= lim) if keep_above else (p[axis] <= lim)
            qin = (q[axis] >= lim) if keep_above else (q[axis] <= lim)
            if pin:
                out.append(p)
            if pin != qin:
                t = (lim - p[axis]) / (q[axis] - p[axis])
                out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
        poly = out
        if not poly:
            break
    return poly


def tidy(poly):
    """Drops the doubled-back edges that clipping a concave outline leaves along the box's sides."""
    pts = list(poly)
    changed = True
    while changed and len(pts) >= 3:
        changed = False
        for i in range(len(pts)):
            p, q, r = pts[i - 1], pts[i], pts[(i + 1) % len(pts)]
            if abs((q[0] - p[0]) * (r[1] - q[1]) - (q[1] - p[1]) * (r[0] - q[0])) < 0.02:
                del pts[i]
                changed = True
                break
    return pts


def area(poly):
    return abs(sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1]
                   for i in range(len(poly)))) / 2


def draw(h):
    s = h.site(65)
    part = h.part
    p = []
    for boxes, top in ZONES:
        for box in boxes:
            piece = tidy(clip(OUTER, *box))
            if len(piece) >= 3 and area(piece) > 1.0:
                p.append(part(s.ring([(round(a, 2), round(o, 2)) for a, o in piece]), 0, top))
    a0, a1, o0, o1 = NORTH_HALL
    p.append(part(s.box(a0, a1, o0, o1), 0, 9.0))
    o = [s.ring(OUTER), s.box(a0, a1, o0, o1)]
    # Its mark: the closed brick front seen across the lawn, the taller middle block over the long low range.
    mark = ['...#####...',
            '...#####...',
            '###########',
            '###########',
            '###########']
    # Seen from the lawn and the sculpture garden in front of Van de Velde's front: the camera looks south-south-east.
    return {'o': o, 'p': p, 'v': 155, 'g': mark}
