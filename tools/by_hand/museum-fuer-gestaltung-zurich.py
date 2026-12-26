"""Museum für Gestaltung Zürich, Ausstellungsstrasse 60 (Adolf Steger and Karl Egender, opened in 1933).

The museum's part of the former school of arts and crafts: a plain flat-topped head block on the street, standing on round
columns at its open south-east end, and the long exhibition hall behind it, whose middle rises above a lower strip on each
side. The tall school wing that the hall runs into is a different institution's and is left out, as is the school's
newer building to the north-west.

Measured: outlines from OpenStreetMap; heights from swisstopo's lidar surface model (2024) above the street (405.7 m).
The garden side lies about 1.7 m lower. Seen in a photograph (Wikimedia Commons): the head block from the south; the hall
was seen only from above. Estimated from the photograph: the height and depth of the open ground floor and its columns.

`along` runs north-east away from the street, `out` south-east toward the park.
"""


def draw(h):
    s = h.site(47.5, 47.3828, 8.53637)
    part, box = h.part, s.box
    outer = s.ring([(-40.4, -56.2), (23.7, -56.2), (23.7, -31.2), (-25.4, -31.2), (-25.4, -17.1), (-40.4, -17.1)])
    p = []
    # The head block: a glazed ground floor, set back at the open end, the block above it, and two boxes on its roof.
    p.append(part(box(-40.1, -25.4, -55.9, -28.5), 0, 3.2))
    p.append(part(box(-40.4, -25.4, -56.2, -17.1), 3.2, 14.6))
    for a in (-39.6, -35.5, -26.2):
        p.append(part(s.circle(a, -17.9, .45, 12), 0, 3.2))
    p.append(part(s.circle(-39.6, -23.2, .45, 12), 0, 3.2))
    p.append(part(box(-32.7, -30.3, -48.6, -41), 14.6, 15.8))
    p.append(part(box(-29, -25.8, -51.6, -48), 14.6, 15.2))
    # The exhibition hall: a low strip on each side, the raised middle in two steps, and a rooflight.
    p.append(part(box(-25.4, 23.7, -56.2, -31.2), 0, 5.1))
    p.append(part(box(-25.4, 23.7, -52.8, -41.6), 5.1, 13.1))
    p.append(part(box(-25.4, 23.7, -41.6, -34.8), 5.1, 12.1))
    p.append(part(box(13.4, 23.7, -48, -46), 13.1, 13.8))

    # Its mark: the head block on its columns with the window band under the roof, and the lower hall beside it.
    mark = ['######.....',
            '#....#.....',
            '######.....',
            '###########',
            '###########',
            '######.#.#.',
            '######.....',
            '#..#.######',
            '#..#.######']
    # From the park by the street, looking north.
    return {'o': [outer], 'p': p, 'v': 0, 'g': mark}
