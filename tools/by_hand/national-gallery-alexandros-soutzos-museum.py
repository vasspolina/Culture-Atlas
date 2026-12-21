"""National Gallery - Alexandros Soutzos Museum, Vasileos Konstantinou 50, Athens (Pavlos Mylonas, Dimitris Fatouros and
Nikos Moutsopoulos, built 1964 to 1976; enlarged and refaced by g-p architects, DV Architects and Parmenidis-Longuepee-
Mari, reopened 2021).

The gallery is two old wings on the triangle between Vasileos Konstantinou, Michalakopoulou and Vasileos Alexandrou:
Building A, a square low wing whose white-framed glass front faces the plaza at the Vasilissis Sofias junction, and
Building B, a long slab on Michalakopoulou that the extension raised by a floor (glazed upper storeys). Between them,
the old gap was filled with a link under a long glazed roof, and a glass box stands at the east end next to Vasileos
Alexandrou. In the garden west of Building A stands a glass truncated cone over the underground galleries (Building C,
not drawn: it is below ground).

Sources: Wikimedia Commons, "National Art Gallery building in Athens.jpg" (Building A's front, the glazed link roof and
B's glass top behind, the east glass box) and the series "20211105 athenes041" to "athenes156" (the corner on
Michalakopoulou, the glass cone in the garden, the sunken garden on Vasileos Konstantinou); Esri World Imagery of the
site, which shows the finished roofs and the cone; ek magazine 257 (May 2021) for the wings and what the extension
added. OpenStreetMap outlines both wings well (A as ways 60438321, height 15; B as 65010940, height 27) but not the
link, the east glass box or the cone.

Published: the extra floor on Michalakopoulou; the floor areas (9,720 m2 old, 11,040 m2 new). Plan positions of A and
B come from OpenStreetMap, checked on the imagery; the link, the glass box and the cone were placed from the imagery.
Estimated: A at 14 m (OSM gives 15; the front photograph with people on the steps gives about 14), B at 27 m (OSM),
the link at 14 m under a glass roof to 17 m, the east glass box at 20 m, the cone 12 m across at the foot and 8 m high.

`along` runs east (bearing 82), with Building A's front and with Michalakopoulou; `out` runs south, from A's front
(out = -14) to B's face on Michalakopoulou (out = 44). The origin is the pin, which stands on Building A.
"""


def draw(h):
    s = h.site(82)
    part = h.part
    a_ring = s.ring([(-18.2, -14.2), (18.6, -13.8), (18.3, 14.3), (-18.6, 13.9)])
    b_ring = s.ring([(-75.6, 28.7), (33.0, 26.7), (33.3, 42.8), (-75.3, 44.9)])
    p = []
    # Building A: the low wing with the white frame round its glass front.
    p.append(part(a_ring, 0, 14.0))
    # Building B on Michalakopoulou, raised by the extension; its glazed top storeys.
    p.append(part(b_ring, 0, 27.0))
    # The link between the wings, under a long glazed ridge roof.
    p.append(part(s.box(-62, 19, 13.9, 27.8), 0, 14.0))
    p.append(part(s.box(-60, 17, 15.5, 26.5), 14.0, 17.0, 3.0, 'gabled'))
    # The glass box at the east end, beside Vasileos Alexandrou.
    p.append(part(s.box(18.5, 33.2, 11.0, 27.5), 0, 20.0))
    # The glass cone in the garden west of A, stepped from 6 m to 3.6 m radius.
    for i in range(4):
        p.append(part(s.circle(-33, 2, 6.0 - 0.8 * i, 24), 2.0 * i, 2.0 * (i + 1)))
    o = [s.ring([(-75.6, 28.7), (-62, 28.2), (-62, 13.9), (-18.6, 13.9), (-18.2, -14.2), (18.6, -13.8), (18.5, 11.0),
                 (33.2, 11.0), (33.0, 26.7), (33.3, 42.8), (-75.3, 44.9)]),
         s.circle(-33, 2, 6.0, 24)]
    # Its mark: A's front, three glass bays in a white frame, with B's glazed slab rising behind.
    mark = ['...........',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#..#...#..#',
            '#..#...#..#',
            '#..#...#..#',
            '###########']
    # The front of A faces north-north-west onto the plaza; the camera looks south-south-east at it.
    return {'o': o, 'p': p, 'v': 172, 'g': mark}
