"""Javett Art Centre at the University of Pretoria, Lynnwood Road, Hatfield, Pretoria (Mathews + Associates Architects,
Pieter Mathews; opened 24 September 2019).

There is no mapped file. Sources: OpenStreetMap (way 776974434, "The Javett Art Centre", whose outline takes in the
building, the bridge and the parking court to its east), Esri World Imagery at zoom 19, the architects' drawings published
on ArchDaily (site plan, bridge-level plan, north and east elevations, two sections), and the photographs there by David
Southwood and the University (the bridge's north end from the Art Square; the Mapungubwe hill from Lynnwood Road and
from the museum square; a drone view from the north) and Wallpaper's drone view. Written accounts (Wallpaper,
ArchDaily) describe two forms: a bridge over Lynnwood Road holding the Bridge Gallery, reached by about seven metres of
stairs, and a faceted off-shutter concrete "hill" after Mapungubwe that holds the gold collection, on a south-campus
block of galleries in brick, concrete and steel.

What is drawn: the block south of the road (the north range with its plant, the main gallery box, the lower galleries
round it, the donor wing gallery at the south end, the low service strip on the west), the foyer and the east wing
between the main gallery and the hill, the steel pergola on the museum square, the hill, the bridge gallery with its
sloping metal top, the triangular roof that runs on past the bridge's north end over the landing and stair on the Art
Square, and the brick landing under it. No height is published except the seven metres of stairs. Heights are scaled
from the elevations and sections (with door heights and the road's 36 m width as the yardstick): the hill about 20.5 m
at its south-west peak, its top falling to about 16 m to the north-east; the main gallery box about 18 m; the north
range and the lower galleries about 12 to 15 m; the donor wing about 14.8 m; the foyer about 10 m; the pergola about
8.5 m; the bridge's underside about 6.8 m over the road, its screened sides to 15.2 m and its metal top to about 18 m;
the triangular roof 15 to 17 m, rising to the north. Plan positions of the bridge and the triangular roof are
OpenStreetMap's; the parts of the block are measured on the imagery (within two or three metres) and checked against
the site plan. OpenStreetMap's outline also covers the parking court east of the block; the outline here leaves it out.

`along` runs north, `out` runs east; both are metres from the middle of OpenStreetMap's outline (-25.756528, 28.228503).
The record's pin (-25.754, 28.231) is about 290 m east-north-east of the building, among the main campus buildings;
the building stands at about -25.7566, 28.2285 (the bridge over Lynnwood Road at about -25.7562, 28.2284).
"""


