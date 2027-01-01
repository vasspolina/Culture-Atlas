"""Musée d'art contemporain et multimédia, Kinshasa: the museum is in the socle of the Tour de l'Échangeur de Limete
(Olivier-Clément Cacoub, 1970-74, left unfinished): four concrete tubes 210 m high on a round socle, four curved
concrete fins running out from the socle like a pinwheel, and a viaduct on piers that leads from the ceremony
platform in the south-east up to the socle's terrace.

Sources: OpenStreetMap way 57890331 (socle and fins) and the Esri aerial for every position; French Wikipedia for the
height (210 m), the four tubes, the museum in the socle and the viaduct ("300 m": 240 m measured on the aerial);
photographs from under the viaduct (digitalcongo.org), a drone view (pourelle.info), the tubes' foot and the
exhibition entrance (grandehotelkinshasa.blogspot.com, actualite.cd).

Published: 210 m. Read from the photographs: the viaduct deck and the terrace about 8 m (piers four people high),
each fin rising in a hollow curve to about 12 m at the socle, the balconies round the tubes between about 150 and 176 m, the mast above
188 m. Measured on the drone view against the height: the shaft 16 m across (tubes 7 m), 24 m at the balconies.

along runs east, out runs south (bearing 90) from the pin, which is the tower's foot.
"""
import math


def draw(h):
    s = h.site(90)
    P = []

    def ring(pts, base, top):
        P.append(h.part(s.ring(pts), base, top))

    # Socle: the court, the terrace ring the viaduct lands on, the steps under the tubes.
    P.append(h.part(s.circle(0, 0, 35, 48), 0, 5))
    P.append(h.part(s.arc(0, 0, 24, 35, 0, 360, 48), 5, 8))
    P.append(h.part(s.circle(0, 0, 14, 24), 5, 10))

    # The four tubes, their balconies, the mast. The square of tubes faces the viaduct (two tubes side by side from it).
    c, d = math.cos(math.radians(37.2)), math.sin(math.radians(37.2))
    for x, y in ((4.6, 4.6), (-4.6, 4.6), (-4.6, -4.6), (4.6, -4.6)):
        a, o = x * c - y * d, x * d + y * c
        P.append(h.part(s.circle(a, o, 3.5, 16), 10, 188))
        for b in (152, 161, 170):
            P.append(h.part(s.circle(a * 1.3, o * 1.3, 6, 16), b, b + 6))
    P.append(h.part(s.circle(0, 0, 1.5, 8), 188, 210))

    # The fins: wedge-shaped shells, low at the tip, 12 m where they meet the socle.
    fins = [((7.7, -34.8), (-0.1, -35.4), (18.1, -89.0), (3.4, -91.0)),
            ((35.5, 7.7), (36.9, 0.6), (89.5, 18.3), (90.2, 3.5)),
            ((-8.9, 35.9), (-1.9, 36.8), (-17.8, 90.4), (-2.0, 91.0)),
            ((-35.3, -5.6), (-36.1, 0.4), (-88.3, -17.1), (-90.2, -2.1))]
    for i1, i2, o1, o2 in fins:
        m1 = ((i1[0] + o1[0]) / 2, (i1[1] + o1[1]) / 2)
        m2 = ((i2[0] + o2[0]) / 2, (i2[1] + o2[1]) / 2)
        P.append(s.slope((o1, o2), (m1, m2), 0, 3.5))
        ring([m1, m2, i2, i1], 0, 3.5)
        P.append(s.slope((m1, m2), (i1, i2), 3.5, 12))

    # The viaduct from the south-east: deck on piers, the last stretch coming down to the platform.
    a0, a1 = (20.5, 26.5), (166.0, 218.0)
    n = math.hypot(a1[0] - a0[0], a1[1] - a0[1])
    u = ((a1[0] - a0[0]) / n, (a1[1] - a0[1]) / n)
    w = (-u[1], u[0])

    def across(t, half):
        return [(a0[0] + u[0] * t + w[0] * half, a0[1] + u[1] * t + w[1] * half),
                (a0[0] + u[0] * t - w[0] * half, a0[1] + u[1] * t - w[1] * half)]
    level = n - 40
    p, q = across(0, 4), across(level, 4)
    ring([p[0], p[1], q[1], q[0]], 6.5, 8)
    e = across(n, 4)
    P.append(s.slope((e[0], e[1]), (q[0], q[1]), 0, 8))
    for k in range(1, 9):
        t = level * k / 8.5
        c, d = across(t - .8, 3), across(t + .8, 3)
        ring([c[0], c[1], d[1], d[0]], 0, 6.5)

    halls = [(35.6, 31.5), (33.9, 20.4), (35.5, 7.7), (89.5, 18.3), (90.2, 3.5), (36.9, 0.6), (35.9, -11.8), (29.0, -22.9),
             (19.2, -31.1), (7.7, -34.8), (18.1, -89.0), (3.4, -91.0), (-0.1, -35.4), (-11.7, -33.8), (-21.5, -27.9),
             (-31.4, -16.7), (-35.3, -5.6), (-88.3, -17.1), (-90.2, -2.1), (-36.1, 0.4), (-35.3, 10.5), (-29.7, 21.2),
             (-20.8, 31.1), (-8.9, 35.9), (-17.8, 90.4), (-2.0, 91.0), (-1.9, 36.8), (13.7, 38.6), (27.5, 37.9)]
    return {
        'o': [s.ring(halls), s.ring([p[0], p[1], e[1], e[0]])],
        'p': P,
        'v': 322,           # up the viaduct, at the tower
        'g': ['.....#.....',
              '.....#.....',
              '....###....',
              '....###....',
              '.....#.....',
              '.....#.....',
              '.....#.....',
              '.....#.....',
              '#....#....#',
              '##..###..##',
              '###########'],
    }
