"""National Museum of the American Indian, Independence Avenue and 4th Street SW, Washington (Douglas Cardinal, with
GBQC Architects and Johnpaul Jones; Jones & Jones and SmithGroup project architects; opened 2004).

There is no mapped file for this record: the footprint and parts are OpenStreetMap's own (way 66418605 and the parts of
building relation 6364250, fetched from the OSM API), checked against Esri aerial imagery, where the roof shows the same
outline, the stepped Potomac dome in the eastern half, the oval skylight and the long east cantilever (the roof sits some
10 m north-east of the mapped outline in that image, the lean of a tall building; the base and the streets agree with
OSM). Photographs seen (Wikimedia Commons): "National Museum of the American Indian, April 2019.jpg" (the north-east
corner: curved Kasota stone strata with dark window strips under projecting bands), "...in Washington, D.C.jpg" (the
east end at night: the great top cantilever over the entrance with curved balconies stepping back below it),
"...2007.JPG" and "...Washington, DC.jpg" (the underside of the cantilever and the curved bands under it).

Published: five storeys; the Potomac atrium under the dome 120 ft (37 m) high; a pre-opening account gives most of the
building almost 100 ft with the dome to 120 ft. Estimated: the main roof at 31 m (OSM says 36, which leaves no room for a
120 ft atrium under a dome that stands above the roof), the dome as five shallow stepped rings to 37.5 m (radius 15.7 m,
OSM's circle), the recessed window bands at 7, 20 and 28 m, the cantilever as the top two storeys (24 to 31 m, OSM 24
to 30) and one curved balcony layer under it, the roof lights 2.5 m high.

The rings below are in metres east and north of the pin, as OSM traces them (simplified to 0.35 m). The site has
bearing 90: `along` runs east, with the long north facade on Jefferson Drive, and `out` runs south, towards Maryland
Avenue. The east end, with the entrance and the cantilever, faces the Capitol.
"""
import math

# OSM way 66418605: the ground the building covers, the east cantilever included.
OUTLINE = [(-28.1, 33.4), (-25.2, 33.9), (-22.0, 33.4), (-20.2, 32.5), (-17.1, 33.6), (-13.6, 33.8), (-11.3, 33.2),
           (-7.7, 34.0), (-4.2, 34.0), (-1.2, 33.2), (1.8, 34.2), (5.7, 34.0), (8.9, 33.0), (17.7, 34.7), (45.1, 32.9),
           (52.0, 29.3), (55.2, 26.8), (61.6, 17.2), (63.3, 13.1), (64.2, 9.2), (63.9, 5.5), (61.9, 3.7), (49.2, -0.1),
           (48.5, -1.1), (46.2, -2.3), (43.8, -2.7), (37.7, -2.6), (33.6, -3.6), (28.9, -8.0), (26.0, -9.6),
           (22.0, -10.6), (15.3, -10.7), (12.5, -11.4), (10.6, -12.4), (6.5, -16.2), (-3.2, -18.9), (-11.3, -23.1),
           (-19.6, -24.5), (-26.3, -28.3), (-38.7, -31.7), (-45.2, -34.7), (-48.3, -34.7), (-49.6, -33.8),
           (-50.4, -32.3), (-49.4, -21.0), (-50.4, -12.6), (-50.3, -9.8), (-49.5, -7.3), (-50.4, 0.1), (-49.6, 9.4),
           (-50.3, 12.2), (-49.7, 17.3), (-50.0, 23.2), (-49.4, 25.7), (-47.2, 30.0), (-45.9, 31.4), (-45.6, 34.6),
           (-44.6, 35.6), (-43.2, 36.1), (-36.0, 34.7), (-34.4, 33.5)]
