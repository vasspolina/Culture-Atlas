"""Haus Hohe Pappeln, Belvederer Allee 58, Weimar-Ehringsdorf (Henry van de Velde, his own house, built 1907 to 1908;
Klassik Stiftung Weimar since 2012).

A long house running north to south: a ground floor of rough-dressed limestone under a great tiled mansard roof whose
steep lower slope holds the upper storey and whose shallow upper slope is hipped. The south end, known from the garden,
is polygonal: three faces of the stone ground floor open on a raised terrace with a pergola and a flight of steps, and
the roof above carries the studio's large window. The north end comes to a point under a hipped cone of roof. On the
east side a flat-topped stone bay with a panelled parapet stands in front of a rendered block of two full storeys under
a low roof; tall rendered chimneys rise at both ends of the west roof.

Sources: OpenStreetMap's outline (assets/buildings/haus-hohe-pappeln.json, one part at 8 m with a mansard roof), used
as it is for the ground floor and checked against Esri World Imagery (z20), which shows the pointed north end, the
polygonal south end with its terrace and steps, and the flat-topped bay on the east; photographs on Wikimedia Commons
(Category:Haus Hohe Pappeln: "Haus Hohe Pappeln - Suedterrasse.jpg" and "Weimar-Haus Hohe Pappeln-1-CTH.JPG", the
south end; "Haus Hohe Pappeln - Ostansicht.jpg", the east side; "Haus Hohe Pappeln Weimar 01.JPG", the west roof and
chimneys from the lane; "Weimar-Haus Hohe Pappeln-3-CTH.jpg", from the south-west).

No heights are published. Estimated from the photographs: the stone ground floor's eaves at 5 m, the mansard's break
at about 9.5 m and its top at 11 m; the east bay's parapet at 6.3 m; the rendered east block to 8.2 m with its roof to
9.8 m; chimneys to 12.5 m; the south terrace 1.2 m above the garden. Plan from the outline: about 27 m north to south
and 12 m across.

`along` runs north, `out` runs east, from the pin, which stands on the house.
"""


def draw(h):
    s = h.site(0)
    part = h.part
    # OpenStreetMap's outline, metres east (x) and north (y) of the pin, written as (along, out) = (y, x).
    outline = s.ring([(11.0, -6.2), (16.4, -1.3), (13.0, 2.5), (10.1, 3.9), (10.1, 5.3), (-7.1, 6.2), (-9.7, 4.1),
                      (-9.7, 2.2), (-10.5, 2.2), (-10.7, -1.3), (-7.8, -4.0), (-3.3, -4.1), (-3.5, -5.6), (3.3, -5.9),
                      (4.3, -6.7), (6.1, -6.7), (7.1, -6.0)])
    p = []
    # The stone ground floor over the whole outline.
    p.append(part(outline, 0, 5.0))
    # The mansard roof: pointed to the north, polygonal to the south.
    roof = s.ring([(11.0, -5.9), (16.0, -1.3), (12.8, 2.4), (10.0, 3.6), (-7.0, 3.6), (-10.2, 1.8), (-10.4, -1.3),
                   (-7.6, -3.9), (-3.4, -5.6), (3.3, -5.8)])
    p.append(part(roof, 5.0, 11.0, 6.0, 'mansard'))
    # East side: the rendered block of two full storeys under a low roof, and the flat stone bay in front of it.
    p.append(part(s.box(-7.0, 3.6, 2.4, 6.0), 0, 9.8, 1.6, 'hipped'))
    p.append(part(s.box(3.6, 10.1, 3.0, 5.6), 0, 6.3))
    # Chimneys at both ends of the west roof, and one on the east block.
    for a, o in ((9.0, -5.4), (-3.0, -5.0)):
        p.append(part(s.box(a - 0.7, a + 0.7, o - 0.6, o + 0.6), 0, 12.5))
    p.append(part(s.box(-1.5, -0.3, 4.2, 5.4), 0, 11.5))
    # The south terrace round the polygonal end, and the steps down from it.
    terrace = s.ring([(-7.0, 6.2), (-10.0, 6.8), (-14.0, 5.0), (-14.0, -4.5), (-10.5, -6.5), (-7.8, -6.0),
                      (-7.8, -4.0), (-10.7, -1.3), (-10.5, 2.2), (-9.7, 2.2), (-9.7, 4.1)])
    p.append(part(terrace, 0, 1.2))
    p.append(part(s.box(-16.2, -14.0, -1.2, 1.2), 0, 0.6))
    return {
        'o': [outline],
        'p': p,
        'v': 345,
        'g': [
            '....###....',
            '...#####...',
            '..#.###.#..',
            '..#.#.#.#..',
            '..#.###.#..',
            '.#########.',
            '.#.#...#.#.',
            '.#.#.#.#.#.',
            '#####.#####',
            '....###....',
            '...#####...',
        ],
    }
