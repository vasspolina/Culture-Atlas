"""Edificio Telefónica, Gran Vía 28, Madrid (Ignacio de Cárdenas, with Louis S. Weeks; 1926-1929, opened 1930).

The Espacio Fundación Telefónica occupies the lower floors, entered from Calle Fuencarral 3; the drawing is the
whole tower block. Sources: the Spanish and English Wikipedia articles (height 89.3 m to the top of the tower, ground
floor and thirteen upper floors, a plot of about 2,280 m2, three street fronts on Gran Vía, Fuencarral and Valverde)
and Wikimedia Commons photographs: the front from Gran Vía ("Madrid - Gran Via 07 (Edificio Telefonica).jpg"), the
corner from Red de San Luis ("Edificio Telefonica Madrid.jpg"), the Gran Vía front from the south-east and south-west
("265 Edifici Telefónica, Gran Vía 28 - c. Valverde (Madrid).jpg", "Madrid - Edificio Telefónica, perspectiva.jpg")
and a night view from the Círculo de Bellas Artes.

OpenStreetMap maps the block in 20 parts (outline way 192107181). Their plan is kept: a narrow strip along each
street, set back above, round a deeper core, with roof pavilions and the tower over the middle of the Gran Vía front.
Its heights are adjusted to the photographs: the Gran Vía corners rise sheer to the decorative cornice at about the
ninth floor (OSM 28 m; here 36 m), the set-back upper floors of the wings to about 46 m. Added: the seven central bays
of the Gran Vía front, flush and two floors higher than the wings (54 m), and the tower in stages, its shaft of three
bays to about 70 m, an inset clock stage, a crown with pinnacles, the top at the published 89.3 m. Only 89.3 m and
the floor count are published; the stage heights are estimated from the photographs at about 4 m a floor.

`along` runs west along Gran Vía from the chamfered corner with Fuencarral (0) to Valverde (44.7); `out` runs north
into the block, from the Gran Vía frontage (0) to the back of the block (about 53).
"""

HEIGHTS = {43: 46, 50: 50, 46: 46, 32: 36, 53: 55, 25: 30, 29: 32, 11: 11, 28: 36}
OUTLINE = [(44.7, 3.1), (41.5, 0.0), (0.0, 0.0), (-2.7, 1.9), (-3.6, 6.7), (-9.3, 36.1), (-2.7, 37.6), (16.9, 42.2),
           (18.4, 42.5), (17.5, 48.0), (44.6, 53.0)]
