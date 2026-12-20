"""Quinta Touché, Avenida Independencia at Paseo Bolívar, Chihuahua (George Edward King, built 1901 to 1904 for
Jacobo Touché; burnt 1924, rebuilt 1927 with Catalan vaults; restored 2025 to 2026 and opened in August 2026 as the
Museo de Arte Contemporáneo Águeda Lozano, MACAL).

A red-brick house in an English eclectic manner, two storeys over a raised basement with an attic, under a red hipped
roof with cross gables. Its mark is the round brick tower on the south corner, towards the crossing of the two
streets, which rises a storey above the eaves to a tall red cone. The main door faces Paseo Bolívar (south-east): that
front carries a two-storey white veranda with turned balusters and a gable over it; the second door is on
Independencia (south-west).

Sources: OpenStreetMap way 1491636127 ("Quinta Touche", a Microsoft footprint: a 20 m square turned 45 degrees, too
coarse and set at the wrong angle, so not used); Esri World Imagery, which shows the roof with its gables, the round
tower roof on the south corner and the court on the Bolívar side; the photograph on es.wikipedia "Quinta_toucheee.png"
(the corner from the street crossing: tower, Bolívar front and veranda); press photographs from tiempo.com.mx of the
opening (the Bolívar porch with its arched door, and the galleries). Spanish Wikipedia gives the dates, the architect
and a site of 741 m².

No heights or plan sizes are published. Estimated: the house about 17.6 by 15 m (from the aerial view), the walls to
the eaves at 9 m, the roof ridge at 13 m, the gables to 12.5 m; the tower 6.8 m across, its wall to 12.5 m and the cone
to 17.5 m; the veranda 2.6 m deep with its upper gallery at 4.6 m (all read from the one street photograph, scaled by
the people in it). The orientation (32 degrees) is read from the aerial view, which is somewhat skewed.

`along` runs north-north-east, with the Paseo Bolívar front; `out` runs east-south-east, towards Paseo Bolívar.
"""


def draw(h):
    s = h.site(32)
    part = h.part
    p = []
    # The house: its walls, recessed behind the veranda on the Bolívar side, and the hipped roof over all.
    p.append(part(s.box(-8.1, 9.5, -10.5, 2.0), 0, 9.0))
    p.append(part(s.box(-8.1, -1.0, 2.0, 4.6), 0, 9.0))
    p.append(part(s.box(-8.1, 9.5, -10.5, 4.6), 9.0, 13.0, 4.0, 'hipped'))
    # The veranda on Paseo Bolívar: raised porch, upper gallery, posts.
    p.append(part(s.box(-1.0, 9.5, 2.0, 4.6), 0, 1.4))
    p.append(part(s.box(-1.0, 9.5, 2.0, 4.6), 4.6, 5.0))
    for a in (-0.7, 2.7, 6.1, 9.2):
        p.append(part(s.box(a - 0.15, a + 0.15, 4.3, 4.6), 1.4, 9.0))
    # The gable over the Bolívar front, and the one on the north-west side.
    p.append(part(s.box(0.5, 5.5, -3.0, 4.8), 9.0, 12.5, 3.5, 'gabled'))
    p.append(part(s.box(-0.5, 3.5, -11.6, -10.5), 0, 9.0))
    p.append(part(s.box(-0.5, 3.5, -11.6, -4.0), 9.0, 12.3, 3.3, 'gabled'))
    # The round corner tower: brick to a cornice, then the tall cone.
    p.append(part(s.circle(-7.0, 3.2, 3.4), 0, 12.0))
    p.append(part(s.circle(-7.0, 3.2, 3.7), 12.0, 12.5))
    p.append(part(s.circle(-7.0, 3.2, 3.7), 12.5, 17.5, 5.0, 'cone'))
    # Chimneys.
    p.append(part(s.box(6.6, 7.4, -1.4, -0.6), 9.0, 14.2))
    p.append(part(s.box(-4.4, -3.6, -6.4, -5.6), 9.0, 13.6))
    return {
        'o': [s.ring([(-8.1, -10.5), (-0.5, -10.5), (-0.5, -11.6), (3.5, -11.6), (3.5, -10.5), (9.5, -10.5),
                      (9.5, 4.6), (-5.3, 4.6),
                      (-5.3, 6.1), (-7.0, 6.6), (-8.7, 6.1), (-9.9, 4.9), (-10.4, 3.2), (-9.9, 1.5)])],
        'p': p,
        'v': 335,
        'g': [
            '...#.......',
            '..###......',
            '..###......',
            '.#####..#..',
            '.#####.###.',
            '.##########',
            '.#.#.######',
            '.###.#.#.#.',
            '.#.#.######',
            '.###.#.#.#.',
            '.##########',
        ],
    }
