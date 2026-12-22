"""Kijk-Kubus, Rotterdam: the show house (Overblaak 70) in Piet Blom's Kubuswoningen (Blaakse Bos, 1982-84).

The record is one dwelling of the cube-house complex, and each dwelling is its own cube on its own pylon, so this file
draws that one cube and its pylon, not the whole complex. Every cube is tilted 54.7 degrees, so that a body diagonal
stands vertical: seen from above it is a regular hexagon, its top third is a three-sided pyramid, its middle third a
hexagonal band and its bottom third an inverted pyramid resting on a hexagonal concrete pylon.

Sources: the OpenStreetMap address node 'Kijk Kubus' (museum=architecture, Overblaak 70), which a mapper set apart from
the shared BAG point of the other Overblaak addresses and which is the record's pin; the OpenStreetMap complex
(way 255342046, 'Blaakse Bos', with 3dShapes parts, kept in assets/buildings/kijk-kubus.json), whose rhombic roof facets
give every cube's plan; Wikipedia (the 54.7 degree tilt, three floors); Commons interior photographs of the Kijk-Kubus.
The pin lies on the west edge of the cube whose top corner stands 5 m east of it; that cube is drawn.

Published: the tilt. From the 3dShapes data: the plan hexagon (corner radius 6.05 m, so an edge of about 7.4 m and a
body diagonal of about 12.8 m), its orientation and the cube top at 20 m. Estimated: the pylon (corner radius 2.0 m,
up to 8.5 m, where it enters the cube's lower point at about 7.2 m).

Frame: h.site(0) at the pin, `along` runs north, `out` runs east.
"""
import math


def draw(h):
    s = h.site(0)
    cn, ce = -0.3, 4.9                      # the cube's top corner, north/east of the pin, m
    r = 6.05                                # plan corner radius
    a = r / math.sqrt(2 / 3)                # edge
    step = a / math.sqrt(3)                 # height of each third
    top = 20.0
    upper = [(r * math.cos(math.radians(b)), r * math.sin(math.radians(b))) for b in (57, 177, 297)]   # (north, east)

    def pt(v, f):
        return (cn + v[0] * f, ce + v[1] * f)

    def ring(pts):
        return s.ring(pts)

    parts = []
    # pylon, hexagonal, rising from the street into the cube's lower point
    parts.append(h.part(ring([(cn + 2.0 * math.cos(math.radians(b)), ce + 2.0 * math.sin(math.radians(b)))
                              for b in range(237 - 360, 237, 60)]), 0, 8.5))
    bottom = top - 3 * step
    n = 4
    # bottom third: inverted pyramid, triangle pointing to the lower corners (opposite the upper ones)
    for i in range(n):
        f = (i + 0.5) / n
        parts.append(h.part(ring([pt(v, -f) for v in upper]), round(bottom + step * i / n, 2), round(bottom + step * (i + 1) / n, 2)))
    # middle third: hexagon between the lower corners (S_i = -u_i) and the upper ones (N_j = u_j)
    for i in range(n):
        f = (i + 0.5) / n
        pts = []
        for k in range(3):
            si = (-upper[k][0], -upper[k][1])
            for j in ((k + 1) % 3, (k + 2) % 3):
                nj = upper[j]
                pts.append((si[0] + (nj[0] - si[0]) * f, si[1] + (nj[1] - si[1]) * f))
        cx = sum(p[0] for p in pts) / 6
        cy = sum(p[1] for p in pts) / 6
        pts.sort(key=lambda p: math.atan2(p[1] - cy, p[0] - cx))
        parts.append(h.part(ring([(cn + p[0], ce + p[1]) for p in pts]),
                            round(bottom + step + step * i / n, 2), round(bottom + step + step * (i + 1) / n, 2)))
    # top third: a three-sided pyramid up to the top corner
    parts.append(h.part(ring([pt(v, 1) for v in upper]), round(top - step, 2), top, round(step, 2), 'pyramidal'))

    hexagon = ring([pt(v, f) for v, f in sorted([(u, 1) for u in upper] + [(u, -1) for u in upper],
                                                key=lambda q: math.atan2(q[0][1] * q[1], q[0][0] * q[1]))])
    return {
        'o': [hexagon],
        'p': parts,
        'v': 57,
        'g': [
            '.....#.....',
            '...##.##...',
            '.##.....##.',
            '#.........#',
            '.##.....##.',
            '...##.##...',
            '.....#.....',
            '....###....',
            '....###....',
            '....###....',
            '....###....',
        ],
    }
