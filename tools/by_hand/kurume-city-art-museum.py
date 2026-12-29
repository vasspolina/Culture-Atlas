"""Kurume City Art Museum, Kurume: the brick block between the fountain and the pond of the Ishibashi Cultural Center.

Until 2016 the Ishibashi Museum of Art, given to the city by Shojiro Ishibashi in 1956 and enlarged in 1977
(publications of the centre and of the Ishibashi Foundation). A flat-roofed block of two storeys in red brick under a dark band, with a dark glazed entrance set
into the middle of the front on the fountain. The outline is OpenStreetMap's and agrees with two aerial pictures; the
height, 9.2 m, is the measured one in the city's 3D model (Project PLATEAU, 2020). Photographs of the fountain front and
the pond side: Fukuoka's tourist board (crossroadfukuoka.jp) and museum.or.jp. Estimated from them: the dark band (its top
1.2 m), the width and depth of the entrance, and the height of the low room on the east side (6.3 m). The Shojiro Ishibashi
Memorial Museum and the other halls of the centre are separate buildings and are left out.
`along` runs north-north-east (26.7 degrees) towards the fountain, `out` runs east-south-east.
"""


def draw(h):
    s = h.site(26.7, 33.312033, 130.530366)
    a0, a1, o0, o1 = -17.7, 22.3, -16.7, 20
    p = [
        # The brick walls, open in the middle of the front.
        h.part(s.ring([(a0, o0), (a1, o0), (a1, -1), (a1 - 3, -1), (a1 - 3, 5.8), (a1, 5.8), (a1, o1), (4.4, o1), (a0, 21)]), 0, 8),
        # The dark band under the roof.
        h.part(s.ring([(a0 + .4, o0 + .4), (a1 - .4, o0 + .4), (a1 - .4, o1 - .4), (4.4, o1 - .4), (a0 + .4, 20.6)]), 8, 9.2),
        h.part(s.ring([(-10.3, 20.7), (4.4, 20), (4.3, 25.7), (-10.6, 25.6)]), 0, 6.3),
    ]
    o = s.ring([(a0, o0), (a1, o0), (a1, o1), (4.4, o1), (4.3, 25.7), (-10.6, 25.6), (-10.3, 21), (a0, 21)])
    mark = ['###########',
            '...........',
            '####...####',
            '#.#.....#.#',
            '#.#.....#.#',
            '####...####',
            '####...####']
    return {'o': [o], 'p': p, 'v': 220, 'g': mark}
