"""Galleria dell'Accademia, Via Ricasoli 58/60, Florence (in the former Ospedale di San Matteo and convent of San
Niccolo di Cafaggio; the Tribuna del David by Emilio De Fabris, 1873 to 1882, its two side arms added from 1875).

OpenStreetMap maps no building for the gallery, only one multipolygon for the whole block between Via Ricasoli, Piazza
San Marco, Via Cesare Battisti and Via degli Alfani, tagged as the Accademia di Belle Arti (relation 1583912), with the
museum as a point at the entrance. So the gallery's own rooms are drawn here from the aerial view (Esri World Imagery,
zoom 19), two photographs of the Via Ricasoli front and two of the Tribuna inside (Wikimedia Commons,
"Galleria dell'accademia, firenze.JPG", "Florence 13 09 07 817000.jpeg", "Firenze, galleria dell'accademia, tribuna
del david 01.jpg" and "03.jpg"). The visitors' route runs straight in from the door: the Sala del Colosso, the
Galleria dei Prigioni, then the Tribuna, a square crossing under a glazed dome with a half-domed apse beyond and an
arm to each side; the Gipsoteca Bartolini lies off the left arm (facing David), the Florentine rooms off the right.
The aerial view shows the glazed dome (about 10 m across) on exactly that axis, 49 m in from the street, with the
apse's radial roof behind it and a skylit hall running north from it.

Published: David's height, 5.17 m, which gives the scale for the Tribuna inside (cornice about 8 m, the dome's ring
about 14 m). Estimated: every height (the street range 14 m to the eaves, three rows of windows; the Tribuna's walls
15.5 m and its glass dome to 20 m, from the interior photographs and the dome's shadow) and every plan dimension,
taken from the aerial view. Which halls of the block belong to the gallery beyond the route above is not known from
the sources, so the rest of the block (the academy, the courts to the north and south) is left out.

`along` runs up Via Ricasoli to the north-north-east, towards Piazza San Marco; `out` runs into the block, east-south-
east, along the axis from the door to David. The street front is at out = -5; the pin is the door.
"""
import math


def draw(h):
    s = h.site(29.0)
    part = h.part
    p = []
    # The street range on Via Ricasoli: three rows of windows under a low hipped tile roof.
    p.append(part(s.box(-20, 36, -5, 8), 0, 16.5, 2.5, 'hipped'))
    # The Sala del Colosso behind the door, under one broad hipped roof.
    p.append(part(s.box(-14, 8, 8, 28), 0, 14.0, 3.0, 'hipped'))
    # The Galleria dei Prigioni, straight on to the Tribuna.
    p.append(part(s.box(-4, 8, 28, 44), 0, 13.0, 2.5, 'gabled'))
    # The Tribuna: the square crossing, a low drum and the glazed dome over it.
    ta, to = 1.0, 49.0
    p.append(part(s.box(ta - 5.5, ta + 5.5, to - 5.5, to + 5.5), 0, 15.5))
    p.append(part(s.circle(ta, to, 5.1), 15.5, 16.5))
    p.append(part(s.circle(ta, to, 5.0), 16.5, 20.0, 3.5, 'dome'))
    # The apse behind David: a half-round under a half dome.
    apse = [(ta + 5.5 * math.sin(math.radians(d)), to + 5.5 + 5.5 * math.cos(math.radians(d))) for d in range(-90, 91, 10)]
    p.append(part(s.ring(apse), 0, 11.0))
    p.append(part(s.ring(apse), 11.0, 13.5, 2.5, 'dome'))
    # The left arm and the Gipsoteca Bartolini running north from it, with its skylit side.
    p.append(part(s.box(ta + 5.5, 36, 44, 56), 0, 12.5, 2.5, 'gabled'))
    p.append(part(s.box(ta + 5.5, 36, 56, 62), 0, 10.0))
    p.append(part(s.box(ta + 7, 35, 57, 61), 10.0, 11.5))
    # The right arm, to the Florentine rooms: flat, top-lit.
    p.append(part(s.box(-20, ta - 5.5, 44, 57), 0, 11.0))
    # The ranges round the court between the street range and the Gipsoteca.
    p.append(part(s.box(30, 36, 8, 44), 0, 12.0, 2.0, 'gabled'))
    p.append(part(s.box(8, 30, 36, 44), 0, 11.5, 2.0, 'gabled'))
    # The ground it covers, with the court left open.
    outer = s.ring([(-20, -5), (36, -5), (36, 62), (ta + 5.5, 62), (ta + 5.5, 60.5), (ta - 5.5, 60.5), (ta - 5.5, 57),
                    (-20, 57), (-20, 44), (-4, 44), (-4, 28), (-14, 28), (-14, 8), (-20, 8)])
    court = s.box(8, 30, 8, 36)
    # Its mark: David in the Tribuna, under the glazed dome.
    mark = ['....###....',
            '..#.#.#.#..',
            '.#########.',
            '.#...#...#.',
            '.#..###..#.',
            '.#...#...#.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '.#.#####.#.',
            '###########']
    # Seen from Via Ricasoli, looking in along the axis from the door to David.
    return {'o': [outer, court], 'p': p, 'v': 119, 'g': mark}
