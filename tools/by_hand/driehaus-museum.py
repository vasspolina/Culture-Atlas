"""Driehaus Museum, 50 East Erie Street, Chicago: the Nickerson mansion and the Murphy Memorial Auditorium.

The museum opened in 2008 in the sandstone mansion built for Samuel Nickerson on the corner of Wabash Avenue (Burling and
Whitehouse, 1883): three tall storeys over a raised basement under a flat roof, with a three-sided bay at the west end of
the Erie Street front and a square pavilion at the east end. In 2021 it bought the Murphy Memorial Auditorium next door
(Marshall and Fox, 1926), reopened as part of the museum in 2024: a temple front with two pairs of giant columns on a high
base under a pediment, and the flat-roofed hall behind.

Sources: OpenStreetMap ways 210679943 (Nickerson House) and 210680034 (Murphy Memorial Auditorium) for the wall lines;
Esri aerial; the museum's own photograph of both fronts square on (driehausmuseum.org), and photographs by the restoring
architects (antunovich.com) and the Chicago Tribune.
Heights are read from the square-on photograph by the mansion's storeys (about 4.8 m each), none is published: mansion
18.5, its east pavilion 19, auditorium cornice 16.5, pediment 21.5, hall behind 20.5, lift tower 22.5, column base 5.6.
Estimated: the depth of the pediment roof and where the hall's roof steps behind it (from the aerial).
Left out: the front steps and area walls, urns, roof machinery.

`along` runs east along Erie Street, `out` runs south, towards the street.
"""


def draw(h):
    s = h.site(90, 41.894285, -87.626503)
    p = []

    def box(a0, a1, o0, o1, top, roof=0, shape='', base=0):
        q = h.part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        p.append(q)
        return q

    # Nickerson mansion: body, west wing on Wabash, bay and pavilion on Erie
    box(-11.7, 8.3, -23.6, 5.5, 18.5)
    box(-14.6, -11.7, -23.4, -15.5, 18.5)
    p.append(h.part(s.ring([(-10.7, 5.5), (-4.0, 5.5), (-5.9, 7.4), (-8.6, 7.6)]), 0, 18.5))
    box(0.5, 8.3, 5.5, 7.8, 19)
    # link between the two
    box(8.3, 10.6, -3, 1.3, 11.5)
    box(8.3, 12, -10, -3, 22.5)
    # Murphy auditorium: hall, and the temple front under its pediment
    box(10.6, 31.4, -25.3, -6, 20.5)
    box(8.3, 10.6, -25.1, -10, 16.5)
    box(10.6, 13, -6, 2.1, 16.5)
    box(29.3, 31.4, -6, 2.1, 16.5)
    q = box(13, 29.3, -6, 2.1, 21.5, 5, 'gabled')
    q[6] = 1
    q = box(13, 29.3, 2.1, 4.7, 21.5, 5, 'gabled', base=14.3)
    q[6] = 1
    box(13, 29.3, 2.1, 5.9, 5.6)
    box(13, 15.2, 2.1, 4.7, 14.3)
    box(27.1, 29.3, 2.1, 4.7, 14.3)
    for a in (17.2, 19.4, 22.9, 25.1):
        p.append(h.part(s.circle(a, 3.8, 0.6, 12), 5.6, 14.3))
    o = [(-14.6, -23.4), (-11.7, -23.6), (8.3, -25.1), (31.4, -25.3), (31.4, 2.1), (29.3, 2.1), (29.3, 5.9), (13, 5.9), (13, 2.1), (10.6, 2.1),
         (10.6, 1.3), (8.3, 1.3), (8.3, 7.8), (0.5, 7.8), (0.5, 5.5), (-4.0, 5.5), (-5.9, 7.4), (-8.6, 7.6), (-10.7, 5.5), (-11.7, 5.5),
         (-11.7, -15.5), (-14.6, -15.5)]
    return {'o': [s.ring(o)], 'p': p, 'v': 0, 'g': [
        '.......#...',
        '......###..',
        '#####.####.',
        '#.#.#.#..#.',
        '#####.#..#.',
        '#.#.#.#..#.',
        '#####.####.',
        '#.#.#.####.']}
