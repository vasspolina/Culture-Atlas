"""Galeri Nasional Indonesia, Gedung A, Jalan Medan Merdeka Timur 14, Jakarta (built 1817 by G.C. van Rijk as an
Indies residence, an Indische woonhuis, on Koningsplein Oost; later the girls' dormitory of the Carpentier Alting
Stichting school; an exhibition building since 1982 and the core of the National Gallery since 1999).

The record stands for the main building, Gedung A: OpenStreetMap way 492937017, tagged with the gallery's Wikidata
item (Q6972830), behind the forecourt on Medan Merdeka Timur. The later school buildings of the complex (Gedung B to D,
around the forecourt) are not drawn. The building is one tall storey of white walls under a big red-tiled hipped roof
whose top is cut flat over the middle, with a small pedimented portico of four columns in the middle of the west front,
on the street. Sources: the Wikipedia article (date, builder, use); Wikimedia Commons, "Galeri Nasional Indonesia
2019-11-28 3715.jpg" (the west front square on, across the forecourt), "National Gallery of Indonesia.JPG" (the axis
from the street) and "Galeri Nasional Indonesia - panoramio.jpg" (the portico from the north-west); Esri World Imagery
from above, which shows the hipped roof ring around a flat middle, the portico on the west side and a slightly lower
east end that steps out to the north.

Plan positions are the mapped outline, which matches the aerial view (22 m front, 40.6 m deep, the portico 5.4 m wide
on the west side, the east end widening to 26.3 m). No heights are published; estimated from the photographs: walls to
the eaves 7 m, the roof 4.5 m to a flat top at 11.5 m, the east end 6.5 m with a 4 m hipped roof, the portico's
columns 6.4 m, the beam over them to 7.2 m and the pediment to 9.6 m;
the porch platform 0.6 m in two steps.

`along` runs north-north-west (bearing 354), with the west front on Medan Merdeka Timur; `out` runs east-north-east,
from the front (out = 0) to the back (out = 40.6). The origin is the south-west corner. The pin stands just outside
the north-west corner of the front, about 5 m off the building.
"""

EAVE = 7.0        # the main block's walls
TOP = 11.5        # the flat top of its roof
EAST_EAVE = 6.5   # the east end


def draw(h):
    s = h.site(354.1, -6.1785218, 106.8327491)
    part = h.part
    outline = s.ring([(0.0, 0.0), (8.2, 0.0), (8.2, -2.4), (13.6, -2.4), (13.6, 0.0), (22.0, 0.0), (22.0, 33.6),
                      (26.3, 33.6), (26.3, 40.6), (0.0, 40.6)])
    p = []
    # The main block: one tall storey under a hipped roof cut flat over the middle.
    p.append(part(s.box(0.0, 22.0, 0.0, 33.6), 0, TOP, TOP - EAVE, 'mansard'))
    # The east end, a little lower, stepping out to the north.
    p.append(part(s.box(0.0, 26.3, 33.6, 40.6), 0, EAST_EAVE + 4.0, 4.0, 'hipped'))
    # The portico on the west front: platform and steps, four columns, the pediment roof.
    p.append(part(s.box(7.0, 14.8, -5.2, 0.0), 0, 0.3))
    p.append(part(s.box(7.6, 14.2, -4.4, 0.0), 0.3, 0.6))
    for a in (8.6, 10.2, 11.6, 13.2):
        p.append(part(s.box(a - 0.35, a + 0.35, -3.3, -2.6), 0.6, 6.4))
    p.append(part(s.box(8.0, 13.8, -3.5, 0.0), 6.4, 7.2))
    p.append(part(s.box(8.0, 13.8, -3.5, 3.0), 7.2, 9.6, 2.4, 'gabled'))
    g = ['.....#.....',
         '...#####...',
         '.#########.',
         '###########',
         '#...#.#...#',
         '#.#.###.#.#',
         '#.#.#.#.#.#',
         '#...#.#...#',
         '###########']
    return {'o': [outline], 'p': p, 'v': 84, 'g': g}
