"""Musee d'arts de Nantes (Palais des Arts, Clement-Marie Josso, finished by Leon-Felix Lenoir, opened 1900; the Cube
and the renovation by Stanton Williams, 2009 to 2017).

The museum is the Palais, a stone block about 64 by 83 m around a patio under a glass roof, and to its west the Cube,
a four-storey gallery building clad in pale stone and marble, joined to the Palais by a bridge over the passage (Cour
Jules Dupre). Sources: the French Wikipedia article (plan, facade, two gallery levels round the patio, four levels in
the Cube); photographs on Wikimedia Commons (the facade on rue Georges-Clemenceau from the parvis and along the street,
the blind side wall on rue Gambetta with the Cube beside it); the Dezeen photograph of the Cube and its bridge; the IGN
orthophoto (the ranges with skylight strips, the stepped glass roof over the patio, the Cube's dark top storey).
OpenStreetMap outlines the Palais and the Cube well; its parts inside the patio (a glass roof stepped from 13 to 16 m)
are kept as mapped, but it gave the outer ranges a hipped roof from 15 to 20 m and the front no pavilions, and the Cube
no height.

No heights are published. Estimated from the photographs, scaled from people and the 5.3 m bays of the front: the
cornice and balustrade of the Palais at 20 m all round; the two front pavilions, which stand 8.5 m forward of the
central body, under pediments to about 24.5 m; low skylight lanterns along the ranges to 22 m; the Cube's stone body
21 m, its dark top storey to 24 m and a smaller top to 25.5 m; the bridge from 6 to 14 m.

`along` runs north-east along the facade on rue Georges-Clemenceau (bearing 59.7), from the south-west pavilion
(along = -14) to the north-east one (along = 50); `out` runs south-east, towards the street: the back of the Palais is
at out = -41, the central body's face at out = 33 and the pavilions' fronts at out = 41.5. The Cube lies at along -47
to -21. The pin is inside the Palais, at the patio.
"""

PALAIS = [[-1.547438, 47.219145], [-1.547443, 47.21915], [-1.547465, 47.219142], [-1.54752, 47.219208],
          [-1.547531, 47.219204], [-1.54762, 47.21931], [-1.547611, 47.219313], [-1.547667, 47.21938],
          [-1.547661, 47.219383], [-1.5479, 47.219668], [-1.54791, 47.219664], [-1.548, 47.219772],
          [-1.547995, 47.219782], [-1.547839, 47.219837], [-1.547834, 47.219831], [-1.547262, 47.220038],
          [-1.547244, 47.220038], [-1.547159, 47.219934], [-1.547172, 47.219929], [-1.546952, 47.219663],
          [-1.546943, 47.219666], [-1.546889, 47.2196], [-1.546878, 47.219604], [-1.546785, 47.219491],
          [-1.546792, 47.219489], [-1.546738, 47.219424], [-1.546748, 47.21942], [-1.546741, 47.219412],
          [-1.546879, 47.219359], [-1.546885, 47.219366], [-1.546894, 47.219363], [-1.546943, 47.219422],
          [-1.547359, 47.219259], [-1.547311, 47.219201], [-1.547322, 47.219197], [-1.547317, 47.219191],
          [-1.547438, 47.219145]]
CUBE = [[-1.548391, 47.219638], [-1.548088, 47.219743], [-1.548083, 47.219737], [-1.547978, 47.219609],
        [-1.547931, 47.219554], [-1.547906, 47.219523], [-1.547967, 47.2195], [-1.547993, 47.219531],
        [-1.548214, 47.219448], [-1.548343, 47.219603], [-1.548356, 47.219599], [-1.548391, 47.219638]]
BRIDGE = [[-1.54793, 47.219554], [-1.547835, 47.219591], [-1.547878, 47.219643], [-1.547976, 47.219606],
          [-1.54793, 47.219554]]


def draw(h):
    s = h.site(59.7, 47.21952, -1.54757)
    part = h.part
    p = []
    # The ranges round the patio, to the cornice and balustrade: back, south-west, north-east, and the front range
    # behind the central body.
    for a0, a1, o0, o1 in ((-14, 50, -41, -26), (-14, 0, -26, 33), (36, 50, -26, 33), (0, 36, 20, 33)):
        p.append(part(s.box(a0, a1, o0, o1), 0, 20.0))
    # The two front pavilions, forward of the central body, each under a pediment facing the street.
    for a0, a1 in ((-14, -0.5), (36, 49.5)):
        p.append(part(s.box(a0, a1, 33, 41.5), 0, 20.0))
        p.append(part(s.box(a0, a1, 24, 41.5), 20.0, 24.5, 4.5, 'gabled'))
    # Skylight lanterns along the ranges.
    for a0, a1, o0, o1 in ((-10, -4, -37, 23), (40, 46, -37, 23), (-4, 40, -37, -31), (4, 32, 24, 30)):
        p.append(part(s.box(a0, a1, o0, o1), 20.0, 22.0, 2.0, 'gabled'))
    # The staircase hall between the front range and the patio, and the patio's stepped glass roof (as mapped).
    p.append(part(s.ring([(35.5, 20.1), (35.5, 10.1), (-0.5, 9.7), (-0.7, 19.8)]), 0, 16.0, 2.0, 'hipped'))
    for ring, direction in (([(29.8, -19.1), (35.7, -24.8), (35.5, 10.1), (29.4, 3.9)], 240),
                            ([(6.4, 3.5), (-0.5, 9.7), (0.3, -26.0), (6.8, -19.5)], 61),
                            ([(0.3, -26.0), (6.8, -19.5), (29.8, -19.1), (35.7, -24.8)], 152),
                            ([(29.4, 3.9), (35.5, 10.1), (-0.5, 9.7), (6.4, 3.5)], 330)):
        p.append([[s.ring(ring)], 0, 14.0, 1.0, 'skillion', direction, 0])
    p.append(part(s.ring([(6.8, -19.5), (6.4, 3.5), (29.4, 3.9), (29.8, -19.1)]), 0, 15.0, 2.0, 'pyramidal'))
    p.append(part(s.ring([(10.4, -15.7), (10.1, -0.2), (25.7, 0.2), (26.1, -15.4)]), 0, 16.0, 2.0, 'pyramidal'))
    # The Cube: its stone body, the dark top storey set in from the edges, and a smaller top.
    p.append(part(CUBE, 0, 21.0))
    p.append(part(s.box(-45, -23, -41, -16), 21.0, 24.0))
    p.append(part(s.box(-43, -25.5, -39, -18.5), 24.0, 25.5))
    # The bridge from the Cube to the Palais over the Cour Jules Dupre.
    p.append(part(BRIDGE, 6.0, 14.0))
    # Its mark: the front, with the pediments of the two pavilions, the colonnade between them, the arches below and
    # the steps of the parvis.
    mark = ['.#.......#.',
            '###.....###',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.##.#.##.#',
            '###########',
            '...#####...']
    # Seen from rue Georges-Clemenceau, looking north-west at the front.
    return {'o': [PALAIS, CUBE], 'p': p, 'v': 330, 'g': mark}
