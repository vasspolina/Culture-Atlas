"""Pirelli HangarBicocca, Via Chiese 2, Milan: the former Breda/Ansaldo works, an exhibition space since 2004.

Three buildings in one line, running north-north-east beside the railway:
  the Shed (1920s, brick, a row of gabled bays whose ridges run across the building),
  the Navate (three naves, joined to the others in the 1960s; the wide north-west nave is the tall one), and
  the Cubo (1950s, square in plan under a barrel vault; electric turbines were tested in it), at the north-east end of
  the two lower naves. The tall nave runs on past the Cubo.

Sources: the OpenStreetMap outline (way 182859287, "Pirelli HangarBicocca"), which is a clean rectangle set in the
frame below and is kept for every edge; an Esri World Imagery view (roof divisions, the Shed's bays, the Cubo's vault
and its shadow); Wikimedia Commons photographs "Milano - HangarBicocca - Esterno" and "HangarBicocca, vue du haut du
Hangar" (the south-west end: brick Shed gables in front of the metal-clad end of the tall nave, whose top is flat over
its north-west half and falls towards the south-east); English Wikipedia and the Lombardy heritage record (the Navate
about 30 m high; Cubo square with a barrel vault).
Published: the Navate's height, about 30 m. Estimated: everything else; the fall of the nave roofs from the photographs
and the light on the roof slopes in the aerial view, the Cubo at the nave's height from its shadow (equal in length to
the tall nave's), the lower naves at 18 m, the Shed at 7 m eaves and 11 m ridges, its seven bays from the aerial view.

Frame: `along` runs 28 degrees east of north from the pin (in the Shed), with the building's length; `out` runs
square to it, towards the railway (south-east). Shed along -15.8..69, naves 69..252, Cubo 187..214.4.
"""


def draw(h):
    s = h.site(28)
    P = h.part
    parts = []

    # the Shed: seven brick bays, each a gable whose ridge runs across the building
    a0, a1, o0, o1 = -15.8, 69.0, -26.0, 5.7
    n = 7
    w = (a1 - a0) / n
    for i in range(n):
        parts.append(P(s.box(a0 + i * w, a0 + (i + 1) * w, o0, o1), 0, 11, 4, 'gabled'))

    # the tall north-west nave: flat over its north-west half at 30 m, falling to about 23 m at the south-east eave
    A0, A1 = 69.0, 252.0
    parts.append(P(s.box(A0, A1, -31.8, -14.0), 0, 30))
    for (q0, q1, top) in [(-14.0, -9.5, 29), (-9.5, -5.0, 27), (-5.0, -0.5, 25), (-0.5, 3.0, 23)]:
        parts.append(P(s.box(A0, A1, q0, q1), 0, top))

    # the two lower naves, each flat at its north-west edge and falling to the south-east
    B0, B1 = 69.5, 187.0
    for (f0, f1, slopes) in [(3.0, 7.0, [(7.0, 10.5, 17), (10.5, 14.0, 16), (14.0, 17.0, 15)]),
                             (17.0, 23.0, [(23.0, 26.0, 17), (26.0, 29.0, 16), (29.0, 31.2, 15)])]:
        parts.append(P(s.box(B0, B1, f0, f1), 0, 18))
        for q0, q1, top in slopes:
            parts.append(P(s.box(B0, B1, q0, q1), 0, top))

    # the Cubo: square, under a barrel vault whose axis runs with the building
    cubo = P(s.box(187.0, 214.4, 3.0, 31.2), 0, 30, 7, 'round')
    cubo[6] = 1     # ridge along, across the slightly longer side
    parts.append(cubo)

    o = [s.ring([(-15.8, -26.0), (69.0, -26.0), (69.0, -31.8), (252.0, -31.8), (252.0, 3.0), (214.4, 3.0),
                 (214.4, 31.2), (69.5, 31.2), (69.5, 5.7), (-15.8, 5.7)])]

    g = ['#####......',
         '######.....',
         '#######....',
         '########...',
         '########...',
         '########...',
         '...........',
         '.#...#...#.',
         '###.###.###',
         '###.###.###',
         '###########']

    return {'o': o, 'p': parts, 'v': 60, 'g': g}
