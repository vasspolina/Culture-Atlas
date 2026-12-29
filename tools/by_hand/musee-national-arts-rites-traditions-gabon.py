"""Musee national des Arts, Rites et Traditions du Gabon, Libreville: the white villa that was the United States embassy.

A two-storey white house with wide eaves and a very low roof. In the middle of the front stands a two-storey portico of square
columns, open above as a loggia, with a flight of steps below and a dark fascia over it that carries the museum's name.
(Former embassy: Gabonactu and Gabonreview.)

Measured: the outline from OpenStreetMap (way 456350870), about 20 by 11 m, with the portico's side squared up.
Estimated from three photographs: first floor 4.7 m, eaves 8.4 m, roof 9.3 m, fascia 9.6 m, the portico's width and columns.
Which way the front faces is read from a street view along the Boulevard de l'Independance with the French embassy ahead: it
looks south-west to the boulevard. Seen: the front from its left, its right and the boulevard. Not seen: the back; the aerial
view shows only trees and shade here. Left out: the gatehouse on the street, whose place could not be fixed.

`along` runs south-east down the front (bearing 129), `out` runs from the back to the front (south-west); origin at the pin.
"""


def draw(h):
    s = h.site(129)
    part, box = h.part, s.box
    A0, A1, B, F = -11.6, 8.2, -6.6, 4.4      # ends, back, front
    P0, P1, PF = -6.4, 3.0, 7.0               # portico
    p = [
        part(box(A0, A1, B, F), 0, 8.0),
        # The balcony floor that runs round the front.
        part(box(A0 - 0.3, A1 + 0.3, B, F + 0.9), 4.3, 4.75),
        # Wide eaves and the low roof.
        part(box(A0 - 1.3, A1 + 1.3, B - 1.2, F + 1.5), 8.0, 8.4),
        part(box(A0 - 1.3, A1 + 1.3, B - 1.2, F + 1.5), 8.4, 9.3, 0.9, 'hipped'),
        # The portico: platform, steps, first floor, roof and dark fascia.
        part(box(P0, P1, F, PF), 0, 0.9),
        part(box(P0 - 0.6, P1 + 0.6, PF, PF + 0.5), 0, 0.72),
        part(box(P0 - 0.9, P1 + 0.9, PF + 0.5, PF + 1.0), 0, 0.54),
        part(box(P0 - 1.2, P1 + 1.2, PF + 1.0, PF + 1.5), 0, 0.36),
        part(box(P0 - 1.5, P1 + 1.5, PF + 1.5, PF + 2.0), 0, 0.18),
        part(box(P0 - 0.2, P1 + 0.2, F, PF + 0.1), 4.2, 4.75),
        part(box(P0 - 1.1, P1 + 1.1, F, PF + 1.1), 8.0, 8.4),
        part(box(P0 - 0.5, P1 + 0.5, F - 3, PF + 0.4), 8.4, 9.6),
    ]
    # Five square columns across the portico's front, on both floors, and one at each side against the house.
    for k in range(5):
        a = P0 + (P1 - P0 - 0.55) * k / 4
        p.append(part(box(a, a + 0.55, PF - 0.55, PF), 0.9, 4.2))
        p.append(part(box(a, a + 0.55, PF - 0.55, PF), 4.75, 8.0))
    # Corner piers of the wings, which carry the balcony.
    for a in (A0 - 0.2, A1 - 0.3):
        p.append(part(box(a, a + 0.5, F + 0.3, F + 0.8), 0, 4.3))
    # The upper hall's bay, standing forward behind the loggia.
    p.append(part(box(-3.4, 0, F, F + 0.7), 4.75, 7.6))
    # Its mark: the fascia, the eaves, the two floors of columns, the steps.
    mark = ['...#####...',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '..#######..',
            '.#########.']
    outline = s.ring([(A0, B), (A1, B), (A1, F), (P1, F), (P1, PF + 2), (P0, PF + 2), (P0, F), (A0, F)])
    # From the forecourt, before the right-hand end: the camera looks north.
    return {'o': [outline], 'p': p, 'v': 14, 'g': mark}
