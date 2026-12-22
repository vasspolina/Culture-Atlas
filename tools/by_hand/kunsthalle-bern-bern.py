"""Kunsthalle Bern, Helvetiaplatz 1, Kirchenfeld (built 1917 to 1918 by the Verein der Kunsthalle Bern, opened
5 October 1918; a protected monument, KGS 703).

A low exhibition hall in a stripped classical manner: one tall, almost windowless storey of rendered walls under a flat
parapet, with a narrower upper storey set on its middle (six windows to the square, a shallow hipped roof of red
tiles), and on the front to Helvetiaplatz a semicircular entrance portico of square columns under a curved
entablature lettered "Kunsthalle". The massing was read from four Wikimedia Commons photographs (category "Kunsthalle
Bern": "Bern Kunsthalle DSC04962.jpg" and "La Kunsthalle de Berne (Suisse) (28741967007).jpg", both straight on to the
front, "Kunsthalle Bern.JPG" from the south-west corner, and "Bern Kunsthalle DSC04965.jpg"). No aerial view was
checked, so the roof of the main storey is drawn flat, as the corner photograph shows it from the street.

Plan: OpenStreetMap's outline (way 40422384, "Kunsthalle Bern", Orthofotos Bern), a block 25.7 m along the front by
19.1 m deep with the portico standing out 5 m from it; taken as it is for `o` and for the main storey. No height is
published; all heights are estimates scaled from the straight-on photographs against the 25.7 m front: main parapet
7.5 m, the portico's entablature 6.6 m, the upper storey's eaves 10 m and its roof 1.8 m high. The upper storey is
13.4 m wide in the photographs; its depth (13 m) and its setback from the front (3 m) are estimated from the corner view.

`along` runs north-north-west (bearing 350) along the entrance front, from its south corner (along 0) to its north
corner (along 25.7); `out` runs east-north-east into the building from the front (out 0) to the back (out 19.1); the
portico stands at out 0 to -5, centred on along 12.85. The pin stands inside the building.
"""

OUTLINE = [[7.4492453, 46.9442818], [7.4492514, 46.9442865], [7.4492591, 46.944291], [7.4492666, 46.9442941],
           [7.4492756, 46.9442968], [7.4492842, 46.9442983], [7.4492827, 46.9443045], [7.4492868, 46.9443049],
           [7.4492802, 46.9443304], [7.4492763, 46.9443456], [7.4492696, 46.9443713], [7.4495166, 46.9444017],
           [7.4495173, 46.9443991], [7.4495763, 46.9441745], [7.4495461, 46.9441708], [7.449471, 46.9441615],
           [7.4494335, 46.9441569], [7.4493285, 46.9441439], [7.4493224, 46.9441689], [7.4493205, 46.9441765],
           [7.4493186, 46.9441841], [7.4493124, 46.9442091], [7.4493083, 46.9442086], [7.4493068, 46.9442143],
           [7.4492977, 46.9442138], [7.4492881, 46.9442142], [7.4492786, 46.9442156], [7.4492695, 46.944218],
           [7.4492611, 46.9442213], [7.4492534, 46.9442254], [7.4492686, 46.9442378], [7.4492648, 46.9442534],
           [7.4492611, 46.9442683], [7.4492401, 46.9442763], [7.4492453, 46.9442818]]

FRONT, DEEP = 25.7, 19.1
MID = 12.85
PARAPET = 7.5


def draw(h):
    import math
    s = h.site(350, 46.9441439, 7.4493285)
    P = []
    # the main storey: the exhibition halls
    P.append(h.part(s.box(0, FRONT, 0, DEEP), 0, PARAPET))
    # the upper storey on its middle, with its shallow hipped roof
    P.append(h.part(s.box(MID - 6.7, MID + 6.7, 3, 16), PARAPET, 11.8, 1.8, 'hipped'))

    def half(r, depth, n=12):
        pts = [(MID + r * math.cos(math.pi * i / n), -depth * math.sin(math.pi * i / n)) for i in range(n + 1)]
        return pts

    # the semicircular portico: steps, square columns round its edge, the curved entablature
    P.append(h.part(s.ring([(MID - 5.5, 0)] + half(5.5, 5.0)[::-1][1:-1] + [(MID + 5.5, 0)]), 0, 0.6))
    for i in range(1, 6):
        t = math.pi * i / 6
        a, o = MID + 5.0 * math.cos(t), -4.5 * math.sin(t)
        P.append(h.part(s.box(a - 0.35, a + 0.35, o - 0.35, o + 0.35), 0.6, 5.5))
    for a in (MID - 5.0, MID + 5.0):
        P.append(h.part(s.box(a - 0.35, a + 0.35, -0.7, 0), 0.6, 5.5))
    P.append(h.part(s.ring([(MID - 5.5, 0)] + half(5.5, 5.0)[::-1][1:-1] + [(MID + 5.5, 0)]), 5.5, 6.6))

    g = ['...#####...',
         '..#######..',
         '..#.#.#.#..',
         '..#######..',
         '###########',
         '####...####',
         '###.....###',
         '##.#.#.#.##',
         '##.#.#.#.##',
         '##.#.#.#.##',
         '###########']
    return {'o': [OUTLINE], 'p': P, 'v': 80, 'g': g}
