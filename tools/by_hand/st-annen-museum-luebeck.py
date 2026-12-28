"""St. Annen-Museum, Lübeck (Museumsquartier St. Annen), St. Annen-Straße 15: the brick convent of St Anne around its
cloister court, the Kunsthalle of 2003 as a tall closed brick block on the foundations of the burnt convent church,
the church's street wall with its two pointed portals and stair turret, and the lower ranges down to An der Mauer.

Sources: Schleswig-Holstein's open image-based surface model (bDOM, 20 cm, flown April 2023) and terrain model for every
height and roof slope; the open LoD2 building model of Germany (basemap.de) for the walls; OpenStreetMap for the court in
the church ruin; the museum's own aerial picture, which marks the whole quarter, for what belongs to it; its photographs
of the street wall and the courts. Dates: kunsthalle-st-annen.de/geschichte (convent founded 1502, finished 1515; church
burnt 1843; Kunsthalle by Ingo Siegmund and Georg Konermann-Dall).
Not drawn: the synagogue next door and the small houses on Düvekenstraße, which are other owners' buildings.

Measured: all ridges, eaves and flat roofs, to about .3 m; the Kunsthalle parapet 19.5 m, the convent ridges 17.4 m.
Estimated from the photographs: the portals in the street wall, the steps of the street gable, the turret's cap.

along runs north-east with St. Annen-Straße (bearing 50); out runs south-east, from the street to An der Mauer.
Heights from the pavement of St. Annen-Straße. An der Mauer lies 2.3 m lower, so the walls there stand that much taller.
"""


