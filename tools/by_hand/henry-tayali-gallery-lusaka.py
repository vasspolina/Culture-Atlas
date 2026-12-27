"""Henry Tayali Visual Arts Centre, Lusaka Showgrounds (an old tobacco shed, a gallery since 1989).

From two photographs of its named east front (Lusaka Art Scene blog, 2009, and a later visitor's) and Esri's aerial
view. Two bays side by side, each under one slope that is high on the south and falls to the north, so that the second
stands above the first with a slatted band between them; a flat canopy over the door in the northern bay.

Which building: the front in the 2009 photograph looks at the setting sun behind it, so it faces east, and the aerial
view shows one building here with two such roofs, high side south, above a paved forecourt. It stands about 29 m
south-west of the record's pin. The outline is OpenStreetMap's (from Microsoft), 16.4 by 17.8 m; in the aerial view the
roof lies some 3 m further north. Estimated from the door in the photograph: 7.2 m at the high edges, 5 m at the low,
canopy 3.4 m. `along` runs north, `out` east.
"""


def draw(h):
    lat, lon = h.pin
    s = h.site(0, lat - 17.45 / 111320, lon - 23.1 / 107330)
    part = h.part
    p = []
    for a0, a1 in ((-8.9, 0), (0, 8.9)):
        p.append([[s.box(a0, a1, -8.2, 8.2)], 0, 7.0, 2.2, 'skillion', 0, 0])
        p.append([[s.box(a0 - 0.3, a1, -8.5, 8.5)], 4.8, 7.25, 2.2, 'skillion', 0, 0])     # the roof's edge
    # The canopy over the entrance, the step under it, and the low planting wall along the southern bay.
    p.append(part(s.box(-2.5, 6.5, 8.2, 10.6), 3.0, 3.4))
    p.append(part(s.box(0.2, 0.5, 10.2, 10.5), 0, 3.0))
    p.append(part(s.box(6.0, 6.3, 10.2, 10.5), 0, 3.0))
    p.append(part(s.box(0, 6.5, 8.2, 10.6), 0, 0.25))
    p.append(part(s.box(-8.9, -2.6, 8.2, 9.2), 0, 0.6))
    mark = ['#.....#....',
            '###...###..',
            '#####.#####',
            '###########',
            '###########',
            '#.#.#######',
            '###########',
            '######...##',
            '######...##']
    return {'o': [s.box(-8.9, 8.9, -8.2, 8.2)], 'p': p, 'v': 285, 'g': mark}
