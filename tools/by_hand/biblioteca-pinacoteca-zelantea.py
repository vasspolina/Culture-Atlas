"""Biblioteca e Pinacoteca Zelantea, Via Marchese di Sangiuliano 17, Acireale: the academy's library and picture gallery, one high
storey with a long classical front, a parapet above the cornice and a pediment over the door. Architect: Mariano Panebianco (OpenStreetMap).

Measured: Sicily's open 1:2,000 map (outline; roof edge 10 to 10.5 m above the street), checked against OpenStreetMap and the 20 cm aerial of 2019,
which shows a flat dark roof. From four photographs of the street front (vdj.it, cataniablog.it, acirealehotel.it, wanderboat.ai; thumbnails):
the front is symmetrical, with the pediment about 8.6 m wide in its middle, cornice 8.7, parapet 10.1, top of the pediment 11.
Estimated: the split between cornice and parapet (read off photographs), the roof level behind the parapet.
Left out: the ornaments on the parapet, the steps' curve, the small tiled annex at the south-west corner.

Frame: h.site(1, 37.614013, 15.162942), the middle of the front: `along` runs north up the street, `out` east; the front faces `+out`.
"""


def draw(h):
    s = h.site(1, 37.614013, 15.162942)
    b = lambda a0, a1, o0, o1, *a: h.part(s.box(a0, a1, o0, o1), *a)
    body = [(21.6, -.9), (24.2, -21.7), (13.4, -21.8), (13.8, -29.7), (-10.6, -30.3), (-10.7, -24.9), (-21.6, -25.1), (-21.6, -.9)]
    door = b(-4.3, 4.3, -.9, .4, 0, 11, 2.3, 'gabled')
    door[5] = 1
    return {
        'o': [s.ring([(21.6, 0), (24.2, -21.7), (13.4, -21.8), (13.8, -29.7), (-10.6, -30.3), (-10.7, -24.9), (-21.6, -25.1), (-21.6, 0), (-4.3, 0), (-4.3, .4), (4.3, .4), (4.3, 0)])],
        'p': [
            h.part(s.ring(body), 0, 9.3),
            b(-21.6, 21.6, -.9, 0, 0, 8.7),                 # front up to the cornice
            b(-21.6, 21.6, -1.5, -.9, 9.3, 10.1),           # parapet
            door,                                           # middle bay with the pediment
            b(-2, 2, .4, 1.5, 0, .5),                       # steps
        ],
        'v': 300,
        'g': ['.....#.....',
              '....###....',
              '###########',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '#####.#####',
              '#####.#####'],
    }
