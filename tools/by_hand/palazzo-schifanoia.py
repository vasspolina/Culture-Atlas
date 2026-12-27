"""Palazzo Schifanoia, Ferrara: the Este family's pleasure palace, a long brick front on via Scandiana in two heights.

A low wing begun in 1385 stands at the west end; the tall fifteenth-century body beside it holds the Salone dei Mesi and
the marble portal under the Este unicorn (the city's restoration sheet of 2020 and the Musei di Ferrara photograph records).

Measured: the outline, and the line where the two heights meet, from OpenStreetMap; the hipped west end and the rise of the
tall roof (3.4 m over the eaves) from the section drawing in the restoration sheet; the hip at the east end and the place of
the portal from Esri's aerial picture. Seen in photographs: the street front from the west (Museo Ferrara), the portal.
Estimated: the eaves of the tall body (13.5 m, from the portal and the height of the Salone); the low wing is 0.52 of that in
the street photograph; its roof, the chimneys, and the small attic with an arched window at the joint, seen from one side only.
The mapped block runs on east into low neighbours: these are left out. The garden side is known from above only.

`along` runs east-south-east with the street; `out` runs south, towards the street.
"""


def draw(h):
    s = h.site(106, 44.830474, 11.628959)
    part = h.part
    low, tall = 7.0, 13.5
    f, b = 1.6, -11.2           # the street wall and the garden wall
    j, e = -7.3, 71.1           # where the tall body starts and ends
    west = [(j, f), (-54.2, 1.4), (-54.1, -4.0), (-51.1, -11.6), (j, b)]
    p = [part(s.ring(west), 0, low),
         [[s.box(-51.5, j, b - 0.3, f + 0.5)], low, low + 2.9, 2.9, 'gabled', 106, 0],
         part(s.box(j, e, b, f), 0, tall - 0.8),
         part(s.box(j - 0.4, e + 0.4, b - 0.4, f + 0.4), tall - 0.8, tall),       # the brick cornice
         part(s.box(j - 0.4, e + 0.4, b - 0.4, f + 0.4), tall, tall + 3.4, 3.4, 'hipped')]
    # The low wing's own cornice.
    p.append(part(s.box(-54.2, j, f - 0.4, f + 0.4), low - 0.6, low))
    # The small attic on the low roof at the joint, and the chimney before it.
    p.append([[s.box(-12.0, j, -7.6, -3.4)], low + 1, 11.4, 1.3, 'gabled', 106, 0])
    p.append(part(s.box(-10.4, -9.4, -1.6, -0.6), low + 1, 10.6))
    # The portal: pilasters and arch, the entablature, the panel with the arms, its rounded top.
    c = 9.9
    p += [part(s.box(c - 3.1, c - 1.7, f, f + 0.7), 0, 6.9), part(s.box(c + 1.7, c + 3.1, f, f + 0.7), 0, 6.9),
          part(s.box(c - 1.7, c + 1.7, f, f + 0.5), 5.9, 6.9),
          part(s.box(c - 3.2, c + 3.2, f, f + 0.9), 6.9, 8.0),
          part(s.box(c - 1.9, c + 1.9, f, f + 0.6), 8.0, 11.3),
          part(s.box(c - 1.4, c + 1.4, f, f + 0.6), 11.3, 11.9)]
    # Chimneys on the street slope.
    for a in (c, 33.0, 52.0):
        p.append(part(s.box(a - 0.5, a + 0.5, -0.9, 0.1), tall, tall + 2.4))
    ring = s.ring([(-54.2, 1.4), (-54.1, -4.0), (-51.1, -11.6), (e, b), (e, f), (j, f)])
    # Its mark: the low wing, the tall body with its row of windows, the portal climbing to the eaves.
    mark = ['...########',
            '...########',
            '...#.#.#.#.',
            '####.#.#.#.',
            '#######.###',
            '#.#.##...##',
            '#######.###',
            '#.#.##...##',
            '######...##']
    return {'o': [ring], 'p': p, 'v': 40, 'g': mark}
