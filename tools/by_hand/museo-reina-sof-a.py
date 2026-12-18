"""Museo Nacional Centro de Arte Reina Sofia, Madrid (hospital block: Hermosilla and Francesco Sabatini, 1756 to 1788;
glass lift towers: Ian Ritchie with Castro and Onzono, 1988; extension: Jean Nouvel, 2005).

OpenStreetMap outlines the Sabatini building well (four wings round the cloister garden, the two end blocks of the long
front, the three lift towers) but gives it no parts and no height, and maps Nouvel's three buildings as separate ways
(the exhibition building, the library, the auditorium) with no roof over them. Here the plan positions are taken from
those outlines; the heights are read from photographs (Wikimedia Commons: "Museo Nacional Centro de Arte Reina Sofia -
2020.jpg", "Reina Sofia museum.jpg", "Edificio Nouvel, MNCARS, Madrid.jpg", "Ampliacion Reina Sofia.jpg").
Published: the towers' height, about 35 m (Ian Ritchie Architects). Estimated: the hospital's cornice at 27 m (four
tall storeys on a basement, the towers standing about a storey above it), its low tiled roofs, the heights of Nouvel's
three buildings (20 to 23 m) and of his roof, which the photographs show passing just over the old cornice (27.5 to
29 m); the roof's edge beyond the three buildings and its one opening over the court are drawn from memory of the plan,
where the real roof has several smaller openings.
`along` runs south-east with the long front on the plaza (bearing 119); `out` runs south-west, from the plaza through
the cloister to Nouvel's buildings on the Ronda de Atocha. The plaza front is at out = -66, the cloister garden lies
between out = -50 and 9, Nouvel's roof between out = 31 and 131. Two towers stand on the plaza front and the third on
the north-west side.
"""


def draw(h):
    s = h.site(119, 40.408049, -3.694422)
    part = h.part
    p = []
    eave, ridge = 27.0, 29.0

    def wing(a0, a1, o0, o1, roof='hipped'):
        p.append(part(s.box(a0, a1, o0, o1), 0, ridge if roof else eave, ridge - eave if roof else 0, roof))
    # The hospital: four wings round the cloister garden.
    wing(-56, 62, -66, -50)          # the front on the plaza
    wing(-56, -38.5, -66, 5.3)       # north-west
    wing(45, 62, -66, 5.3)           # south-east
    wing(-49, 55, 9.3, 30.8)         # south-west, the deepest
    wing(-49, -38.5, 5.3, 9.3, '')
    wing(45, 55, 5.3, 9.3, '')
    wing(-4.4, 10.9, 30.8, 43.8, '')  # the stair block on its back
    # The two end blocks that lengthen the plaza front to 167 m.
    wing(-80.4, -61.3, -67.5, -51.2)
    wing(-61.3, -56, -67.5, -45.5, '')
    wing(67.7, 87, -65.8, -50)
    wing(62, 67.7, -67.2, -44.4, '')

    # The lift towers: a glass shaft off the wall, a narrow bridge to it, the lift gear on top.
    def tower(a0, a1, o0, o1, bridge):
        p.append(part(s.box(a0, a1, o0, o1), 0, 35.0))
        am, om = (a0 + a1) / 2, (o0 + o1) / 2
        p.append(part(s.box(am - 2.6, am + 2.6, om - 1.6, om + 1.6), 35.0, 37.0))
        p.append(part(s.box(*bridge), 0, eave))
    tower(23.2, 31.7, -76.6, -71.3, (26.2, 28.6, -71.3, -66))
    tower(-25.0, -16.5, -77.0, -71.6, (-21.9, -19.6, -71.6, -66))
    tower(-64.2, -53.1, 8.3, 19.8, (-53.1, -49, 11.5, 16.6))

    # Nouvel's three buildings, round their own court.
    p.append(part(s.box(-60.7, -30.6, 34, 91), 0, 22.0))                                   # exhibition rooms
    p.append(part(s.ring([(22.2, 40.1), (-16.7, 84.4), (-4.9, 99.2), (36.1, 52.4)]), 0, 20.0))   # library
    p.append(part(s.ring([(-70.3, 96), (-65, 91.5), (-17, 93), (-18.5, 121), (-23, 125),
                          (-65, 122.5), (-70.2, 118)]), 0, 23.0))                         # auditorium
    # His roof: one thin plate over all three, past them on every side, with an opening over the court.
    roof = s.ring([(-78, 31), (28, 31), (43, 50), (-22, 131), (-78, 131)])
    opening = s.ring([(-24, 44), (6, 44), (-9, 64), (-24, 79)])
    p.append([[roof, opening], 27.5, 29.0, 0, '', None, 0])

    # The ground it covers: the mapped hospital with Nouvel's three buildings joined to its back, less the cloister.
    hospital = [s.of(q) for q in h.mapped['o'][0][:-1]]
    i = min(range(len(hospital)), key=lambda n: abs(hospital[n][0] + 49.3) + abs(hospital[n][1] - 30.9))
    nouvel = [(-55.1, 33.9), (-55, 38.7), (-60.7, 38.7), (-60.7, 91.7), (-70.4, 91), (-70.1, 121.9), (-22.9, 125),
              (-22.6, 120.6), (-18.5, 120.9), (-16.8, 94.7), (-14.7, 90.5), (-4.9, 99.2), (36.1, 52.4), (22.2, 40.1),
              (-16.7, 84.4), (-18.9, 86.9), (-30.5, 85.5), (-30.7, 33.9), (-41.6, 33.9), (-41.6, 30.8)]
    ground = s.ring(hospital[:i + 1] + nouvel)
    cloister = s.box(-38.5, 45, -50, 9.3)
    # Its mark: the long plaza front with the two glass towers standing above the cornice.
    mark = ['..##...##..',
            '..##...##..',
            '###########',
            '#.##.#.##.#',
            '###########',
            '#.##.#.##.#',
            '###########',
            '#.##.#.##.#',
            '###########']
    # Seen from the plaza: the camera looks south-west at the front and its two towers.
    return {'o': [ground, cloister], 'p': p, 'v': 209, 'g': mark}
