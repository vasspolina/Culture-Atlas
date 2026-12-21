"""Centro Botin, Muelle de Albareda, Santander (Renzo Piano Building Workshop with Luis Vidal + Architects, built
2012 to 2017, opened June 2017).

Two lobe-shaped volumes stand on rows of steel pillars at the edge of the Jardines de Pereda, the far end of the west
one reaching out over the bay. The west volume holds the two-storey galleries (about 2,500 m2) under a roof pierced by
small skylights; the east volume holds the auditorium and the teaching rooms. Between them a raised plaza of steel
walkways and stairs (the "plaza de arriba") links the two and the city. Both are clad in pearly ceramic discs, with
rounded edges that run from the underside to the roof. Small glazed lobbies stand on the ground beneath.

Sources: the OpenStreetMap outline of the building (one ring wrapping both volumes and the walkways between them,
taken here as right and split into the two volumes and the plaza); the Renzo Piano foundation's data sheet (height
22 m), press descriptions (volumes raised about 6 m off the ground, plaza about 7 m above grade, the galleries on two
floors). Published: 22 m overall, about 6 m underside, plaza at about 7 m. Estimated: the east volume's top (18 m),
the depth of the rounded edges, the size of the ground lobbies.

The frame is square to the compass at the pin: `along` runs north, `out` runs east, in metres.
"""
import math

# corners in metres, (east, north) from the pin, from the mapped outline
WEST = [(-8.6, -51.4), (12.2, -31.8), (17.5, -19.9), (17.7, 4.8), (16.5, 15.4), (12.0, 21.0), (10.8, 23.4),
        (-9.0, 34.7), (-12.8, 21.5), (-14.5, 7.9), (-14.8, 1.1), (-14.0, -11.0)]
EAST = [(39.0, 1.2), (59.8, 19.8), (57.5, 26.6), (54.5, 33.7), (50.2, 42.1), (44.0, 51.7), (29.3, 37.0),
        (30.0, 25.0), (31.1, 17.4), (32.6, 6.3)]
PLAZA = [(16.5, 15.4), (17.7, 4.8), (32.6, 6.3), (31.1, 17.4), (30.0, 25.0), (26.7, 23.0), (12.0, 21.0)]


def inset(pts, d):
    """The polygon pulled in by about d metres (each corner moved toward the centre)."""
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    out = []
    for x, y in pts:
        r = math.hypot(x - cx, y - cy)
        f = max(0.0, (r - d) / r) if r else 0
        out.append((cx + (x - cx) * f, cy + (y - cy) * f))
    return out


def draw(h):
    s = h.site(0)
    P = h.part

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    parts = []

    def volume(pts, under, top, edge):
        # rounded edges: a pulled-in slice below and above the full body
        parts.append(P(ring(inset(pts, 2.4)), under, under + 0.6))
        parts.append(P(ring(inset(pts, 1.0)), under + 0.6, under + edge))
        parts.append(P(ring(pts), under + edge, top - edge))
        parts.append(P(ring(inset(pts, 1.0)), top - edge, top - 0.6))
        parts.append(P(ring(inset(pts, 2.4)), top - 0.6, top))

    volume(WEST, 6.0, 22.0, 1.6)
    volume(EAST, 6.0, 18.0, 1.4)

    # skylights on the gallery roof: a few low boxes along the west volume
    for n in (-20, -8, 4, 16):
        parts.append(P(s.box(n - 3, n + 3, -6, 6), 22.0, 22.8))

    # glazed lobbies on the ground beneath each volume
    parts.append(P(ring(inset(WEST, 9.0)), 0, 6.0))
    parts.append(P(ring(inset(EAST, 7.0)), 0, 6.0))

    # the raised plaza and its walkways between the volumes, with a stair down to the gardens
    parts.append(P(ring(PLAZA), 6.4, 7.4))
    parts.append(P(s.box(8, 13, 20, 26), 0, 7.4))

    # rows of steel pillars under the volumes
    for e, n in ((-8, -40), (5, -28), (-9, 26), (5, 20), (44, 10), (52, 24), (44, 42), (34, 30)):
        parts.append(P(s.box(n - 0.5, n + 0.5, e - 0.5, e + 0.5), 0, 6.0))

    return {
        'o': [ring(WEST), ring(EAST), ring(PLAZA)],
        'p': parts,
        'v': 0,
        'g': [
            '...........',
            '...........',
            '.####......',
            '######.####',
            '######.####',
            '###########',
            '.####..###.',
            '.#..#..#.#.',
            '.#..#..#.#.',
            '###########',
            '...........',
        ],
    }
