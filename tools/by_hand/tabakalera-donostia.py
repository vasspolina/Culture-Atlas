"""Tabakalera, the former state tobacco factory on the Andre Zigarrogileen plaza, San Sebastian (engineer Mauro Serret,
project 1888, opened 1913; works directed by Jose Tarancon, municipal architect Jose de Goicoa; turned into the
International Centre for Contemporary Culture by Jon and Naiara Montero, 2010 to 2015).

A long sandstone block of three storeys round four courtyards, with low metal roofs over each range, its front on the
paseo del Duque de Mandas to the east and its back to the railway out of the Estacion del Norte. In the middle of the
front stands the entrance body, a storey taller, with a clock aedicule over the cornice; behind it the Monteros set a
large glass box clad in expanded metal, the Prisma, across the middle range, with a public terrace on the roof of the
entrance body.

Published (the city's heritage plan, PEPPUC 2021, sheet B-4): the block 113 m by 76 m, ranges 12.5 m deep round four
courtyards of 20 by 25 or 30 m, the front composed of a middle body, wings and corner heads, open halls in the ground
floor under the courtyards. The plan is OpenStreetMap's (relation 3266749): its outer ring, here 114.5 by 76.6 m, and
its four courtyards give every range; the entrance body is the 24 m wide step of 3 m in the east side.
Estimated from photographs (Wikimedia Commons, "Tabakalera - Kultura Garaikidearen Nazioarteko Zentroa.jpg", the front
square on; "Tabakalera - International Centre for Contemporary Culture.jpg", from above the north-east corner;
"HORIZONTALAK IMG 9896.JPG", from Cristina Enea park; "Tabakalera view.jpg", 2007) and from two aerial views (Esri World
Imagery and the IGN's PNOA orthophoto, which lean opposite ways; the Prisma is placed midway): the cornice of the
ranges at 15 m and their roofs to 18.5 m; the entrance body 19.5 m, the clock to 24.5 m; the Prisma 32 by 62 m, from
the cornice to 30.5 m; the courtyard floors at 6 m; the two north courtyards roofed at the cornice (a faceted glass
roof in the north-west one), the two south ones open above their floors.

`along` runs north-north-east up the front (bearing 6.7); `out` runs east-south-east, out of the building towards the
paseo, so the back on the railway is at out = -40, the front at out = 36.6 and the entrance body's face at out = 39.8;
the south end is at along = -59 and the north end at along = 55.5. The pin stands on the building, in the middle range.
"""

CORNICE = 15.0      # the ranges' cornice
RIDGE = 18.5        # the ridges of their roofs
FLOOR = 6.0         # the courtyard floors, over the halls in the ground floor


def draw(h):
    s = h.site(6.7)
    part = h.part
    p = []
    # The four ranges round the edge, each under a low two-sided metal roof.
    for a0, a1, o0, o1 in ((42.2, 55.5, -40, 36.6),       # north
                           (-59, -45.5, -40, 36.6),       # south
                           (-45.5, 42.2, -40, -26.2),     # west, on the railway
                           (-45.5, 42.2, 24.0, 36.6)):    # east, the front
        p.append(part(s.box(a0, a1, o0, o1), 0, RIDGE, RIDGE - CORNICE, 'gabled'))
    # The ranges between the courtyards: a spine north and south of the middle, and the middle range itself.
    p.append(part(s.box(10.7, 42.2, -6.6, 4.5), 0, RIDGE, RIDGE - CORNICE, 'gabled'))
    p.append(part(s.box(-45.5, -14.5, -7.0, 3.9), 0, RIDGE, RIDGE - CORNICE, 'gabled'))
    p.append(part(s.box(-19.5, 16.6, -26.2, -6.6), 0, CORNICE))
    p.append(part(s.box(-14.5, 10.7, -6.6, 24.0), 0, CORNICE))
    # The courtyards: halls in the ground floor under each; the north two roofed over at the cornice.
    p.append(part(s.box(16.6, 42.2, -26.2, -6.6), 0, FLOOR))        # north-west
    p.append(part(s.box(10.7, 42.2, 4.5, 24.0), 0, FLOOR))          # north-east
    p.append(part(s.box(-45.5, -19.5, -26.2, -7.0), 0, FLOOR))      # south-west
    p.append(part(s.box(-45.3, -14.5, 3.9, 23.4), 0, FLOOR))        # south-east
    p.append(part(s.box(16.6, 42.2, -26.2, -6.6), CORNICE - 1.0, CORNICE + 2.0, 2.5, 'pyramidal'))
    p.append(part(s.box(10.7, 42.2, 4.5, 24.0), CORNICE - 1.0, CORNICE + 0.5))
    # The entrance body in the middle of the front, a storey taller, its roof the terrace; the clock aedicule on its face.
    p.append(part(s.box(-13.8, 10.4, 24.0, 39.8), 0, 19.5))
    p.append(part(s.box(-2.3, 2.3, 36.0, 39.8), 19.5, 24.5, 1.5, 'pyramidal'))
    # The Prisma across the middle range, from the back range to just behind the entrance body.
    p.append(part(s.box(-19.0, 13.0, -33.0, 29.0), CORNICE, 30.5))
    # The ground the building covers: OpenStreetMap's outer ring, with the step of the entrance body.
    o = s.ring([(55.5, 36.6), (10.4, 36.6), (10.4, 39.8), (-13.8, 39.8), (-13.8, 36.6), (-59.0, 36.6),
                (-59.0, -40.0), (52.7, -40.2), (55.9, -40.2)])
    # Its mark on the map: the front, the entrance body and its clock before the Prisma, the wings either side.
    mark = ['..#######..',
            '..#..#..#..',
            '..#.###.#..',
            '...#####...',
            '...#.#.#...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.###.#.#',
            '#####.#####']
    # Seen from the paseo del Duque de Mandas: the camera looks west at the front.
    return {'o': [o], 'p': p, 'v': 277, 'g': mark}
