"""National Theatre, Kampala (Uganda National Cultural Centre): Peatfield & Bodgener, opened in 1959: a front block
whose upper floors, behind a pierced concrete screen, curve inward round the forecourt above an open ground floor
on columns, with the auditorium and the stage standing higher behind it.

The plan is OpenStreetMap's outline (the way named National Theater), which fits the Esri aerial picture; the curve
of the front is drawn as one arc through its mapped points, and the auditorium and stage are placed from their
roofs on that picture. No heights are published. Heights are counted on photographs of the front (Architectuul,
Building Design, Dreamstime, TripAdvisor): an open ground floor of about 3.3 m under a screen two storeys high
gives 10 m; the block with the theatre's name stands about 3 m above that in the views from the road. The stage is
taken as high as the auditorium.
`along` runs east-south-east (bearing 109), `out` runs south-south-west, to the forecourt.
"""
import math


def draw(h):
    s = h.site(109, 0.315833, 32.589167)
    part, box = h.part, s.box
    c = (-13.55, 34.5)

    def front(r):
        return [(c[0] + r * math.cos(math.radians(a)), c[1] + r * math.sin(math.radians(a))) for a in range(-16, -113, -8)]
    back = [(-21.7, -10.0), (5.7, -10.0), (5.7, -13.5), (16.8, -13.4), (16.1, 25.9)]
    p = [
        # The front block: the open ground floor set back behind columns, the screened floors above.
        part(s.ring(front(21.4)[:1] + front(23.9)[1:-1] + front(21.4)[-1:] + back), 0, 3.3),
        part(s.ring(front(21.4) + back), 3.3, 10.0),
        # The auditorium and the stage.
        part(box(-14.0, 0.0, -6.5, 8.8), 0, 13.0),
        part(box(3.4, 11.9, -7.0, 8.7), 0, 13.0),
    ]
    for a in range(-24, -108, -12):
        x, y = c[0] + 21.9 * math.cos(math.radians(a)), c[1] + 21.9 * math.sin(math.radians(a))
        p.append(part(box(x - 0.2, x + 0.2, y - 0.2, y + 0.2), 0, 3.3))
    outline = s.ring(front(21.4) + back)
    # The screened front curving over the open ground floor, the auditorium block above it.
    mark = ['...........',
            '...........',
            '....####...',
            '....####...',
            '###########',
            '#.#.#.#.#.#',
            '.#.#.#.#.#.',
            '#.#.#.#.#.#',
            '###########',
            '.#..#.#..#.',
            '.#..#.#..#.']
    return {'o': [outline], 'p': p, 'v': 45, 'g': mark}
