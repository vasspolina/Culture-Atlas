"""NMI Museum of History and Culture, Garapan, Saipan: the old Japanese hospital.

Plan: OpenStreetMap's L-shaped outline, which agrees with Esri's aerial. Shapes: four photographs on Flickr, two of the
domed corner entrance from the south-west and two of the arcaded side from the north-east. The round, domed entrance
stands on the outer south-west corner and the cut corner with the museum's sign on the north-east one: read from the
paths in the aerial and the way the wings run in the photographs. No height is published: all are estimated from the
entrance doors (taken as about 3.2 m), the wings about 4.6 m, the drum 6.4 m and the dome's top 8 m.
`along` runs east, `out` runs south, both from the pin.
"""


def draw(h):
    s = h.site(90, 15.2013594, 145.7191711)
    part = h.part
    body = [(-9, -13), (7.8, -13), (9.6, -11.2), (9.6, -0.4), (28, -0.4), (28, 8.7), (-9, 8.7)]
    p = []
    # The plinth, the walls and the parapet, which stands a little proud over a row of small brackets.
    p.append(part(s.ring(body), 0, 4.0))
    p.append(part(s.ring([(-9.2, -13.2), (7.9, -13.2), (9.8, -11.3), (9.8, -0.6), (28.2, -0.6), (28.2, 8.9), (-9.2, 8.9)]), 4.0, 4.6))
    # The cut corner's raised arched panel over the way in on the north-east.
    p.append(part(s.ring([(8.0, -13.2), (9.8, -11.4), (9.4, -11.0), (7.6, -12.8)]), 4.6, 5.1))
    # The entrance: a drum on the south-west corner, a wider banded top, and the dome.
    a, o = -8.4, 8.1
    p.append(part(s.circle(a, o, 2.7), 0, 4.9))
    p.append(part(s.circle(a, o, 2.9), 4.9, 6.4))
    p.append(part(s.circle(a, o, 2.75), 6.4, 8.0, 1.6, 'dome'))
    # Its low steps.
    p.append(part(s.ring([(-11.2, 8.9), (-9.2, 10.9), (-10.7, 12.4), (-12.7, 10.4)]), 0, 0.4))
    mark = ['...........',
            '....###....',
            '...#####...',
            '...#####...',
            '...#####...',
            '###########',
            '#.##...##.#',
            '#.##...##.#',
            '####...####']
    return {'o': [s.ring(body)], 'p': p, 'v': 45, 'g': mark[1:]}
