"""Museu Nacional de Arte, Avenida Ho Chi Min 1233, Maputo: a white three-storey building of the mid-1960s put up for the
Goan association of the city, the national art museum since after independence. No architect was found in a source.

Seen: two Flickr photographs of the street front (three floors: a recessed glazed ground floor under a deep marble-edged
canopy with the name on it, a band of windows, a blank wall, a second band in a projecting frame; the blank gable wall
at the left end) and Esri's satellite view (one low gabled roof, its ridge parallel to the street, the pale sheet
toward the street and the dark sheet behind).

Measured: the plan, OpenStreetMap's (way 255757248), 20.8 by 23.8 m, and the ridge's place, from the satellite view.
Estimated from the front photograph, by the door and the people: the canopy (4 m), the parapet (11.5 m), the ridge (13 m).
The back of the building was seen only from above.

`along` runs east-south-east down the avenue front, `out` runs south-south-west, away from the avenue.
"""


def draw(h):
    s = h.site(121.6)
    part = h.part
    A, F, B = 10.4, -11.9, 11.9
    p = []
    # Ground floor glazing set back under the upper floors, between end walls.
    p.append(part(s.box(-A, A, F + 1.2, B), 0, 4.0))
    p.append(part(s.box(A - 0.5, A, F, B), 0, 4.0))
    p.append(part(s.box(-A, -A + 0.5, F, B), 0, 4.0))
    p.append(part(s.box(A - 5.0, A - 4.5, F, F + 1.2), 0, 3.7))
    for i in range(8):
        a = -A + 1.6 + 1.7 * i
        p.append(part(s.box(a, a + 0.35, F + 0.7, F + 1.2), 0.6, 3.7))
    # The canopy over the pavement, running past the west corner.
    p.append(part(s.box(-A - 2.0, A, F - 2.6, F + 1.2), 3.7, 4.4))
    # The two upper floors.
    p.append(part(s.box(-A, A, F, B), 4.0, 10.6))
    # The frame of the upper row of windows, and the sill of the lower one.
    p.append(part(s.box(-A + 0.4, A - 1.0, F - 0.6, F), 10.0, 10.3))
    p.append(part(s.box(-A + 0.4, A - 1.0, F - 0.6, F), 8.3, 8.6))
    p.append(part(s.box(-A + 0.4, -A + 0.7, F - 0.6, F), 8.6, 10.0))
    p.append(part(s.box(A - 1.3, A - 1.0, F - 0.6, F), 8.6, 10.0))
    p.append(part(s.box(-A + 0.4, A - 1.0, F - 0.4, F), 6.3, 6.6))
    # The front parapet and the low gabled roof behind it.
    p.append(part(s.box(-A, A, F, F + 0.5), 10.6, 11.5))
    p.append([[s.box(-A, A, F + 0.5, -1.9)], 10.6, 13.0, 2.0, 'skillion', 31.6, 0])
    p.append([[s.box(-A, A, -1.9, B)], 10.6, 13.0, 2.4, 'skillion', 211.6, 0])

    mark = ['###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '.#.#.#.#..#',
            '.#.#.#.#..#',
            '###########']
    return {'o': [s.box(-A, A, F, B)], 'p': p, 'v': 235, 'g': mark}
