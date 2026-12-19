"""Panorama 1453 History Museum, Topkapı Kültür Parkı, Istanbul (designed from 2003, built 2005 to 2008, opened
31 January 2009; Turkey's first panorama museum, coordinated by the painter Haşim Vatandaş; run by Kültür AŞ).

A round drum in the park inside the land walls near the Topkapı gate, its stone wall set with a ring of pointed-arch
relief panels, a flaring bracketed cornice, a low faceted metal roof and a lantern with round-arched windows in the
middle. On its north-east side stands the stone-clad entrance block of 2009 with its brown canopy; on its
south-west side a large glass entrance pavilion with a dark sloping roof was added in the 2020s.
Sources: OpenStreetMap ways 1153649967 (the drum, a circle of radius about 23 m) and 1153649968 (the building, named
Panorama 1453 Tarih Müzesi, with two parts tagged as roofs where the two blocks join the drum); Esri World Imagery
(z19) for the glass pavilion's footprint, the entrance block and the sixteen facets of the roof; photographs on Wikimedia
Commons ("Panorama 1453 - panoramio.jpg", the drum's relief side with people for scale; "Panorama 1453 History Museum.JPG"
and "1453 Panorama müzesi.JPG", the 2009 entrance block in front of the drum; "Panorama 1453 History Museum (2024).jpg"
and "Panorama1453TarihMüzesi2024.jpg", the glass pavilion; "Topkapı parkı1.jpg", the roof and lantern in silhouette).
Published: the painting's 38 m diameter (its "hemisphere" is the painted canvas, not the building's shape). Estimated:
the drum's outer radius, 22.8 m (between OSM's 23.1 and the imagery's 22.4); every height, from the panoramio photograph
by the horizon and the people beside the wall: the wall to about 8 m, the eave about 8.9 m, the roof rising to about
13.9 m at the lantern, the lantern to about 16.7 m and its cap to about 17.7 m; the entrance block about 9 m; the glass
pavilion about 6.5 m (its roof slopes; drawn flat). The imagery lies about 4 m north-east of OSM's drum; every
position read off it is shifted onto OSM's drum so the parts sit on the map's building. The roof well with plant in
the glass pavilion and a low annex in the drum's shadow to the east-south-east are left out.
The frame is the drum's centre with along = north and out = east (bearing 0); points are written (east, north).
"""
import math


def draw(h):
    s = h.site(0, 41.0181446, 28.9203848)
    part = h.part

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    def circ(r, n=36, phase=0.0):
        return ring([(r * math.cos(phase + 2 * math.pi * i / n), r * math.sin(phase + 2 * math.pi * i / n)) for i in range(n)])

    def arc_pts(r, d0, d1, step=10):
        k = max(1, int(abs(d1 - d0) / step))
        return [(r * math.cos(math.radians(d0 + (d1 - d0) * i / k)), r * math.sin(math.radians(d0 + (d1 - d0) * i / k)))
                for i in range(k + 1)]

    R = 22.8
    p = []
    # The drum: the stone wall with its relief panels, the flaring bracketed cornice, the eave.
    p.append(part(circ(R), 0, 8.0))
    p.append(part(circ(R + 0.6), 8.0, 8.5))
    p.append(part(circ(R + 1.2), 8.5, 8.9))
    # The low metal roof in sixteen facets, rising to the lantern.
    p.append(part(circ(R + 1.2, 16, math.pi / 16), 8.9, 13.9, 5.0, 'pyramidal'))
    # The lantern with its round-arched windows, its cornice and a low cap.
    p.append(part(circ(2.9, 8, math.pi / 8), 13.4, 16.3))
    p.append(part(circ(3.3, 8, math.pi / 8), 16.3, 16.7))
    p.append(part(circ(3.0, 8, math.pi / 8), 16.7, 17.7, 1.0, 'pyramidal'))

    # The 2009 entrance block to the north-east: stone-clad, flat-roofed, its front facing north-east, its back
    # running into the drum; the brown canopy over the doors.
    f1, f2 = (22.9, 28.9), (34.1, 10.9)             # the front, from the imagery
    nx, ny = 0.85, 0.53                              # outward, to the north-east
    back = 16.5
    p.append(part(ring([f1, f2, (f2[0] - back * nx, f2[1] - back * ny), (f1[0] - back * nx, f1[1] - back * ny)]), 0, 9.0))
    mx, my = (f1[0] + f2[0]) / 2, (f1[1] + f2[1]) / 2
    ux, uy = (f2[0] - f1[0]) / 21.2, (f2[1] - f1[1]) / 21.2
    c = [(mx + a * ux + b * nx, my + a * uy + b * ny) for a, b in ((-6.5, 0), (6.5, 0), (6.5, 3.2), (-6.5, 3.2))]
    p.append(part(ring(c), 3.1, 3.7))

    # The glass entrance pavilion to the south-west, a four-sided fan from the drum with its long glass front facing
    # west-south-west.
    A, B, C, D = (-49.3, -6.2), (-21.9, 6.3), (-3.4, -22.5), (-27.3, -41.8)
    pav = [A, B] + arc_pts(R, 163.9, 261.4)[1:-1] + [C, D]
    p.append(part(ring(pav), 0, 6.5))

    # The ground it covers: drum, pavilion and entrance block.
    o = arc_pts(R, 65.3, 163.9) + [A, D] + arc_pts(R, 261.4, 365.1) + [f2, f1, (14.2, 23.5)]
    # Its mark: the lantern, the low faceted roof, the cornice and the drum's arcade of panels.
    mark = ['.....#.....',
            '....###....',
            '....#.#....',
            '...#####...',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.']
    # The camera looks north-east, at the glass pavilion's front with the drum and lantern rising behind it.
    return {'o': [ring(o)], 'p': p, 'v': 55, 'g': mark}