# Way 427843981: the main body, from the ground.
BODY = [(26.0, -9.6), (28.9, -8.0), (35.3, -1.5), (37.1, 4.3), (37.2, 7.1), (36.3, 12.3), (33.3, 17.7), (31.1, 20.1),
        (24.8, 23.6), (21.6, 24.5), (15.6, 24.6), (14.3, 27.9), (12.9, 29.6), (8.9, 33.0), (5.7, 34.0), (1.8, 34.2),
        (-3.7, 31.9), (-6.0, 31.6), (-13.6, 33.8), (-17.1, 33.6), (-20.2, 32.5), (-24.5, 32.0), (-30.7, 32.1),
        (-34.4, 33.5), (-38.4, 34.2), (-42.0, 33.6), (-44.2, 32.7), (-47.2, 30.0), (-50.0, 23.2), (-49.9, 6.9),
        (-49.7, 4.0), (-50.4, 0.1), (-49.5, -7.3), (-50.3, -9.8), (-50.4, -12.6), (-49.4, -21.0), (-50.5, -30.2),
        (-50.4, -32.3), (-49.6, -33.8), (-48.3, -34.7), (-45.2, -34.7), (-38.7, -31.7), (-26.3, -28.3),
        (-19.6, -24.5), (-11.3, -23.1), (-0.6, -17.9), (4.3, -17.1), (6.5, -16.2), (10.6, -12.4), (12.5, -11.4),
        (15.3, -10.7), (22.0, -10.6)]
# Ways 427843967 and 427843980: the upper storeys at the east end, over the entrance, from 6 m.
NE_UPPER = [(23.0, 34.6), (30.8, 32.1), (33.1, 29.8), (34.4, 26.7), (34.6, 23.8), (31.1, 21.7), (27.0, 22.4),
            (21.6, 24.5), (18.5, 24.8), (15.6, 24.6), (14.3, 27.9), (8.9, 33.0), (17.7, 34.7)]
E_UPPER = [(27.0, 22.4), (31.1, 21.7), (35.7, 24.4), (37.0, 24.3), (38.0, 23.2), (37.0, 19.2), (39.5, 13.5),
           (40.8, 8.4), (43.0, 7.1), (48.9, 7.1), (50.3, 6.5), (51.6, 4.4), (51.3, 2.3), (48.5, -1.1), (46.2, -2.3),
           (43.8, -2.7), (37.7, -2.6), (33.6, -3.6), (36.4, 1.2), (37.1, 4.3), (37.0, 9.7), (36.3, 12.3),
           (33.3, 17.7), (31.1, 20.1)]
# Way 427843969: the top two storeys cantilevered out over the entrance plaza.
CANOPY = [(48.3, 31.4), (55.2, 26.8), (58.5, 22.5), (61.6, 17.2), (63.3, 13.1), (64.2, 6.8), (63.9, 5.5), (61.9, 3.7),
          (49.2, -0.1), (51.3, 2.3), (51.2, 5.6), (48.9, 7.1), (45.9, 7.0), (43.0, 7.1), (40.8, 8.4), (39.5, 13.5),
          (37.0, 19.2), (38.0, 23.2), (37.0, 24.3), (35.7, 24.4), (34.6, 23.8), (34.4, 26.7), (33.1, 29.8),
          (30.8, 32.1), (23.0, 34.6), (41.3, 33.5), (45.1, 32.9)]
# Ways 427843966 and 427843978: the oval skylight and the raised roof at the south-west corner.
SKYLIGHT = [(-9.8, -6.2), (-11.1, -0.1), (-11.0, 2.8), (-9.8, 4.8), (-7.8, 6.0), (-5.4, 6.0), (-3.7, 5.0),
            (-1.1, -2.8), (1.4, -7.1), (4.0, -10.1), (4.1, -12.2), (2.6, -14.1), (0.9, -14.9), (-1.3, -14.3),
            (-6.6, -7.7), (-8.9, -7.2)]
