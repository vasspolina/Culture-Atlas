"""Museo La Tertulia, Avenida Colombia 5-105 Oeste, Cali, on the old Charco del Burro bend of the Cali river.

Lago & Sáenz (Manuel Lago Franco, Jaime Sáenz Caicedo): the founding building, an open-air theatre and a plaza,
opened 1968; the Sala Subterránea (underground, not drawn) 1971; the auditorium, now the Cinemateca, 1975; the
Taller Escuela block by Benjamín Barney Caldas from 1982.

Sources: the city's heritage file BIC M1-61 (Planeación Municipal, 2014: description and a site plan at a printed
scale, which gives the founding building as a square of about 27 by 26 m in the west of the lot, the auditorium as
an irregular block just east of it, and a cluster of blocks at the Calle 5 Oeste corner); its photographs and the
Wikimedia Commons series "La Tertulia 7-05-2015" (the Cinemateca's prow from the lawn on the avenue, the founding
building's arcade of tall faceted arches, the open-air theatre); Esri World Imagery over the site; OpenStreetMap
(the founding building as way 1314890777, the corner blocks as ways 1314890778 and 1314890779, the theatre
"Ágora del museo", a node for the Cinemateca).

Published: the founding building's two storeys wrapped in a double-height arcade, its plan (heritage site plan), the
corner block being the tallest facade. Estimated: every height (arcade about 6.8 m to a solid band, roof at 9 m,
from the door heights in the photographs; the Cinemateca's prow about 14 m; its stepped roof 3 to 9 m; the corner
block 12 m). OpenStreetMap's square for the founding building lies about 6 m east of where the aerial view and the
plan put it (its east edge runs into the theatre seats), so it is drawn 6 m further west. The Cinemateca is traced
from the aerial view: a broad roof that rises north from the theatre seats to a curved edge, with the prow and a
stair block at its north tip.

Frame: bearing 90 at the pin, so `along` runs east and `out` runs south (out = -north).
"""


def clip(poly, lo, hi):
    """The part of a polygon [(east, north)] between north = lo and north = hi."""
    def cut(pts, keep, y):
        res = []
        for i in range(len(pts)):
            a, b = pts[i - 1], pts[i]
            ia, ib = keep(a[1]), keep(b[1])
            if ia != ib:
                t = (y - a[1]) / (b[1] - a[1])
                res.append((a[0] + t * (b[0] - a[0]), y))
            if ib:
                res.append(b)
        return res
    pts = cut(poly, lambda n: n >= lo, lo)
    return cut(pts, lambda n: n <= hi, hi)


def draw(h):
    lat, lon = h.pin
    s = h.site(90)
    part = h.part

    def ring(pts):                      # (east, north) in metres from the pin
        return s.ring([(e, -n) for e, n in pts])

    def box(e0, e1, n0, n1):
        return ring([(e0, n0), (e1, n0), (e1, n1), (e0, n1)])

    p = []
    # The founding building: a two-storey core inside a gallery 3 m deep, the gallery a ring of tall piers carrying a
    # solid band at the roof.
    E0, E1, N0, N1 = -22.0, 4.0, -18.5, 8.5
    g = 3.0
    p.append(part(box(E0 + g, E1 - g, N0 + g, N1 - g), 0, 9.0))
    band = 6.8
    p.append(part(box(E0, E1, N1 - g, N1), band, 9.0))
    p.append(part(box(E0, E1, N0, N0 + g), band, 9.0))
    p.append(part(box(E0, E0 + g, N0 + g, N1 - g), band, 9.0))
    p.append(part(box(E1 - g, E1, N0 + g, N1 - g), band, 9.0))
    bays, w = 6, 0.7
    for i in range(bays + 1):
        e = E0 + (E1 - E0 - w) * i / bays
        n = N0 + (N1 - N0 - w) * i / bays
        p.append(part(box(e, e + w, N1 - w, N1), 0, band))          # north side
        p.append(part(box(e, e + w, N0, N0 + w), 0, band))          # south side
        if 0 < i < bays:
            p.append(part(box(E0, E0 + w, n, n + w), 0, band))      # west side
            p.append(part(box(E1 - w, E1, n, n + w), 0, band))      # east side

    # The Cinemateca: a broad roof rising north from the theatre seats in steps to a curved edge.
    hall = [(13.0, 11.0), (22.0, 11.0), (30.0, 8.0), (37.5, 3.0), (36.5, -3.0), (29.0, -7.5), (19.0, -7.0), (13.0, -4.0)]
    for lo, hi, top in ((-8.0, -3.0, 3.0), (-3.0, 1.5, 5.0), (1.5, 6.0, 7.0), (6.0, 11.5, 9.0)):
        q = clip(hall, lo, hi)
        if len(q) >= 3:
            p.append(part(ring(q), 0, top))
    # The prow at its north tip, a tall wall-like block with a pointed top that faces the avenue, and the stair block.
    p.append(part(box(14.5, 19.5, 7.0, 13.0), 0, 14.0, 3.5, 'gabled'))
    p.append(part(box(19.5, 25.0, 10.0, 15.5), 0, 10.5))

    # The Taller Escuela and offices at the Calle 5 Oeste corner, as OpenStreetMap outlines them.
    corner = [[-76.5446006, 3.4505816], [-76.5445994, 3.4505269], [-76.5445951, 3.4503318], [-76.5448656, 3.4503259],
              [-76.5448666, 3.450372], [-76.5448124, 3.4503732], [-76.5448134, 3.4504179], [-76.5448169, 3.4505768],
              [-76.5446006, 3.4505816]]
    strip = [[-76.5448666, 3.450372], [-76.5449836, 3.4503694], [-76.5449846, 3.4504141], [-76.5448134, 3.4504179],
             [-76.5448124, 3.4503732], [-76.5448666, 3.450372]]
    p.append(part(corner, 0, 12.0))
    p.append(part(strip, 0, 7.0))

    o = [box(E0, E1, N0, N1), ring(hall), corner, strip]
    # Its mark: the Cinemateca's prow standing over the founding building's arcade.
    mark = ['.#.........',
            '.##........',
            '.###.......',
            '.####......',
            '.#####.....',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from Avenida Colombia and the river: the camera looks south-southeast, so the corner block stands behind.
    return {'o': o, 'p': p, 'v': 160, 'g': mark}
