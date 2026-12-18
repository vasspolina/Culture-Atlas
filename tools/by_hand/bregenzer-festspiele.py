"""Bregenzer Festspiele: the Festspiel- und Kongresshaus and the lake stage's grandstand, Platz der Wiener Symphoniker 1,
Bregenz (opened 1980; extended 1996/97 and rebuilt 2005/06 by Dietrich Untertrifaller; lake stage core 1979, renewed
2023/24).

The festival is the record; its building is the Festspielhaus, which OpenStreetMap names (way 1199391049, Wikidata
Q1408816), with the open-air grandstand of the Seebuehne built against its north side and the stage out in the lake.
The pin stands on the house, on its glazed north-south gallery. OpenStreetMap outlines the house well, in parts, but
gives no heights; the plan here is its parts (kept as rings, in metres east and north of the pin), checked against an
aerial image (Esri World Imagery), and the heights are read from the drone view over the Platz der Wiener Symphoniker
and the night view of the plaza front (Wikimedia Commons, both "copyright KongresskulturBregenz"). No heights are
published: all are estimates. The low front on the plaza has three storeys (about 11 m); the stage tower of the Grosser
Saal, a plain white box with one slot window, stands about 2.5 times as high (31 m); the hall's roof rises north from
the tower to the top of the grandstand; the grandstand fan (6,722 seats) is centred on the stage and rakes from the
water's edge up to about 17 m against the house. The stage sets change with each production and are not drawn; only
the low concrete core and the backstage building on the water are. The frame is plain east (`out`) and north (`along`).
"""
import math

OUTLINE = [(14.9, 44.2), (-6.6, 58.6), (-14.0, 63.4), (-18.7, 56.1), (-8.4, 49.4), (-7.0, 48.5), (-8.3, 43.7), (-9.7, 44.0),
           (-16.9, 46.0), (-15.9, 49.2), (-38.8, 55.8), (-44.0, 36.8), (-36.6, 34.7), (-36.8, 33.7), (-37.4, 31.6), (-52.5, 35.8),
           (-53.9, 30.8), (-58.4, 32.0), (-53.6, 49.0), (-67.3, 53.1), (-90.0, -28.1), (-76.3, -31.8), (-69.7, -8.4), (-65.1, -9.7),
           (-65.6, -11.8), (-27.7, -22.2), (-26.6, -21.2), (-7.2, -27.0), (-6.9, -63.9), (2.3, -64.1), (2.5, -41.9), (9.8, -55.4),
           (33.2, -62.0), (48.0, -36.7), (51.2, -38.5), (72.3, -3.9), (81.8, -10.1), (86.3, -3.1), (76.8, 3.4), (81.9, 11.8),
           (94.9, 15.2), (94.6, 16.7), (81.5, 13.4), (68.5, 11.4), (68.2, 16.0), (63.7, 15.5), (63.7, 25.9), (52.5, 26.3),
           (41.8, 28.2), (36.8, 29.6), (26.9, 33.1), (18.2, 38.2), (12.7, 29.2), (12.7, 30.7), (3.2, 33.2), (3.4, 42.2),
           (10.4, 37.3), (12.5, 40.5)]
ADMIN = [(-69.7, -8.4), (-76.3, -31.8), (-90.0, -28.1), (-67.3, 53.1), (-53.6, 49.0), (-58.4, 32.0)]
WERKSTATT = [(-65.1, -9.7), (-65.6, -11.8), (-27.7, -22.2), (-14.7, 25.2), (-29.4, 29.3), (-29.9, 27.7), (-37.8, 30.0),
             (-37.4, 31.6), (-52.5, 35.8), (-53.9, 30.8), (-58.4, 32.0), (-69.7, -8.4)]
NORTH_BOX = [(-28.8, 31.5), (-28.5, 32.4), (-21.7, 30.5), (-18.9, 39.5), (-17.7, 43.5), (-16.9, 46.0), (-15.9, 49.2),
             (-38.8, 55.8), (-44.0, 36.8), (-36.6, 34.7), (-36.8, 33.7)]
NORTH_LINK = [(-28.8, 31.5), (-36.8, 33.7), (-37.4, 31.6), (-37.8, 30.0), (-29.9, 27.7), (-29.4, 29.3)]
NORTH_STAIR = [(-16.9, 46.0), (-9.7, 44.0), (-8.3, 43.7), (-10.1, 37.1), (-18.9, 39.5), (-17.7, 43.5)]
MIDDLE = [(-29.4, 29.3), (-28.8, 31.5), (-28.5, 32.4), (-21.7, 30.5), (-18.9, 39.5), (-10.1, 37.1), (-8.3, 43.7), (-7.0, 48.5),
          (-8.4, 49.4), (-18.7, 56.1), (-14.0, 63.4), (-6.6, 58.6), (14.9, 44.2), (12.5, 40.5), (10.4, 37.3), (3.4, 42.2),
          (3.2, 33.2), (12.7, 30.7), (12.7, 29.2), (12.8, -15.0), (6.0, -39.8), (2.5, -38.7), (2.5, -41.9), (2.3, -64.1),
          (-6.9, -63.9), (-7.2, -27.0), (-26.6, -21.2), (-27.7, -22.2), (-14.7, 25.2)]
