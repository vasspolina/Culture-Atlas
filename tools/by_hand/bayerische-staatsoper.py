"""Bayerische Staatsoper: the Nationaltheater, Max-Joseph-Platz 2, Munich (Karl von Fischer, 1811 to 1818; rebuilt by
Leo von Klenze after the fire of 1823, opened 1825; extended east when Maximilianstrasse was laid out in the 1850s;
rebuilt 1958 to 1963 after its destruction in 1943).

The record is the opera company; its house is the Nationaltheater, which OpenStreetMap outlines (way 23458583, named
Bayerisches Nationaltheater, alt_name Bayerische Staatsoper, Wikidata Q707679) as a clean rectangle 111 m by 56.8 m
with the portico standing 6.9 m out of the west front onto Max-Joseph-Platz. That outline is kept. The heights come from
two photographs on Wikimedia Commons: the west front ("Facade of the Nationaltheater in Munich.jpg") and an aerial view
from the east-south-east ("Muenchen - Nationaltheater (Luftbild).jpg"). Published: the eight Corinthian columns, the
double gable of the front, the stage of 2,400 m2 and the 36 m width of the portico (from the outline). Estimated, scaled
by the portico's width: the steps to 2.6 m, the columns to 16.4 m, the main cornice at 18 m, the portico pediment to
24.3 m; a long raised block, about 26 m wide, over the auditorium and stage, whose west gable is the upper pediment of
the front (walls to 26 m, a low roof to 31 m), ending about 19 m short of the east front; the rest under low hipped
roofs to about 23 m. `along` runs east-south-east from the front on Max-Joseph-Platz to the back on Marstallplatz;
`out` runs south-south-west, so the building lies at negative `out`, its south side (along Maximilianstrasse) at 0.
"""


def draw(h):
    s = h.site(105.7, 48.1394521, 11.5787153)     # the south-west corner of the main block
    part = h.part
    p = []
    n0, n1 = -56.8, 0.0                             # north and south faces
    mid = (n0 + n1) / 2
    # The main block: walls to the cornice of 18 m, then low hipped roofs over the wings and the back.
    p.append(part(s.box(0, 111, n0, n1), 0, 18.0))
    p.append(part(s.box(0, 111, n0, n1), 18.0, 23.0, 5.0, 'hipped'))
    # The raised block over auditorium and stage: its west end is the upper pediment of the front.
    p.append(part(s.box(1.0, 92.0, mid - 13, mid + 13), 0, 31.0, 5.0, 'gabled'))
    # The portico on Max-Joseph-Platz: the steps, eight columns, the entablature and the lower pediment.
    pa0, pa1, po0, po1 = -6.9, 0.0, -46.8, -10.5
    p.append(part(s.box(pa0, pa1, po0, po1), 0, 1.3))
    p.append(part(s.box(pa0 + 1.6, pa1, po0, po1), 1.3, 2.6))
    for i in range(8):
        o = po0 + 3.0 + i * (po1 - po0 - 6.0) / 7
        p.append(part(s.circle(-3.6, o, 0.9, 12), 2.6, 16.4))
    p.append(part(s.box(-4.8, 1.0, po0, po1), 16.4, 19.8))
    ped = part(s.box(-4.8, 1.0, po0, po1), 19.8, 24.3, 4.5, 'gabled')
    ped[6] = 1                                      # the ridge runs back from the front, across the long side
    p.append(ped)
    # The ground it covers, as OpenStreetMap outlines it (with the small notch at the north-west corner).
    o = s.ring([(0, 0), (111.0, 0.1), (111.0, -56.7), (105.9, -56.7), (31.8, -56.9), (4.8, -56.8), (0.1, -56.9),
                (0.1, -46.8), (-6.9, -46.8), (-6.9, -10.5), (0, -10.5)])
    # Its mark: the double pediment over eight columns on their steps.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########']
    # The front faces west-north-west onto Max-Joseph-Platz: the camera looks east-south-east at it.
    return {'o': [o], 'p': p, 'v': 106, 'g': mark}
