"""PERMM Museum of Contemporary Art, Perm: ulitsa Krisanova 4, the former Mercedes-Benz showroom (the Telta-MB
dealership; architect unknown). The museum left the River Station in 2014 and the former tram depot at bulvar Gagarina
24 in 2023, and has filled this three-storey building since autumn 2023 (OSM start_date 2023-10-28).

The record is a regional museum, an organisation; by the organisation rule it is drawn as the building it occupies.
It occupies the whole building: press reports on the move say exhibitions take all three floors, and the 2022 rental
listing (Rambler, via the agency Perspektiva) offered the whole three-storey building, 7,200 m2, which matches three
floors of the mapped footprint (about 2,350 m2 each) plus the basement hall.

Sources: OpenStreetMap way 204645631 (building, 3 levels, name PERMM, Krisanova 4; kept as the outline) and node
3149135438 (the museum); sobaka.ru's photograph of the front: a curved, fully glazed facade of three storeys behind a
row of slender columns, a dark fascia band where the flat roof overhangs, and a tall dark panel carrying the PERMM
lettering at the middle; Esri aerial imagery (zoom 19): a flat white roof, the north-west corner rounded on a large
radius from the south-west corner to the north side, and a narrower bay about 8 m wide along the east side. Published:
the outline, three storeys, 7,200 m2. Estimated: the height, 13 m to the roof and 14 m to the top of the fascia, the
overhang 1.5 m, the east bay at the same height (the aerial shows a seam, not its height), the panel 6 m wide.

Frame: the site sits at the south-east corner; `along` runs west along the south side (bearing 251), `out` runs
north-north-west, so the building lies at positive `out`; the curved front is the west and north-west side.
"""
import math

LAT, LON = 58.0120784, 56.2107809   # south-east corner

OUTLINE = [[56.2104945, 58.0125246], [56.2107809, 58.0120784], [56.2100313, 58.0119434], [56.2099108, 58.0120822],
           [56.209847, 58.0121688], [56.2098248, 58.0122093], [56.2098217, 58.0122496], [56.2098369, 58.0123031],
           [56.2098623, 58.0123428], [56.2099003, 58.0123778], [56.2099522, 58.0124132], [56.2100208, 58.0124433],
           [56.2101118, 58.0124686], [56.2104945, 58.0125246]]


def draw(h):
    s = h.site(251, LAT, LON)
    P = h.part
    pts = [s.of(p) for p in OUTLINE[:-1]]
    n = len(pts)
    # signed area tells which way the ring turns, so the offset goes outward
    area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n)) / 2
    sign = 1 if area > 0 else -1

    def offset(d, which):
        """Move the corners listed in `which` outward by d metres (along the mean of their two edge normals)."""
        out = []
        for i, (a, o) in enumerate(pts):
            if i not in which:
                out.append((a, o)); continue
            p0, p1 = pts[i - 1], pts[(i + 1) % n]
            nx, ny = 0.0, 0.0
            for q0, q1 in ((p0, (a, o)), ((a, o), p1)):
                ex, ey = q1[0] - q0[0], q1[1] - q0[1]
                L = math.hypot(ex, ey)
                nx += sign * ey / L; ny += -sign * ex / L
            L = math.hypot(nx, ny)
            out.append((a + d * nx / L, o + d * ny / L))
        return out

    curve = set(range(2, 13))           # the south-west corner round to the north side
    o = [OUTLINE]
    parts = [P(OUTLINE, 0, 13)]
    # the roof slab overhanging the curved glass front, on the columns
    parts.append(P(s.ring(offset(1.5, curve)), 12.2, 14))
    # the east bay seen in the aerial view, a separate strip of roof along the east side
    def toward(p, q, d):
        L = math.hypot(q[0] - p[0], q[1] - p[1])
        return (p[0] + (q[0] - p[0]) * d / L, p[1] + (q[1] - p[1]) * d / L)
    ne, se = pts[0], pts[1]
    parts.append(P(s.ring([se, ne, toward(ne, pts[12], 8), toward(se, pts[2], 8)]), 13, 13.4))
    # the dark panel with the PERMM lettering, at the middle of the curve
    a, b = pts[6], pts[7]
    ma, mo = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    ex, ey = b[0] - a[0], b[1] - a[1]
    L = math.hypot(ex, ey); ux, uy = ex / L, ey / L
    nx, ny = sign * uy, -sign * ux
    w, d = 3, 0.8
    parts.append(P(s.ring([(ma - ux * w - nx * 0.5, mo - uy * w - ny * 0.5), (ma + ux * w - nx * 0.5, mo + uy * w - ny * 0.5),
                           (ma + ux * w + nx * d, mo + uy * w + ny * d), (ma - ux * w + nx * d, mo - uy * w + ny * d)]), 0, 13.6))
    g = ["...........",
         "..#######..",
         ".#########.",
         "#.#.###.#.#",
         "#.#.###.#.#",
         "#####.#####",
         "#.#.###.#.#",
         "#.#.###.#.#",
         "#.#.#.#.#.#",
         "#.#.#.#.#.#",
         "###########"]
    # the curved front faces west-north-west; the camera looks east-south-east at it
    return {'o': o, 'p': parts, 'v': 105, 'g': g}
