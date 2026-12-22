"""Watari-um, the Watari Museum of Contemporary Art, Jingumae 3-7-6, Shibuya, Tokyo (Mario Botta, opened September 1990).

A narrow building on a triangular plot where Gaien-nishi-dori meets a side lane: five storeys over a basement, the
long side on the avenue a flat wall of grey and dark horizontal stripes. At the acute south-east corner the wall turns
into a rounded stack of cantilevered balcony bands; a tall glass slit splits off a lower bay at the north end, and a
drum pierced with round holes stands on the roof behind the slit, with a plant box beside it.

Sources: the OpenStreetMap outline (way 139712014, named ワタリウム美術館, a triangle of about 130 m2: the avenue side
22.4 m, the lane side 16.8 m, the back 15.5 m); Japanese Wikipedia (five storeys above ground, a basement shop); the
architect's figures as given on archiweb (site 157 m2, floor area 627 m2, volume 3650 m3); the Commons photograph
"Watari Museum of Contemporary Art.jpg" (the avenue front, seen across the street). No height is published: the main
wall at 21 m, the rounded corner at 22 m, the north bay at 19.5 m and the drum's top at 24.5 m are read from that
photograph against the 22.4 m facade; with a basement they give about the published volume. The drum's size and the
roof box are estimates, and the back of the building, which no photograph seen shows, is drawn as plain wall.

Frame: origin at the north corner of the plot; `along` runs south-east down the avenue front (bearing 142), `out`
runs into the plot (south-west), so the front lies at out = 0.
"""
import math

LAT, LON = 35.670806, 139.7133153       # north corner of the plot (OSM)
B = (22.42, 0.03)                         # south-east (acute) corner
C = (10.23, 11.59)                        # west corner
R = 2.6                                   # radius of the rounded corner


def corner_arc(grow=0.0, n=10):
    """The rounded acute corner as points from the front to the lane side; grow pushes it outward."""
    ux, uy = -1.0, 0.0                                    # from B toward A
    vx, vy = C[0] - B[0], C[1] - B[1]
    L = math.hypot(vx, vy)
    vx, vy = vx / L, vy / L                               # from B toward C
    half = math.acos(ux * vx + uy * vy) / 2
    bx, by = ux + vx, uy + vy
    bl = math.hypot(bx, by)
    d = R / math.sin(half)
    cx, cy = B[0] + bx / bl * d, B[1] + by / bl * d       # centre of the round
    t0 = math.atan2(-1.0, 0.0)                            # tangent point on the front: straight "down" in out
    # tangent point on the lane side: the normal to BC that points from the centre to the lane
    nx, ny = vy, -vx
    if (B[0] - cx) * nx + (B[1] - cy) * ny < 0:
        nx, ny = -nx, -ny
    t1 = math.atan2(ny, nx)
    # sweep round the outside of the corner, through the direction of B
    while t1 < t0:
        t1 += 2 * math.pi
    r = R + grow
    return [(cx + r * math.cos(t0 + (t1 - t0) * i / n), cy + r * math.sin(t0 + (t1 - t0) * i / n)) for i in range(n + 1)]


def draw(h):
    s = h.site(142, LAT, LON)
    part = h.part
    arc = corner_arc()
    a_front = arc[0][0]
    p = []
    # The ground the building covers: the triangle with its acute corner rounded.
    whole = s.ring([(0, 0)] + arc + [C])
    def back(a):
        """Out of the back wall (north corner to west corner) at a given along."""
        return a * C[1] / C[0]
    # North bay beyond the glass slit, lower.
    p.append(part(s.ring([(0, 0), (6.5, 0), (6.5, back(6.5))]), 0, 19.5))
    # The glass slit, set back from the wall.
    p.append(part(s.ring([(6.5, 0.8), (7.6, 0.8), (7.6, back(7.6)), (6.5, back(6.5))]), 0, 21))
    # Main striped wall and the body behind it, to where the round begins.
    p.append(part(s.ring([(7.6, 0), (a_front, 0), arc[-1], C, (7.6, back(7.6))]), 0, 21))
    # The rounded corner, whole height.
    p.append(part(s.ring(arc), 0, 22))
    # Its cantilevered bands: thin plates standing a little proud of the round, one at each floor.
    band = corner_arc(0.7)
    for z in (4.5, 8.0, 11.5, 15.0, 18.5):
        p.append(part(s.ring(band), z, z + 0.7))
    # Roof: the drum with round holes behind the slit, and the plant box beside it.
    p.append(part(s.circle(7.8, 4.2, 3.0, 24), 19.5, 24.5))
    p.append(part(s.box(10.5, 15.0, 3.0, 7.5), 21, 23.5))
    mark = ['....###....',
            '.#.#####...',
            '##########.',
            '.#########.',
            '##########.',
            '.##########',
            '###########',
            '.##########',
            '###########',
            '###########',
            '###########']
    # Seen across Gaien-nishi-dori from the north-east, looking south-west at the striped front.
    return {'o': [whole], 'p': p, 'v': 232, 'g': mark}
