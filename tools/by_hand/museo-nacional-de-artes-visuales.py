"""Museo Nacional de Artes Visuales, Parque Rodó, Montevideo (Tomás Giribaldi 2283).

The museum moved here in 1912, into an exhibition pavilion of the new Parque Rodó (a two-storey
neoclassical hall with a pylon portico, seen in the archive photographs 00645FMHGE and 00646FMHGE on
Wikimedia Commons). Clorindo Testa remodelled it in the 1970s, wrapping it in the present flat-roofed
two-storey shell; the south front on Giribaldi carries his red, blue and yellow sunshades under a
deep eave. A new upper room for temporary shows was added in 1986.

Sources: es.wikipedia (history, two storeys, room areas: sala 2 1,015 m2 on the ground floor, salas 4
and 5 634 and 570 m2 above, around a central void); Commons photographs of the coloured south front
(entrance and garden) and of the grey north side over the park; Esri World Imagery at zoom 19 for the
roof plan: a central hall lit by five banks of roof glazing, flanking flat wings, a lower entrance
block on the south front with two X-braced skylights. OpenStreetMap maps the building (way
949353491, building=civic) inside the museum's grounds (way 175956021); its outline matches the
aerial view and is kept as `o`.

Published: two storeys, the room areas. Estimated from photographs: the wings 11 m to the eave, the
north strip 10.5 m, the roof glazing rising to 13.5 m, the entrance block 9 m. The positions of the
hall, wings and entrance block are measured off the aerial view.

Frame: `along` runs east along the Giribaldi front (bearing 86.3, the mapped outline's long edges),
`out` runs south towards Giribaldi; origin at the record's pin, which sits on the building's west edge.
"""


def draw(h):
    s = h.site(86.3)
    P = h.part
    o = s.ring([(15.6, 22.5), (15.6, 21.0), (6.2, 21.0), (6.2, 17.3), (2.2, 17.3), (2.0, 4.0), (2.2, -10.1),
                (15.6, -10.1), (15.6, -20.0), (40.8, -19.9), (56.4, -19.9), (56.3, 17.7), (41.8, 17.7),
                (41.8, 22.5)])
    p = [
        P(s.box(2.1, 15.6, -10.1, 17.5), 0, 11),          # west wing
        P(s.box(15.6, 41.8, -20.0, -12.0), 0, 10.5),      # north strip, the park side
        P(s.box(15.6, 33.5, -12.0, 17.7), 0, 11),         # central hall
        P(s.box(33.5, 56.4, -19.9, 17.7), 0, 11),         # east wing
        P(s.box(15.6, 41.8, 17.7, 22.5), 0, 9),           # entrance block on Giribaldi
        P(s.box(6.2, 15.6, 17.3, 21.0), 0, 4),            # low front piece beside it
    ]
    # five banks of roof glazing over the central hall
    for i in range(5):
        o0 = -11.0 + i * 5.2
        p.append(P(s.box(17.5, 31.5, o0, o0 + 4.6), 11, 13.5, 2.5, 'skillion'))
    return {
        'o': [o],
        'p': p,
        'v': 356.3,
        'g': [
            '...........',
            '###########',
            '.#########.',
            '.#.......#.',
            '.#########.',
            '.#.......#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########',
            '...........',
        ],
    }
