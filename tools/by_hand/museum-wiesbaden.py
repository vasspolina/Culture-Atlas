"""Museum Wiesbaden, Friedrich-Ebert-Allee 2: three wings by Theodor Fischer, built 1912 to 1920 (city of Wiesbaden).

A stone front with two long wings under hipped roofs, a colonnade along the pavement below them, and between them a lower
entrance range with a columned portico and an eight-sided drum carrying a glass dome.

Measured: walls, eaves and ridges from the state survey's building model (Hessen LoD2, INSPIRE WFS), above the street at
109 m; OpenStreetMap's outline agrees to within about two metres. The model leaves out the drum and dome: these are scaled
from a photograph of the front against the surveyed ridges (drum 22 m, dome 25.3 m, figures on it to about 28 m). Seen in
photographs: the street front (city of Wiesbaden, the museum's site) and the roofs from above (Esri World Imagery).
Estimated: the depth of the drum behind the portico, the skylights on the rear building, and the height of the flat-roofed
porch at the very back. The sides and back were seen from the air only.

`along` runs north with the street front (bearing 355.5), `out` east, away from the street.
"""
import math


def draw(h):
    s = h.site(355.5)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, to=None, across=0):
        p.append([[ring], base, top, rise, shape, to, across])

    # The street wings, each with a low colonnade along the pavement.
    for a, b in ((7.5, 47.5), (-52.6, -12.5)):
        roof(box(a, b, -16.4, -3), 0, 22.8, 6, 'hipped')
        p.append(part(box(a, b, -20.5, -16.4), 0, 3.8))
    # The wings running back on either side; the north one ends in a broader block.
    roof(box(36, 47.2, -4, 38), 0, 21.3, 4.7, 'gabled')
    roof(box(27.7, 47.7, 37, 50), 0, 23, 6.4, 'hipped')
    roof(box(-52, -40.8, -4, 37.7), 0, 20.8, 3.6, 'gabled')
    # The entrance range, its portico of four columns above the steps, and the drum with its dome.
    mid = -2.5
    roof(box(-12.5, 7.5, -11.7, -3), 0, 17.9, 4.7, 'gabled')
    p.append(part(box(-8.4, 3.4, -16.4, -11.7), 0, 1.7))
    for i in range(4):
        p.append(part(s.circle(mid - 4.35 + 2.9 * i, -14, .55, 10), 1.7, 11))
    p.append(part(box(mid - 5.1, mid + 5.1, -14.7, -11.7), 11, 13.2))
    roof(box(mid - 5.4, mid + 5.4, -15, -8.5), 13.2, 15.4, 2.2, 'gabled', None, 1)

    def eight(r):
        return s.ring([(mid + r * math.cos(math.radians(22.5 + 45 * i)), -6 + r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)])
    p.append(part(eight(5.4), 13, 21.3))
    p.append(part(eight(5.8), 21.3, 22))
    roof(eight(4.8), 22, 25.3, 3.3, 'dome')
    p.append(part(s.circle(mid, -6, .5, 8), 25.2, 28))
    # The flat-roofed galleries behind.
    p.append(part(box(-27.5, 36, -3, 19.9), 0, 15.9))
    # The lower rear building: flat in the middle, its roofs falling to either side, with corner pavilions and an apse at the back.
    p.append(part(box(-18.7, 14, 19.8, 55.1), 0, 11.7))
    roof(box(14, 20.1, 19.8, 54.1), 0, 11.7, 2.6, 'skillion', 356)
    roof(box(-24.8, -18.7, 19.8, 54.1), 0, 11.7, 2.2, 'skillion', 176)
    p.append(part(box(-18.6, 14, 55.1, 59.3), 0, 10.5))
    roof(box(-6.9, 2, 53.1, 59.3), 0, 13.4, 2.6, 'skillion', 86)
    p.append(part(s.circle(-2.4, 64.4, 4.9, 28), 0, 10.6))
    roof(box(-16.5, -5.6, 59.3, 67.9), 0, 10.5, 2.6, 'skillion', 86)
    roof(box(14, 20.2, 54.1, 68.4), 0, 10.9, 2.2, 'hipped')
    roof(box(-24.9, -16.5, 54.1, 68.4), 0, 11.4, 2.8, 'hipped')
    p.append(part(box(-13, 7.5, 65.4, 73.6), 0, 4.5))
    for a in (-9.5, 3):
        roof(box(a - 3, a + 3, 32, 38), 11.7, 13.4, 1.5, 'pyramidal')

    outline = s.ring([(47.5, -20.5), (47.7, 50), (27.7, 50), (27.7, 37), (36, 37), (36, 19.9), (20.1, 19.9), (20.2, 68.4), (14, 68.4), (7.5, 65.4), (7.5, 73.6), (-13, 73.6),
                      (-13, 68.4), (-24.9, 68.4), (-24.8, 19.9), (-27.5, 19.9), (-27.5, -3), (-40.8, -3), (-40.8, 37.7), (-52, 37.7), (-52.6, -20.5), (-12.5, -20.5), (-12.5, -16.4), (7.5, -16.4), (7.5, -20.5)])
    # The dome on its drum over the portico, between the two long wings.
    mark = ['.....#.....',
            '....###....',
            '#...###...#',
            '##.#####.##',
            '###..#..###',
            '#.#.###.#.#',
            '#.#######.#',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '#.#######.#']
    return {'o': [outline], 'p': p, 'v': 90, 'g': mark}
