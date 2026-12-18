"""Museo Arqueologico Nacional, Madrid (Palacio de Biblioteca y Museos Nacionales: Francisco Jareno, 1866 to 1884,
finished by Antonio Ruiz de Salces, 1892; the museum's half renovated by Juan Pablo Rodriguez Frade, reopened 2014).

The museum fills the eastern half of the palace it shares with the Biblioteca Nacional: its entrance is the Serrano
front (Calle de Serrano 13), the library's the Recoletos front with the pedimented portico. OpenStreetMap outlines the
whole palace well (a rectangle of about 134 by 122 m, the two open courts of the library and a light slot), but its
heights (12.8 to 22.4 m, levels times 3.2) are guesses. The outline is kept, squared in the frame below; the parts
are new, from photographs on Wikimedia Commons: an aerial view of the Recoletos front with its four slate corner domes
and the roofs behind (Biblioteca-Nacional-271112.jpg), the Recoletos portico
(National_Library_of_Spain_(Madrid).jpg) and the Serrano front with its two stacked colonnades and flat balustraded top
(National_Archaeological_Museum_of_Spain,_Madrid_(15299325957).jpg). Plan dimensions are taken from the mapped
outline. No heights are published: the cornice (21 m), the corner pavilions (22 m) under domes rising to 30 m, the
slate roofs (to 25.5 m), the Recoletos pediment (27 m), the central hall (28 m) and the inner block (16 m) are
estimated from the photographs, scaled by the facade's mapped width and the statues and doors. The ground rises about
5 m from Recoletos to Serrano; the model stands on one level, at heights between the two fronts.

`along` runs north-north-east (bearing 19.2) along both long fronts, from the south-west corner on the Paseo de
Recoletos; `out` runs east-south-east from the Recoletos front (out = 0) to the Serrano front (out = 121.5).
"""


def draw(h):
    s = h.site(19.2, 40.422860, -3.690342)
    part = h.part
    # The mapped outline, squared in along/out: the Recoletos portico stands 3.7 m forward, the Serrano body 0.2 m;
    # inside, the library's two open courts and the light slot behind the portico.
    outline = [s.ring([(0, 0), (56.6, 0), (56.6, -3.7), (77.3, -3.7), (77.3, 0), (133.6, 0), (133.6, 121.5),
                       (82.6, 121.5), (82.6, 121.7), (51, 121.7), (51, 121.5), (0, 121.5)]),
               s.ring([(12, 12), (12, 32), (40, 32), (40, 12)]),
               s.ring([(93.5, 12), (93.5, 32), (121.5, 32), (121.5, 12)]),
               s.ring([(49, 40.2), (49, 46.3), (84.5, 46.3), (84.5, 40.2)])]
    p = []
    CORNICE, ROOF = 21.0, 25.5

    def rng(a0, a1, o0, o1, top=ROOF, wall=CORNICE, shape='hipped'):
        p.append(part(s.box(a0, a1, o0, o1), 0, top, top - wall, shape))

    # The four fronts, one range deep, under slate roofs.
    rng(12, 121.6, 0, 12)          # Recoletos (library)
    rng(12, 121.6, 109.5, 121.5)   # Serrano (museum)
    rng(0, 12, 12, 109.5)          # south, Calle de Villanueva
    rng(121.6, 133.6, 12, 109.5)   # north, towards Plaza de Colon
    # Corner pavilions under square slate domes.
    for a0, o0 in ((0, 0), (121.6, 0), (0, 109.5), (121.6, 109.5)):
        p.append(part(s.box(a0, a0 + 12, o0, o0 + 12), 0, 30.0, 8.0, 'dome'))
    # Recoletos: the library's portico, a pediment over six columns, with the vestibule range behind it.
    p.append(part(s.box(56.6, 77.3, -3.7, 12), 0, 27.0, 6.0, 'gabled'))
    rng(56.6, 77.3, 12, 28)
    # Serrano: the museum's central body, two colonnades under a flat balustraded top, standing a little forward.
    p.append(part(s.box(51, 82.6, 105, 121.7), 0, 22.5))
    # Inside: the low block of galleries and stacks round the library's two open courts and the light slot.
    p.append(part(s.box(40, 56.6, 12, 32), 0, 16.0))
    p.append(part(s.box(77.3, 93.5, 12, 32), 0, 16.0))
    p.append(part(s.box(12, 49, 44, 109.5), 0, 16.0))
    p.append(part(s.box(84.5, 121.6, 44, 109.5), 0, 16.0))
    p.append(part(s.box(49, 84.5, 46, 109.5), 0, 16.0))
    # The long slate range across the middle, behind the courts, seen in the aerial view.
    rng(12, 121.6, 32, 44, top=24.5, wall=20.0)
    # The great central hall on the axis, under a tall hipped roof.
    p.append(part(s.box(51.6, 82.4, 46.3, 77.1), 0, 28.0, 7.0, 'hipped'))
    # Its mark: the Serrano front, domed corners, the two colonnades and the steps.
    mark = ['.#.......#.',
            '###.....###',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '...#####...',
            '..#######..']
    # From Calle de Serrano, looking west-north-west at the museum's front.
    return {'o': outline, 'p': p, 'v': 289, 'g': mark}