def draw(h):
    s = h.site(0, -25.756528, 28.228503)
    part = h.part

    def ring(pts):                      # points as (east, north)
        return s.ring([(n, e) for e, n in pts])

    def box(e0, e1, n0, n1):
        return s.box(n0, n1, e0, e1)

    p = []
    # The block south of Lynnwood Road. The north range under the bridge's south end, with plant on its roof.
    p.append(part(box(-20.0, 13.0, -10.0, 5.0), 0, 12.0))
    p.append(part(box(-16.0, -4.0, -6.0, 2.0), 12.0, 14.0))
    p.append(part(box(4.0, 11.0, -3.0, 3.0), 12.0, 13.5))
    # The main gallery: the tall box in the middle, with its clerestory.
    p.append(part(box(-14.7, 3.1, -24.6, -8.5), 0, 18.0))
    # The lower galleries round it to the west and south.
    p.append(part(box(-20.7, -14.7, -38.7, -10.0), 0, 15.0))
    p.append(part(box(-20.7, 6.6, -38.7, -24.6), 0, 15.0))
    # The donor wing gallery at the south end.
    p.append(part(box(-10.0, 23.7, -58.2, -40.8), 0, 14.8))
    # The service strip on the west and south-west, with plant, and the low wall and stair along the south side.
    p.append(part(box(-27.4, -10.0, -63.6, -38.0), 0, 12.8))
    p.append(part(box(-10.0, 32.4, -63.6, -58.2), 0, 4.0))
    p.append(part(box(23.7, 32.4, -58.2, -46.1), 0, 4.0))
    # The foyer between the main gallery and the hill, and the east wing behind the pergola.
    p.append(part(box(3.1, 13.0, -19.0, -8.5), 0, 10.0))
    p.append(part(box(3.1, 22.3, -46.1, -15.2), 0, 10.0))
    p.append(part(box(8.0, 22.3, -40.8, -20.0), 10.0, 13.0))
    # The steel pergola on the museum square: a thin roof on posts.
    p.append(part(box(22.3, 32.4, -46.1, -19.2), 8.0, 8.6))
    # The Mapungubwe hill: a faceted concrete mass whose walls lean in, its top rising to a peak at the south-west.
    hill = [(12.9, -6.7), (20.2, -3.8), (28.0, -6.7), (29.7, -10.3), (26.3, -18.8), (12.9, -19.2)]
    cx, cy = 21.0, -11.0                # its middle
    px, py = 15.5, -16.0                # under its peak

    def shrink(f, tx, ty):
        return ring([(tx + (e - tx) * f, ty + (n - ty) * f) for e, n in hill])
    z = 0.0
    for top, f in ((5.0, 1.0), (9.0, 0.96), (12.0, 0.92), (14.5, 0.88), (16.0, 0.84)):
        p.append(part(shrink(f, cx, cy), z, top))
        z = top
    for top, f in ((17.5, 0.75), (19.0, 0.55), (20.5, 0.35)):
        p.append(part(shrink(f, px, py), z, top))
        z = top
    # The bridge over Lynnwood Road (OpenStreetMap's outline): the gallery on a deck about 6.8 m over the road, its
    # screened sides to 15.2 m, its metal top sloping up to the east.
    bridge = [(-17.5, 8.4), (-17.4, 13.7), (-18.5, 22.5), (-23.2, 35.7), (-23.9, 38.6), (-3.8, 38.6), (-2.5, 33.1),
              (0.5, 19.9), (2.5, 11.2), (3.4, 7.7), (3.8, 5.7)]
    p.append(part(ring(bridge), 6.8, 15.2))
    p.append(part(ring([(-14.0, 8.0), (-15.5, 22.0), (-18.0, 30.0), (-17.0, 38.6), (-3.8, 38.6), (-2.5, 33.1),
                        (0.5, 19.9), (2.5, 11.2), (3.4, 7.7), (3.5, 6.0)]), 15.2, 16.6))
    p.append(part(ring([(-7.0, 7.5), (-8.5, 22.0), (-10.0, 38.6), (-3.8, 38.6), (-2.5, 33.1), (0.5, 19.9), (2.5, 11.2),
                        (3.4, 7.7), (3.5, 6.0)]), 16.6, 18.0))
    # The triangular roof that runs on past the bridge's north end over the landing and the stair to the Art Square,
    # rising towards its tip, in three bands.
    p.append(part(ring([(-23.9, 38.6), (-24.9, 42.5), (-24.7, 42.9), (-19.5, 47.0), (-5.9, 47.0), (-3.8, 38.6)]),
                  14.6, 15.2))
    p.append(part(ring([(-19.5, 47.0), (-13.6, 56.0), (-7.6, 56.0), (-5.9, 47.0)]), 15.4, 16.0))
    p.append(part(ring([(-13.6, 56.0), (-10.0, 65.5), (-7.6, 56.0)]), 16.2, 16.8))
    # Under it, the brick landing at the bridge's level and the glazed stair hall to the bridge.
    p.append(part(ring([(-22.5, 40.0), (-12.5, 55.0), (-8.5, 51.0), (-5.0, 40.0)]), 0, 7.0))
    p.append(part(box(-12.0, -5.5, 38.6, 45.0), 7.0, 14.6))
    # The ground the building covers: the block, the bridge and its north landing.
    o = ring([(-27.4, -63.6), (32.4, -63.6), (32.4, -19.2), (29.7, -10.3), (28.0, -6.7), (20.2, -3.8), (13.0, -3.8),
              (13.0, 5.0), (3.8, 5.7), (3.4, 7.7), (2.5, 11.2), (0.5, 19.9), (-2.5, 33.1), (-6.1, 48.6), (-7.7, 55.5),
              (-10.0, 65.5), (-24.7, 42.9), (-24.9, 42.5), (-23.2, 35.7), (-18.5, 22.5), (-17.4, 13.7), (-17.5, 8.4),
              (-20.0, 5.0), (-20.7, -38.0), (-27.4, -38.0)])
    # Its mark: the view from the Art Square, the leaning hill at the left, the bridge gallery on its legs and the
    # triangular roof rising to the right.
    mark = ['.##........',
            '.###.....##',
            '.###...###.',
            '.###.#####.',
            '.#########.',
            '.###....##.',
            '.###....##.']
    # Seen from the Art Square on the main campus, north-east of the bridge's landing, as in the photographs: the camera
    # looks south-west at the landing, the stair and the bridge's east side, with the hill behind on the left.
    return {'o': [o], 'p': p, 'v': 215, 'g': mark}
