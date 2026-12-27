"""Bildergalerie von Sanssouci, Im Park Sanssouci 4, Potsdam: Johann Gottfried Buering's picture gallery for Frederick II
(the architect as OpenStreetMap gives him), east of the palace.

One long single-storey yellow gallery on a terrace, a low roof behind a parapet, and in the middle a rounded bay under a
copper dome with a square clock lantern.

Measured: the plan from OpenStreetMap (way 40486840) and the state's building model (LoD2, basemap.de), which agree on the
ends and the small bays; the middle bay is set halfway between them, as the building model and every photograph have it
(OpenStreetMap draws it 2.5 m too far west). The lantern's eave (17.7 m) and top (19.5 m) are from the building model.
Its ridge of 13.8 m for the whole gallery is not used: that is the dome's height, and in the photographs the gallery's
roof stands well below it. Scaled from straight-on photographs instead: the eave (8.2 m), the ridge (11.6 m) and the
dome (9 to 13.8 m).
Estimated: the terrace (1 m; its extent from the aerial photograph) and the eagle on the lantern.
The Kastellanhaus joined to the back is another building and is left out.
Seen: the garden front from three distances, the lantern, the aerial view; the back only from above.

`along` runs east with the front (bearing 86.7), `out` runs south into the garden; the front is at out = -5.
"""
import math


def draw(h):
    s = h.site(86.7, 52.4038, 13.041)
    part, box = h.part, s.box
    m = 6.75
    west, east, front, back = m - 47.95, m + 47.95, -5.1, -19.1
    p = []

    def bay(a, half, deep, o, sign):
        """A shallow curved bay: the piece of a circle that stands `deep` in front of the wall over a width of 2 half."""
        r = (half * half + deep * deep) / (2 * deep)
        t = math.asin(half / r)
        n = 10
        return [(a + r * math.sin(-t + 2 * t * i / n), o + sign * (r * math.cos(-t + 2 * t * i / n) - r + deep)) for i in range(n + 1)]

    # The terrace and its stairs.
    p.append(part(box(m - 44.5, m + 44.5, front - .5, 5.2), 0, 1))
    p.append(part(s.ring(bay(m, 5.4, 2.6, 5.2, 1)), 0, .6))

    # The gallery: walls, parapet, the low hipped roof.
    p.append(part(box(west, east, back, front), 0, 8.2))
    p.append(part(box(west - .3, east + .3, back - .3, front + .3), 7.7, 8.2))
    p.append(part(box(west + .4, east - .4, front - .5, front), 8.2, 8.9))
    p.append(part(box(west + .8, east - .8, back + .5, front - .6), 8.2, 11.6, 3.4, 'hipped'))
    # The two small bays with their raised parapets.
    for a in (m - 23.9, m + 23.9):
        p.append(part(s.ring([(a - 3.1, front - .6), (a - 3.1, front), (a - 1.9, front + 1), (a + 1.9, front + 1), (a + 3.1, front), (a + 3.1, front - .6)]), 0, 8.8))
        p.append(part(box(a - 2, a + 2, front - .5, front + .7), 8.8, 9.5))

    # The middle: rounded front and back, the attic, the dome and the clock lantern with its urns.
    f, b = bay(m, 7, 2, front, 1), bay(m, 7, 2, back, -1)
    ring = [(m - 7, front - 2)] + f + [(m + 7, front - 2)]
    p.append(part(s.ring(ring), 0, 8.9))
    p.append(part(s.ring([(m - 7, back + 2)] + b + [(m + 7, back + 2)]), 0, 8.2))
    p.append(part(s.ring(b + [(a, o - .5) for a, o in reversed(f)]), 8.1, 9.3))
    c = -12.1
    p.append(part(s.circle(m, c, 7.1, 32), 9.2, 13.8, 4.4, 'dome'))
    p.append(part(box(m - 2.9, m + 2.9, c - 2.9, c + 2.9), 12.4, 13.9))
    p.append(part(box(m - 2.2, m + 2.2, c - 2.2, c + 2.2), 13.9, 17.3))
    p.append(part(box(m - 2.7, m + 2.7, c - 2.7, c + 2.7), 17.3, 17.7))
    p.append(part(box(m - 2.5, m + 2.5, c - 2.5, c + 2.5), 17.7, 18.8, 1.1, 'mansard'))
    p.append(part(box(m - 1.1, m + 1.1, c - 1.1, c + 1.1), 18.7, 19.5))
    p.append(part(s.circle(m, c, .45, 8), 19.5, 20.5))
    for da in (-2.9, 2.9):
        for do in (-2.9, 2.9):
            p.append(part(s.circle(m + da, c + do, .35, 8), 13.2, 15.2))
    # The sculpture group over the middle bay.
    p.append(part(box(m - 1.8, m + 1.8, front - .2, front + 1.2), 8.9, 10.6, 1.2, 'gabled'))
    p[-1][6] = 1

    outline = s.ring([(west, front), (m - 26, front), (m - 25.8, front + 1), (m - 22, front + 1), (m - 20.8, front)] + f
                     + [(m + 20.8, front), (m + 22, front + 1), (m + 25.8, front + 1), (m + 27, front), (east, front), (east, back)]
                     + b[::-1] + [(west, back)])
    # The long front with its tall windows, the dome and the lantern in the middle.
    mark = ['.....#.....',
            '....###....',
            '....#.#....',
            '....###....',
            '...#####...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 356.7, 'g': mark}