GALLERY = [(3.4, 45.7), (-6.5, 45.9), (-7.2, -27.0), (-6.9, -63.9), (2.3, -64.1), (2.5, -41.9), (2.5, -38.7), (3.2, 33.2), (3.4, 42.2)]
EAST = [(48.0, -36.7), (33.2, -62.0), (9.8, -55.4), (2.5, -41.9), (2.5, -38.7), (6.0, -39.8), (12.8, -15.0), (12.7, 29.2),
        (18.2, 38.2), (26.9, 33.1), (36.8, 29.6), (41.8, 28.2), (52.5, 26.3), (63.7, 25.9), (63.7, 15.5), (68.2, 16.0),
        (68.5, 11.4), (81.5, 13.4), (94.6, 16.7), (94.9, 15.2), (81.9, 11.8), (76.8, 3.4), (86.3, -3.1), (81.8, -10.1),
        (72.3, -3.9), (51.2, -38.5)]
FLY = [(12.8, -15.0), (41.6, -22.8), (34.3, -49.6), (5.5, -41.7), (6.0, -39.8)]
# The Grosser Saal's roof, from the aerial image: between the gallery, the stage tower and the grandstand.
HALL = [(13.0, -15.0), (42.0, -15.0), (63.0, 13.0), (63.0, 31.0), (40.0, 36.0), (13.0, 37.0)]


def clip(poly, lo, hi):
    """The piece of a polygon (east, north) between two norths."""
    def cut(pts, keep, edge):
        res = []
        for i, p in enumerate(pts):
            q = pts[i - 1]
            if keep(p):
                if not keep(q):
                    res.append(edge(q, p))
                res.append(p)
            elif keep(q):
                res.append(edge(q, p))
        return res

    def at(n):
        return lambda q, p: (q[0] + (p[0] - q[0]) * (n - q[1]) / (p[1] - q[1]), n)
    return cut(cut(poly, lambda p: p[1] >= lo, at(lo)), lambda p: p[1] <= hi, at(hi))


def draw(h):
    s = h.site(0)          # along = north, out = east
    part = h.part

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])
    p = []
    # The house as OpenStreetMap divides it: the long west wing, the Werkstattbuehne, the boxes on the lake side, the
    # middle, the glazed gallery that runs through it north to south, and the low front on the plaza.
    p.append(part(ring(ADMIN), 0, 12.0))
    p.append(part(ring(WERKSTATT), 0, 18.0))
    p.append(part(ring(NORTH_BOX), 0, 12.0))
    p.append(part(ring(NORTH_LINK), 0, 12.0))
    p.append(part(ring(NORTH_STAIR), 0, 14.0))
    p.append(part(ring(MIDDLE), 0, 13.0))
    p.append(part(ring(GALLERY), 0, 15.5))
    p.append(part(ring(EAST), 0, 11.0))
    # The Grosser Saal: its roof steps up northward from the stage tower to the top of the grandstand.
    for lo, hi, top in ((-15, 3, 16.0), (3, 20, 18.5), (20, 37, 21.0)):
        pts = clip(HALL, lo, hi)
        p.append(part(ring(pts), 11.0, top))
    # The stage tower, the house's tallest and plainest box.
    p.append(part(ring(FLY), 0, 31.0))
    # The grandstand: a fan of 76 degrees centred on the stage, raking from the water up against the house, in six tiers.
    ca, co = 112.0, 64.0     # the stage's middle, north and east of the pin
    r0, r1, top = 50.0, 98.0, 17.0
    for i in range(6):
        a, b = r0 + (r1 - r0) * i / 6, r0 + (r1 - r0) * (i + 1) / 6
        p.append(part(s.arc(ca, co, a, b, 142, 218, 16), 0, round(1.0 + (top - 1.0) * (i + 1) / 6, 1)))
    # Out on the lake: the low concrete core of the stage and the backstage building behind it.
    p.append(part(s.box(77, 113, 44, 80), 0, 2.5))
    p.append(part(s.box(120, 156, 47, 78), 0, 9.0))
    o = ring(OUTLINE)
    # Its mark: the stage tower, the hall's rising roof and the grandstand stepping down to the lake.
    mark = ['...###.....',
            '...###.....',
            '...###.....',
            '...#####...',
            '...######..',
            '#########..',
            '##########.',
            '###########']
    # Seen from the lake, looking south-south-west over the stage and up the grandstand to the house.
    return {'o': [o], 'p': p, 'v': 195, 'g': mark}
