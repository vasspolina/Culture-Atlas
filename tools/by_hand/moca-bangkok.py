"""MOCA, Museum of Contemporary Art, 499 Kamphaeng Phet 6 Road, Chatuchak, Bangkok (Office of Bangkok Architects, opened 2012).

From photographs on Wikimedia Commons (category "Museum of Contemporary Art (Bangkok)": "Museum of Contemporary Art
(MOCA), Bangkok, Thailand - 20161201-04.jpg", "-05" and "-06"), Esri World Imagery seen from above, and OpenStreetMap
(way 248978431, tagged MOCA). The museum is one tall, almost windowless box clad in grey granite, with jasmine-pattern
screens cut into it. A low stone porte-cochere, a thick slab on stone walls, stands on its south side by the entrance.
Published: five floors, about 20,000 m2. Estimated: the box about 30 m high (five gallery floors with tall ceilings,
compared with the canopy in the photographs), the canopy slab from 6 to 8.6 m, and a low plant room on the roof
around the lightwell. The footprint is OpenStreetMap's, which matches the roof in the aerial view: a straight west
side, a long north side and a slanting southeast side along Kamphaeng Phet 6 Road and the railway. The low building
to the west (way 248978432) and the Benchachinda towers to the south are not drawn. The frame is set at the pin with
`along` running north and `out` running east, in metres.
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):            # (east, north) pairs
        return s.ring([(n, e) for e, n in pts])

    def box(e0, e1, n0, n1):
        return ring([(e0, n0), (e1, n0), (e1, n1), (e0, n1)])

    foot = [(38.1, -37.8), (37.3, 16.6), (103.0, 17.8), (75.5, -35.5)]
    p = []
    # The granite box: five gallery floors, its walls nearly blind.
    p.append(part(ring(foot), 0, 30.0))
    # On the roof: the plant room and the raised lightwell in its middle.
    p.append(part(box(46, 66, -22, 8), 30.0, 33.0))
    p.append(part(box(66, 76, -14, 0), 30.0, 32.0))
    # The porte-cochere on the south side: stone walls under a thick cantilevered slab.
    p.append(part(box(33, 76, -48, -36.5), 6.0, 8.6))
    p.append(part(box(33, 40, -46, -37), 0, 6.0))
    p.append(part(box(52, 70, -43, -36.5), 0, 6.0))
    o = [s.ring([(n, e) for e, n in foot])]
    mark = ['....#######',
            '....#.....#',
            '....#.....#',
            '....#.....#',
            '....#.....#',
            '....#.....#',
            '#########.#',
            '#########.#',
            '.#...#..#.#',
            '.#...#..#.#',
            '###########']
    # Seen from the forecourt, as in the photographs: the camera looks north-northwest at the canopy and the slanting front.
    return {'o': o, 'p': p, 'v': 330, 'g': mark}
