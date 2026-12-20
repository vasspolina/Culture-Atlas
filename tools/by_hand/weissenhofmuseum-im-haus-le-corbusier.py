"""Weissenhofmuseum im Haus Le Corbusier: the double house (Doppelhaus) at Rathenaustrasse 1-3 on the Weissenhof
Estate, Stuttgart (Le Corbusier and Pierre Jeanneret, 1927, for the Werkbund exhibition "Die Wohnung"; museum since
2006). The whole double house is drawn; Le Corbusier's single house (Citrohan type) next door, mapped separately, is
not.

Sources: OpenStreetMap's footprint (way 28005515, "Le-Corbusier-Haus", Rathenaustrasse 1-3, 4 levels, flat roof),
a slab 25.0 by 5.1 m running north-north-east above Rathenaustrasse, with two stair towers 3.1 m wide standing 5.3 m
out from its back (west, hillside) face. Wikidata Q111487855 puts the house at 48.79988, 9.17772. Photograph: the
Commons view "20170820 Stuttgart - Rathenaustrasse 1, 3.jpg" (from the street, looking at the south end and the east
front): an open ground floor on thin round pilotis behind a street plinth, the main floor as a white band with one
long ribbon window, and above it the roof floor, closed to the street by a parapet, with a thin roof canopy carried
between solid end walls, the south end wall rising above the canopy.
Estimated: every height, read from the photograph: pilotis floor 2.7 m, main floor to 6.0 m, the roof floor's canopy
at 9.0 to 9.3 m, the end walls to 9.8 m, the stair towers to 9.0 m; the roof room's depth (2.3 m, along the back),
the parapet's 1.1 m and the column spacing. Ground is taken as level at the street side (the hill rises to the west).

`along` runs north-north-east (bearing 8) along the slab from the house's centre, -11.9 at the south end to 13.1 at
the north; `out` runs east-south-east from the back face (0) to the street front (5.1); the stair towers lie at
negative `out`.
"""


def draw(h):
    s = h.site(8, 48.79988, 9.17766)
    part = h.part
    p = []
    a0, a1, w = -11.9, 13.1, 5.1
    towers = [(-6.4, -3.2), (7.3, 10.4)]

    outline = s.ring([(a0, 0), (-6.4, 0), (-6.4, -5.3), (-3.2, -5.3), (-3.2, 0), (7.3, 0), (7.3, -5.2),
                      (10.4, -5.2), (10.4, 0), (a1, 0), (a1, w), (a0, w)])

    # Ground floor: the enclosed service rooms along the back, and the pilotis along the street front.
    p.append(part(s.box(a0, a1, 0, 2.4), 0, 2.7))
    for a in (-11.4, -6.8, -2.2, 2.4, 7.0, 12.6):
        p.append(part(s.box(a - 0.15, a + 0.15, 4.4, 4.7), 0, 2.7))
    # Main floor, the white band with the ribbon window.
    p.append(part(s.box(a0, a1, 0, w), 2.7, 6.0))
    # Roof floor: the roof room along the back, the street parapet, the end walls, the canopy.
    p.append(part(s.box(a0, a1, 0, 2.3), 6.0, 9.0))
    p.append(part(s.box(a0, a1, w - 0.25, w), 6.0, 7.1))
    p.append(part(s.box(a0, a0 + 0.3, 0, w), 6.0, 9.8))
    p.append(part(s.box(a1 - 0.3, a1, 0, w), 6.0, 9.4))
    p.append(part(s.box(a0, a1, 0, w - 0.6), 9.0, 9.3))
    # The stair towers on the hillside.
    for t0, t1 in towers:
        p.append(part(s.box(t0, t1, -5.25, 0), 0, 9.0))

    return {
        'o': [outline],
        'p': p,
        'v': 315,
        'g': [
            "#..........",
            "###########",
            "#.........#",
            "#.........#",
            "###########",
            "#.........#",
            "###########",
            ".#..#..#..#",
            ".#..#..#..#",
        ],
    }