def draw(h):
    s = h.site(50, 53.862778, 10.689167)
    P = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        P.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    def ring(pts, base, top):
        P.append(h.part(s.ring(pts), base, top))

    def lean(a0, a1, o0, o1, base, top, roof, d):
        p = h.part(s.box(a0, a1, o0, o1), base, top, roof, 'skillion')
        p[5] = d
        P.append(p)

    # The convent: four ranges round the cloister court.
    box(-38.2, -23.8, -36.7, 5.8, 0, 17.4, 6.6, 'gabled')
    box(-31, -1, -37.8, -30.4, 0, 15.3, 4.2, 'gabled')
    box(-7, .8, -36.3, -12, 0, 15.3, 4.6, 'gabled')
    box(-8.6, 1.2, -14, 7.2, 0, 17.1, 6, 'gabled')
    box(-30, 4.8, -.9, 15.4, 0, 17.4, 6.6, 'gabled')
    # Stepped gable on the street.
    for a0, a1, t in ((-38.2, -23.8, 11.2), (-37.6, -24.5, 14.1), (-35.3, -27.5, 16.4), (-32.8, -29.7, 18.5)):
        box(a0, a1, -37.4, -36.7, 0 if t < 12 else {14.1: 11.2, 16.4: 14.1, 18.5: 16.4}[t], t)
    # What stands of the church: the corner pier, the street wall with two portals, the stair turret.
    box(-1.6, .8, -37.4, -36.3, 0, 13.9)
    box(-.2, .8, -36.3, -29.5, 0, 13.7)
    w0, w1 = -34.9, -34
    for a0, a1, b, t in ((.8, 2.6, 0, 7.6), (4.2, 8.4, 0, 7.6), (10.8, 18, 0, 7.6),
                         (2.6, 4.2, 4.1, 7.6), (2.6, 3, 3, 4.1), (3.8, 4.2, 3, 4.1),
                         (8.4, 10.8, 4.8, 7.6), (8.4, 9, 3.4, 4.8), (10.2, 10.8, 3.4, 4.8),
                         (8.3, 10.9, 7.6, 9.2)):
        box(a0, a1, w0, w1, b, t)
    P.append(h.part(s.circle(19.7, -35.3, 1.75, 8), 0, 16.2))
    P.append(h.part(s.circle(19.7, -35.3, 1.75, 8), 16.2, 17.2, 1, 'pyramidal'))
    box(17.2, 18.4, -35.9, -34, 0, 14.6)
    # Entrance hall inside the church walls, round its open court.
    lean(.8, 4.4, -34, -1, 0, 8.6, 1.2, 50)
    ring([(4.4, -34), (7, -34), (7, -22.3), (12, -22.3), (12, -34), (15.6, -34), (15.6, -15), (4.4, -15)], 0, 7.3)
    lean(15.6, 21.3, -34, -10, 0, 8.6, 1.2, 230)
    box(15.9, 23, -10, 11.7, 0, 7.4)
    # The Kunsthalle: closed walls, the roof just below the parapet, a lower deck in the middle, glass strips across.
    k = [(4.1, -14.8), (15.1, -15.1), (15.9, 11.6), (13.2, 15.2), (12.3, 15.7), (8.7, 15.8), (6.2, 13.6), (4.9, 13.6)]
    ring(k, 0, 17.9)
    ring([(4.1, -14.8), (15.1, -15.1), (15.5, -.4), (4.5, -.4)], 17.9, 19.1)
    ring([(4.7, 5.6), (15.7, 5.6)] + k[2:], 17.9, 19.3)
    box(4.5, 5, -.4, 5.6, 17.9, 19.4)
    box(15.1, 15.6, -.4, 5.6, 17.9, 19.4)
    for o in (-13.4, -10.6, -7.8, -5, -2.2, 6.6, 9.4):
        box(5.6, 14.6, o, o + 1.3, 19.1, 19.6)
    # South wing down to An der Mauer, hipped at its end.
    box(-29.7, -20, 9.5, 57.8, 0, 13.8, 3.9, 'half-hipped')
    # Range across the garden, the low passage behind it, the range on An der Mauer.
    box(-20.4, 9.5, 35.2, 46.8, 0, 13.1, 6.4, 'gabled')
    box(-20, 9.5, 46.8, 49.2, 0, 2.5)
    box(-20, -16.1, 46.8, 49.2, 2.5, 9.7)
    box(-24, 24.9, 49.2, 56.1, 0, 10.2, 4.4, 'hipped')
    # Ranges round the small court at the north-east.
    box(8.3, 15.2, 22.5, 42.2, 0, 10.7, 4.9, 'gabled')
    box(20.4, 26.3, 22, 42.2, 0, 10.9, 4.6, 'gabled')
    box(10, 23.4, 20, 25, 0, 10.9, 4.2, 'gabled')
    box(8.3, 26.3, 37.8, 46.6, 0, 10.8, 4.2, 'gabled')
    box(16, 27.6, 11.7, 24, 0, 11.6, 5, 'gabled')
    # South-west corner on An der Mauer: the street range and the workshop with a low green roof behind it.
    box(-51, -29.7, 52.2, 58.6, 0, 10.2, 4, 'gabled')
    box(-51.3, -38.8, 41.2, 52.2, 0, 6.6, .8, 'gabled')
    box(-38.8, -29.7, 45.6, 52.2, 0, 5.8)
    o = s.ring([(-38.2, -37.4), (.8, -37.4), (.8, -34.9), (18, -34.9), (18, -37), (21.4, -37), (21.4, -10), (23, -10), (23, 11.7),
                (27.6, 11.7), (27.6, 20), (26.3, 20), (26.3, 46.6), (24.9, 46.6), (24.9, 56.1), (-20, 56.1), (-20, 57.8), (-29.7, 58.6),
                (-51.3, 58.6), (-51.3, 41.2), (-38.8, 41.2), (-38.8, 45.6), (-29.7, 45.6), (-29.7, 5.8), (-38.2, 5.8)])
    return {
        'o': [o],
        'p': P,
        'v': 170,           # from the air over the street to the north, as the street wall and the Kunsthalle show together
        'g': ['...#...#...',
              '..###..#...',
              '###########',
              '###########',
              '####.######',
              '####.###.##',
              '####.###.##',
              '####.######'],
    }
