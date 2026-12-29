"""National Museum in Niš: the Archaeological Hall, Nikole Pašića 59, a one-storey corner building round a small court.

The museum has several places in the town (its office at Generala Milojka Lešjanina 14, the Skull Tower, Mediana, the
synagogue gallery). The record's pin stands beside this one, its archaeological exhibition, which OpenStreetMap names as the
National Museum. The building was a bank before (the museum's history page).

One high storey over a stone basement; tiled roofs hipped at both street corners; a front wing on Nikole Pašića, a wide
wing on Aleksandra Nenadovića, a narrow one on Borivoja Gojkovića, and a lower gabled wing behind the court.

Measured: the outline from OpenStreetMap, checked against Esri's aerial picture, where the roofs and the court show; the
eaves (5.6 m), the front ridge (8.7 m) and the west wing's length, solved from four open 360-degree street photographs of
June 2025 (Panoramax) against that outline; the back wing (ridge 7.7, eaves 4.2 m) from one of them. The ridge heights of
the two side wings follow from the front roof's pitch. The sheds south of the west wing are left out. The back of the wide
wing was seen from above only, and its gable there is a guess.

`along` runs with the front from west to east (bearing 102), `out` runs south, away from it.
"""


def draw(h):
    s = h.site(102, 43.3183, 21.8933)
    part, ring = h.part, s.ring
    e = 5.6
    nw, ne, se = (-11.71, -17.04), (14.7, -16.59), (14.37, 2.42)

    def west(o):    # the slanting wall on Borivoja Gojkovića
        return -11.71 - 4.21 * (o + 17.04) / 28.57
    front = ring([nw, ne, (14.6, -8.0), (west(-8.3), -8.3)])
    p = [part(front, 0, 8.7, 8.7 - e, 'hipped'),
         # The wide wing: hipped to the front, a gable to the back.
         part(ring([(2.2, -16.8), ne, (14.5, -3.5), (2.2, -3.5)]), 0, 9.8, 9.8 - e, 'hipped'),
         part(ring([(2.2, -10.2), (14.6, -10.2), se, (2.2, 2.0)]), 0, 9.8, 9.8 - e, 'gabled'),
         # The narrow wing.
         part(ring([(west(-12.5), -12.5), (-7.4, -12.5), (-8.3, 4.1), (west(4.1), 4.1)]), 0, 7.4, 7.4 - e, 'gabled'),
         # The lower wing behind the court.
         part(ring([(-8.3, -1.7), (1.7, -1.4), (1.7, 9.8), (-8.3, 9.8)]), 0, 7.7, 3.5, 'gabled')]
    p[2][5], p[3][5], p[4][5] = 102, 110, 192    # the ways the gabled roofs fall
    outline = [ring([nw, ne, se, (2.2, 2.0), (1.7, 9.8), (-8.3, 9.8), (-8.3, 4.1), (west(4.1), 4.1)]),
               ring([(-7.6, -8.2), (2.2, -8.0), (2.2, -1.4), (-8.0, -1.7)])]
    mark = ['...........',
            '.#########.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    return {'o': outline, 'p': p, 'v': 165, 'g': mark}
