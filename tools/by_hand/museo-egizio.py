"""Museo Egizio, Turin: the Palazzo dell'Accademia delle Scienze, formerly the Collegio dei Nobili (design attributed to
Carlo Maurizio Vota and Michelangelo Garove, long credited to Guarino Guarini, begun 1679; north wing finished and the
entrance reworked by Giuseppe Maria Talucchi after 1824; rear wing 1874, raised inside in 1913; courtyard canopy by OMA,
2024 onward).

A brick palace in a U round a long court: the main body on Via Accademia delle Scienze, a wing on Via Principe Amedeo
(north, towards Piazza Carignano) and a deeper wing on Via Maria Vittoria (south); the court is closed at the back,
towards Via Eleonora Duse, by a low wing (the Manica Nuova of 1874, top-lit since 1913). OpenStreetMap outlines the U
well (way 23054067) and the rear wing as a separate building (way 192071812), with no heights; both outlines are
followed here, squared off (the pilaster steps of half a metre are left out).

Sources: the measured survey in a Politecnico di Torino thesis (Mastrosimone, 2022) gives the Via Accademia facade as
95 m long and 28 m high, the court facade of the main body 52 m by 28 m, and the rear wing's court facade 52 m by 14 m;
those three figures are published. Photographs on Wikimedia Commons (the Via Accademia front, its corners, the
entrance portico), the cut-away drawing on the city's information panel, and Esri satellite imagery for the roofs:
hipped tiled roofs on the three tall wings, the deepest on the south wing, skylights on the east and rear wings, and a
glazed canopy over the court. The roof heights (4 to 6 m above the 28 m cornice), the rear wing's skylight ridge and
the canopy's height (about 16 m, on extensions of the court's columns) are estimates.

`along` runs north-north-east (bearing 27) along the Via Accademia front, from Via Maria Vittoria (along = -47) to
Via Principe Amedeo (along = 47); `out` runs east-south-east, to the street: the front stands at out = 12.6. The court
lies between along = -26 and 26, out = -25 and -7.5.
"""


def draw(h):
    s = h.site(27.0, 45.06844, 7.68435)
    part = h.part
    # The U of the three tall wings, as OpenStreetMap outlines it.
    u = s.ring([(-47.2, -43.7), (-47.2, 12.6), (46.6, 12.8), (46.6, -37.0),
                (26.2, -37.0), (26.2, -7.5), (-26.2, -7.5), (-26.2, -43.7)])
    rear = s.box(-26.2, 26.2, -36.4, -25.0)
    p = [part(u, 0, 28.0)]
    # Roofs over the 28 m cornice: one long roof over the main body, the whole length of the front; the south wing's
    # behind it is the deepest and tallest, the north wing's flatter.
    p.append(part(s.box(-47.2, 46.6, -7.5, 12.6), 28.0, 33.0, 5.0, 'hipped'))
    p.append(part(s.box(-47.2, -26.2, -43.7, -7.5), 28.0, 34.0, 6.0, 'hipped'))
    p.append(part(s.box(26.2, 46.6, -37.0, -7.5), 28.0, 32.0, 4.0, 'hipped'))
    # The rear wing on the court, 14 m, with the long skylight of the Manica Schiaparelli along its court side.
    p.append(part(rear, 0, 14.0))
    p.append(part(s.box(-24.0, 24.0, -27.5, -22.5), 14.0, 16.0, 2.0, 'gabled'))
    # The glazed canopy over the court.
    p.append(part(s.box(-26.2, 26.2, -22.5, -7.5), 15.4, 16.2))
    # Its mark: the long brick front, three tiers of windows under a hipped roof, the portico at the middle.
    mark = ['.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#...#.#']
    # Seen from Via Accademia delle Scienze, looking west-north-west at the main front.
    return {'o': [u, rear], 'p': p, 'v': 297, 'g': mark}
