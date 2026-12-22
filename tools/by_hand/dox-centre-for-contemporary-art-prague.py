"""DOX Centre for Contemporary Art, Poupětova 1, Holešovice, Prague (a former factory block rebuilt by Ivan Kroupa
Architects, opened 2008; the Gulliver airship on its roof by Leoš Válka, Martin Rajniš and David Kubík, 2016).

The block fills the corner of Poupětova (south) and Osadní (west). Sources: OpenStreetMap's building outlines here
(RÚIAN-derived, which match the aerial view to a metre or two), the museum's OSM node (50.10679, 14.44755), Esri
aerial imagery, and Wikimedia Commons photographs: the corner from Poupětova and Osadní ("DOX Centre for Contemporary
Art.jpg"), the Osadní front with the airship over the gate ("DOX ul. Osadní 1.jpg"), the courtyard panorama ("DOX
objekt panorama.jpg"), and Jan Slavík's 2016 views of Gulliver from above and from the courtyard. Published: Gulliver
is 42.2 m long and 9.35 m across at most (Czech Wikipedia), it joins two roof terraces of different heights and its
floor slopes gently toward the nose. Estimated from photographs (cars and storeys): the two-storey painted corner on
Poupětova 11 m, the poster wall at the Osadní gate 5 m, the old factory wing with big windows along the north of the
courtyard 19 to 20 m, the three-storey Poupětova wing 12 to 15 m, the thin slab between the yards 18 m, the set-back
block with the DOX sign 22 m; the airship's axis at about 18.5 m above the courtyard. Gulliver's plan follows its
OpenStreetMap outline, tail to the north-west over the factory wing, nose to the south-east over the Poupětova roof.
Left out: the cobbled courtyard and the café yard, both open to the sky.

`along` runs east along Poupětova, `out` runs south; both in metres from 50.107 N, 14.4475 E (the courtyard). The pin
in the record (50.107, 14.449) is about 110 m east of the building, on the next block.
"""
import math


def draw(h):
    s = h.site(90, 50.107, 14.4475)
    part = h.part

    def r(pts):                       # points given as (east, north)
        return s.ring([(x, -y) for x, y in pts])

    def b(x0, x1, y0, y1):
        return r([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])

    p = []
    # The painted corner of Poupětova and Osadní: two tall storeys, a parking terrace on top.
    corner = [(-42, -6), (-30, -6), (-30, -14), (-28, -13), (-27, -19), (-20, -19), (-20, -26), (-41, -27)]
    p.append(part(r(corner), 0, 11.0))
    # The low poster wall and gate on Osadní, into the courtyard.
    p.append(part(b(-42, -31, 0, 10), 0, 5.0))
    # The old factory wing on the north side of the courtyard, its end on Osadní a little higher.
    p.append(part(b(-43, -31, 10, 25.5), 0, 20.0))
    p.append(part(r([(-31, 10), (-3, 10), (-2, 26), (-31, 25.5)]), 0, 19.0))
    # North of the café yard.
    p.append(part(b(-3, 14, 16, 26), 0, 15.0))
    # The Poupětova wing under Gulliver's nose: the lower roof terrace.
    p.append(part(r([(-20, -26), (14, -25.4), (14, -5), (-3, -5), (-3, -13), (-21, -14)]), 0, 12.0))
    # The thin slab between the courtyards, running back from Poupětova.
    p.append(part(b(14, 22.5, -25.4, 24), 0, 18.0))
    # The east block: three storeys on Poupětova, and set back behind them the tall block with the DOX sign.
    p.append(part(r([(22.5, -25), (55, -24), (54.5, -7), (22.5, -7)]), 0, 15.0))
    p.append(part(r([(22.5, -7), (50, -7), (49, 17), (49, 20), (35, 21), (23, 23)]), 0, 22.0))

    # Gulliver: a long hull in stacked layers, each a fuller-than-elliptic plan, on the axis from tail to nose.
    mid = s.at(-11.0, 0.5)
    g = h.site(138.8, mid[1], mid[0])
    half, rad, axis = 21.1, 4.7, 18.5
    n = 7
    for k in range(n):
        z0, z1 = -rad + 2 * rad * k / n, -rad + 2 * rad * (k + 1) / n
        zm = (z0 + z1) / 2
        f = math.sqrt(max(0.0, 1 - (zm / rad) ** 2))
        L, W = half * f ** 0.5, rad * f
        pts = []
        for i in range(32):
            t = 2 * math.pi * i / 32
            c, sn = math.cos(t), math.sin(t)
            pts.append((L * c, W * math.copysign(abs(sn) ** 0.7, sn)))
        p.append(part(g.ring(pts), axis + z0, axis + z1))

    outline = [r(corner), b(-42, -31, 0, 10), r([(-43, 10), (-3, 10), (-2, 26), (-43, 25.5)]),
               r([(-20, -26), (23, -25), (55, -24), (54, -8), (50, -7), (49, 20), (35, 21), (23, 23), (-2, 26),
                  (-3, -5), (-3, -13), (-21, -14)])]
    mark = [
        "...........",
        "..#######..",
        ".#########.",
        "..#######..",
        "...........",
        "#......####",
        "#.###.#####",
        "###########",
        "###########",
        "###########",
    ]
    return {'o': outline, 'p': p, 'v': 50, 'g': mark}
