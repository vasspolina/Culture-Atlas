"""Pinakothek der Moderne, Barer Strasse 40, Munich (Stephan Braunfels, 1995 to 2002).

The building is a white block of exposed concrete, 144 m by 67 m, partly sunk so that it stays below Klenze's Alte
Pinakothek across Barer Strasse. A glazed rotunda (published diameter over 30 m) stands at its middle and rises above
the roof. The north entrance is a tall pillared hall: the roof slab runs on over an open strip 10 m deep along the
north-east side, carried on thin full-height columns, with a lower slab over the doors. A second canopy shelters the
winter garden's glazed loggia at the south corner, on Gabelsbergerstrasse.

Sources: the outline, the 18 m roof, the two canopy strips and the rotunda's 25 m top are OpenStreetMap's (ways
10053440 and 1392117061 to 1392117064); the 18 m glass front of the winter garden is given by the city's tourism
site; the rotunda's diameter by the museum and German Wikipedia. Esri World Imagery (an aerial view) shows the canopy
strip, the concrete ring of the rotunda with its glass dome, and two triangular glazed light wells on the diagonal
axis. In that view the rotunda stands about 5 m south-east of OpenStreetMap's circle, so it is placed from the aerial.
Photographs on Wikimedia Commons ("Pinakothek der Moderne.jpg", a view along the pillared hall, and
"GER Muenchen, Pinakothek der Moderne 0002.jpg", the lawn on Theresienstrasse) show the columns and the slabs.
Estimated: the ring's height (21.5 m), the glass dome's radius, the light wells' glass roofs (to 20 m), the lower
slab (8.5 to 9.3 m), the column spacing (about 7 m) and size (0.8 m), and the two columns under the south canopy.

`along` runs east-south-east down the long side, from Barer Strasse towards Tuerkenstrasse; `out` runs square to it,
south-south-west, from Theresienstrasse (out = -33.5) to Gabelsbergerstrasse (out = 33.6). The pin is the origin.
"""


def draw(h):
    s = h.site(112.8)
    part = h.part
    p = []
    # The block, to the roof at 18 m, cut back at the two canopies (OpenStreetMap's main part).
    p.append(part(s.ring([(-72.1, -23.6), (0.6, -23.4), (0.6, -33.4), (71.9, -33.2), (71.7, 23.4), (48.0, 23.4),
                          (48.0, 33.7), (-72.3, 33.3)]), 0, 18.0))
    # The pillared hall on the north-east side: the roof slab runs on over the open strip, on one row of tall columns
    # along the edge and one at the end towards Barer Strasse; a lower slab over the entrance doors.
    p.append(part(s.box(-72.1, 0.6, -33.5, -23.4), 17.0, 18.0))
    for i in range(11):
        a = -71.3 + i * 7.1
        p.append(part(s.circle(a, -32.8, 0.4, 8), 0, 17.0))
    p.append(part(s.circle(-71.3, -28.3, 0.4, 8), 0, 17.0))
    p.append(part(s.box(-25.0, 0.6, -30.0, -23.4), 8.5, 9.3))
    # The canopy over the winter garden's loggia at the south corner.
    p.append(part(s.box(48.0, 71.7, 23.4, 33.7), 17.0, 18.0))
    for a in (48.6, 60.0):
        p.append(part(s.circle(a, 33.0, 0.4, 8), 0, 17.0))
    # The rotunda: a concrete ring standing above the roof, and in it the glass drum and its shallow dome, to 25 m.
    ra, ro = 5.5, -2.5
    p.append(part(s.circle(ra, ro, 17.0), 18.0, 21.5))
    p.append(part(s.circle(ra, ro, 13.0), 18.0, 25.0, 3.0, 'dome'))
    # The two triangular light wells on the diagonal axis, under low glass roofs.
    p.append(part(s.ring([(-42.0, -23.4), (-13.0, -10.0), (-38.0, 1.6)]), 18.0, 20.0, 2.0, 'pyramidal'))
    p.append(part(s.ring([(22.0, -3.6), (48.5, -3.9), (48.5, 23.4)]), 18.0, 20.0, 2.0, 'pyramidal'))
    outline = s.ring([(-72.1, -33.6), (71.9, -33.2), (71.7, 33.7), (-72.3, 33.3)])
    # Its mark: the pillared hall, the slab on its thin columns, with the rotunda's dome over the roof.
    mark = ['...#####...',
            '..#######..',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.###',
            '#.#.#.#.###',
            '#.#.#.#.###',
            '#.#.#.#.###',
            '###########']
    # Seen from the north corner, looking south-south-east across the pillared hall on the north-east side.
    return {'o': [outline], 'p': p, 'v': 158, 'g': mark}