SW_ROOF = [(-45.1, -25.9), (-44.9, -22.8), (-46.3, -13.7), (-45.9, -12.1), (-44.7, -11.4), (-43.5, -11.6),
           (-42.1, -14.8), (-41.2, -15.5), (-36.3, -16.6), (-35.0, -17.3), (-34.0, -18.9), (-33.7, -21.2),
           (-32.4, -22.5), (-29.3, -23.0), (-27.3, -21.7), (-26.2, -21.7), (-25.1, -23.4), (-25.8, -24.5),
           (-39.1, -28.1), (-43.3, -30.2), (-44.6, -30.4), (-45.7, -29.8), (-45.9, -28.9)]
DOME = (19.2, 7.0)        # the middle of the Potomac dome, east and north of the pin


def inset(pts, d):
    """The ring moved d metres inwards (a recessed band); corners mitred, the mitre held to 2 d."""
    n = len(pts)
    area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
    sgn = 1 if area > 0 else -1
    def normal(a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]
        length = math.hypot(dx, dy) or 1
        return (-dy / length * sgn, dx / length * sgn)
    out = []
    for i in range(n):
        n1, n2 = normal(pts[i - 1], pts[i]), normal(pts[i], pts[(i + 1) % n])
        bx, by = n1[0] + n2[0], n1[1] + n2[1]
        bl = math.hypot(bx, by) or 1
        c = max(0.5, (bx * n1[0] + by * n1[1]) / bl)
        out.append((pts[i][0] + bx / bl * d / c, pts[i][1] + by / bl * d / c))
    return out


def scaled(pts, anchor, f):
    return [(anchor[0] + (x - anchor[0]) * f, anchor[1] + (y - anchor[1]) * f) for x, y in pts]


def draw(h):
    s = h.site(90)
    part = h.part
    def R(pts):
        return s.ring([(e, -n) for e, n in pts])
    roof = 31.0
    p = []
    # The main body: stone strata with three recessed window strips under projecting bands, as on the north facade.
    for z0, z1, d in ((0, 7.0, 0), (7.0, 8.4, 1.3), (8.4, 20.0, 0), (20.0, 21.4, 1.3), (21.4, 28.0, 0),
                      (28.0, 29.2, 1.3), (29.2, roof, 0)):
        p.append(part(R(inset(BODY, d) if d else BODY), z0, z1))
    # The east end over the entrance: the upper storeys from 6 m, the entrance recessed under them.
    for ring in (E_UPPER, NE_UPPER):
        p.append(part(R(ring), 6.0, 20.0))
        p.append(part(R(inset(ring, 1.0)), 20.0, 21.4))
        p.append(part(R(ring), 21.4, roof))
    # One curved balcony layer under the cantilever, reaching about half as far out.
    p.append(part(R(scaled(CANOPY, (40.0, 14.0), 0.6)), 15.0, 19.0))
    # The top two storeys cantilevered over the plaza, with a window strip under the stone lip.
    p.append(part(R(CANOPY), 24.0, 28.0))
    p.append(part(R(inset(CANOPY, 1.0)), 28.0, 29.2))
    p.append(part(R(CANOPY), 29.2, roof))
    # The Potomac dome: shallow stepped rings round an oculus, to 37.5 m.
    z = roof
    for radius in (15.7, 13.0, 10.3, 7.6, 4.9):
        p.append(part(s.circle(DOME[0], -DOME[1], radius), z, z + 1.2))
        z += 1.2
    p.append(part(s.circle(DOME[0], -DOME[1], 2.6, 24), z, 37.5, 37.5 - z, 'dome'))
    # Roof lights: the oval skylight west of the dome and the raised roof at the south-west corner.
    p.append(part(R(SKYLIGHT), roof, roof + 2.5, 1.5, 'round'))
    p.append(part(R(SW_ROOF), roof, roof + 2.0))
    # Its mark: the building from the south, the dome on the roof and the cantilever reaching out over the entrance.
    mark = ['.....###...',
            '.##########',
            '.##########',
            '.#######...',
            '.########..',
            '.#######...',
            '.#######...',
            '.#######...']
    # The camera looks west-north-west from the plaza at the east end, at the cantilever and the south front.
    return {'o': [R(OUTLINE)], 'p': p, 'v': 290, 'g': mark}