# OpenStreetMap's parts, as (height there, corners in along/out); the tower's own two parts are drawn below instead.
PARTS = [
    (43, [(31.2, 0.0), (31.2, 2.9), (39.1, 2.9), (41.6, 5.4), (41.5, 21.8), (37.6, 21.8), (37.5, 7.3), (28.0, 7.5), (27.9, 0.0)]),
    (43, [(14.2, 7.3), (3.6, 7.3), (1.9, 15.7), (-2.7, 37.6), (-6.9, 36.7), (-0.8, 7.3), (-0.4, 5.2), (2.8, 3.1), (10.8, 2.9),
          (10.9, 0.0), (14.1, 0.0)]),
    (50, [(28.0, 7.5), (37.5, 7.3), (37.6, 21.8), (25.2, 21.9), (25.2, 23.7), (24.2, 22.9), (18.1, 22.9), (17.0, 24.0),
          (17.0, 23.6), (9.9, 23.6), (10.0, 27.6), (16.9, 27.6), (16.9, 42.2), (-2.7, 37.6), (0.0, 24.6), (5.6, 24.7),
          (5.5, 15.7), (1.9, 15.7), (3.6, 7.3), (14.2, 7.3), (14.2, 14.5), (27.9, 14.4)]),
    (32, [(-0.8, 7.3), (-3.6, 6.7), (-8.1, 29.9), (-5.6, 30.4)]),
    (53, [(0.0, 24.6), (5.6, 24.7), (5.5, 15.7), (1.9, 15.7)]),
    (25, [(-8.1, 29.9), (-5.6, 30.4), (-6.9, 36.7), (-9.3, 36.1)]),
    (29, [(44.6, 53.0), (41.3, 52.5), (41.3, 48.9), (44.7, 48.9)]),
    (53, [(17.0, 23.6), (16.9, 27.6), (10.0, 27.6), (9.9, 23.6)]),
    (32, [(44.7, 48.9), (41.3, 48.9), (41.6, 7.2), (44.7, 7.2)]),
    (53, [(25.2, 21.9), (41.5, 21.8), (41.4, 34.3), (25.2, 34.2)]),
    (11, [(25.2, 23.7), (24.2, 22.9), (18.1, 22.9), (17.0, 24.0), (16.9, 35.0), (25.2, 35.0)]),
    (28, [(31.2, 0.0), (31.2, 2.9), (39.1, 2.9), (41.6, 5.4), (41.6, 7.2), (44.7, 7.2), (44.7, 3.1), (41.5, 0.0)]),
    (28, [(10.8, 2.9), (2.8, 3.1), (-0.4, 5.2), (-0.8, 7.3), (-3.6, 6.7), (-2.7, 1.9), (0.0, 0.0), (10.9, 0.0)]),
    (50, [(37.6, 34.2), (37.5, 48.3), (32.9, 48.3), (32.9, 47.9), (30.5, 47.9), (25.2, 48.2), (25.2, 34.2)]),
    (43, [(41.4, 34.3), (41.3, 51.1), (30.5, 49.1), (30.5, 47.9), (32.9, 47.9), (32.9, 48.3), (37.5, 48.3), (37.6, 34.2)]),
    (32, [(25.2, 35.0), (16.9, 35.0), (16.9, 42.2), (18.4, 42.5), (17.5, 48.0), (41.3, 52.5), (41.3, 51.1), (30.5, 49.1),
          (25.2, 48.2)]),
]


def draw(h):
    # The frame's origin is the Gran Vía end of the chamfer at the corner with Fuencarral, as OpenStreetMap maps it.
    s = h.site(275.5, 40.420175, -3.701701)
    part = h.part
    p = [part(s.ring(ring), 0, HEIGHTS[top]) for top, ring in PARTS]
    # The seven central bays of the Gran Vía front, flush with the street and two floors above the wings.
    p.append(part(s.box(8.0, 34.0, 0.0, 14.5), 0, 54.0))
    # The tower: a shaft of three bays over the portal, then an inset clock stage, the crown and its top.
    p.append(part(s.box(14.1, 27.9, 0.6, 14.5), 0, 70.0))
    p.append(part(s.box(15.1, 26.9, 1.6, 13.5), 70.0, 77.0))
    p.append(part(s.box(16.6, 25.4, 3.1, 12.0), 77.0, 84.0))
    p.append(part(s.box(18.3, 23.7, 4.8, 10.3), 84.0, 89.3, 3.5, 'pyramidal'))
    # Pinnacles at the corners of the shaft and of the clock stage.
    for a, o, base, top in ((14.6, 1.1, 70, 74.5), (27.4, 1.1, 70, 74.5), (14.6, 14.0, 70, 74.5), (27.4, 14.0, 70, 74.5),
                            (15.6, 2.1, 77, 81.5), (26.4, 2.1, 77, 81.5), (15.6, 13.0, 77, 81.5), (26.4, 13.0, 77, 81.5)):
        p.append(part(s.box(a - 0.6, a + 0.6, o - 0.6, o + 0.6), base, top, 2.5, 'pyramidal'))
    o = s.ring(OUTLINE)
    # Its mark: the stepped front on Gran Vía, the tower and its crown over the middle.
    mark = ['.....#.....',
            '....###....',
            '....###....',
            '...#####...',
            '...#####...',
            '..#######..',
            '.#########.',
            '.#########.',
            '###########',
            '###########',
            '###########']
    # Seen from Red de San Luis, as in the best-known photographs: the camera looks north-west at the Gran Vía front
    # and the corner with Fuencarral.
    return {'o': [o], 'p': p, 'v': 335, 'g': mark}
