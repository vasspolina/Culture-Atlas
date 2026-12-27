"""Museo Cabanas (Hospicio Cabanas), Plaza Tapatia, Guadalajara: one low storey round 23 courts, the domed chapel in the middle.

Architect: Manuel Tolsa. Published: the whole is 7.5 m high except the chapel and the kitchen on the middle axis, and
the chapel's dome rises to 32.5 m (UNESCO's nomination file and list entry).
Plan: OpenStreetMap's outline, its courts and the chapel's cross, which agree with Esri's aerial. The kitchen's block and
dome are placed from the aerial.
Scaled from Flickr photographs, with the chapel's mapped length and the published heights as the measure: nave parapet
17.6 m, crossing block 19.8 m, drum to 27.2 m, the pediment on the plaza about 10 m, the bell gable 16 m.
Estimated: the kitchen, seen only from above (block 10 m, dome 15 m). The arcades of the two middle courts are not cut.
`along` runs east from the plaza through the chapel (bearing 88.7), `out` runs south, from 20.676545 N, 103.337599 W.
"""
from math import cos, pi, sin

COURTS = [(-59.8, -45.3, -99.5, -84.0), (-40.5, -27.0, -99.0, -84.2), (-15.7, -5.5, -99.0, -84.0), (13.6, 32.2, -97.8, -80.4),
          (42.9, 54.3, -97.5, -80.3), (67.5, 83.8, -99.5, -74.7), (67.6, 86.8, -60.9, -14.9), (5.8, 51.0, -59.8, -14.2),
          (-54.3, -26.3, -50.5, -23.8), (-25.0, -12.3, -73.2, -64.7), (-7.7, 4.2, -73.0, -64.5), (-40.0, -31.4, -73.7, -64.3),
          (-63.3, -50.8, -73.3, -61.5), (-62.6, -50.4, -12.6, -0.9), (-59.2, -44.4, 10.4, 24.2), (-39.7, -26.9, 10.9, 23.9),
          (-39.5, -31.1, -9.3, -0.8), (-25.0, -12.4, -9.0, -0.6), (-15.6, -5.5, 11.0, 24.6), (-7.7, 4.2, -8.8, -0.5),
          (15.6, 31.9, 6.0, 22.8), (43.1, 54.3, 5.5, 22.8), (67.6, 86.5, -4.5, 27.2)]


def draw(h):
    s = h.site(88.7, 20.676545, -103.337599)
    part = h.part
    rings = [s.box(-70.4, 94.8, -110.2, 35.0)] + [s.box(*c) for c in COURTS]
    p = [[rings, 0, 7.5, 0, '', None, 0]]
    c, x = -38.6, -11.9                                              # the chapel's middle
    # The portico on the plaza: steps, six columns, the pediment.
    p.append(part(s.box(-73.6, -70.4, c - 10.4, c + 10.4), 0, 0.5))
    p.append(part(s.box(-72.8, -70.4, c - 9.8, c + 9.8), 0.5, 1.0))
    for i in range(6):
        p.append(part(s.circle(-71.6, c - 8.5 + i * 3.4, 0.5, 10), 1.0, 6.4))
    p.append(part(s.box(-72.2, -70.4, c - 9.2, c + 9.2), 6.4, 7.3))
    gable = part(s.box(-72.5, -64.0, c - 10.2, c + 10.2), 7.3, 10.3, 2.8, 'gabled')
    gable[6] = 1
    p.append(gable)
    # The chapel: the long nave, its parapet, the crossing block and transepts.
    p.append(part(s.box(-18.6, -5.2, -62.6, -14.6), 0, 16.3))
    for o0, o1 in ((-62.6, -45.2), (-32.6, -14.6)):
        p.append(part(s.box(-18.6, -18.0, o0, o1), 16.3, 17.6))
        p.append(part(s.box(-5.8, -5.2, o0, o1), 16.3, 17.6))
    p.append(part(s.box(-18.6, -5.2, -62.6, -62.0), 16.3, 17.6))
    p.append(part(s.box(-18.6, -5.2, -15.2, -14.6), 16.3, 17.6))
    p.append(part(s.box(-25.2, 0.4, -45.0, -32.8), 0, 18.4))
    p.append(part(s.box(-25.5, 0.7, -45.3, -32.5), 18.4, 18.8))
    p.append(part(s.box(-24.8, 0.0, -44.6, -33.2), 18.8, 19.8))
    # The porch of three arches in the first court and the bell gable over it.
    p.append(part(s.box(-28.0, -25.2, c - 7.3, c + 7.3), 0, 8.1))
    p.append(part(s.box(-26.6, -25.2, c - 4.8, c + 4.8), 8.1, 9.6))
    p.append(part(s.box(-26.6, -25.2, c - 3.0, c + 3.0), 9.6, 12.2))
    p.append(part(s.box(-26.6, -25.2, c - 1.5, c + 1.5), 12.2, 15.4))
    p.append(part(s.box(-26.7, -25.1, c - 1.8, c + 1.8), 15.4, 16.2))
    # The drum with its ring of columns, the balustrade, the dome and the lantern.
    p.append(part(s.circle(x, c, 5.0), 19.8, 24.8))
    for i in range(16):
        t = 2 * pi * i / 16
        p.append(part(s.circle(x + 5.9 * cos(t), c + 5.9 * sin(t), 0.4, 8), 19.8, 24.8))
    p.append(part(s.circle(x, c, 6.7), 24.8, 26.0))
    p.append(part(s.circle(x, c, 6.3), 26.0, 27.2))
    p.append(part(s.circle(x, c, 5.4), 27.2, 29.6, 2.4, 'dome'))
    p.append(part(s.circle(x, c, 1.1, 12), 29.2, 31.2))
    p.append(part(s.circle(x, c, 0.8, 12), 31.2, 32.5, 1.3, 'cone'))
    # The kitchen on the same axis: a block with a half vault at each end and a small dome.
    p.append(part(s.box(54.2, 67.0, -52.8, -24.6), 0, 9.2))
    p.append(part(s.circle(61.0, -46.5, 5.0, 24), 9.2, 11.2, 2.0, 'dome'))
    p.append(part(s.circle(61.0, -30.9, 5.0, 24), 9.2, 11.2, 2.0, 'dome'))
    p.append(part(s.circle(61.0, c, 5.7, 24), 9.2, 10.6))
    p.append(part(s.circle(61.0, c, 5.5, 24), 10.6, 15.0, 4.4, 'dome'))
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#.#.#...',
            '...#####...',
            '.#########.',
            '.....#.....',
            '###.###.###',
            '#..#####..#',
            '##.#.#.#.##',
            '##.#.#.#.##']
    return {'o': rings, 'p': p, 'v': 88.7, 'g': mark}
