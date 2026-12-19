"""Lentos Kunstmuseum Linz, Ernst-Koref-Promenade 1, on the south bank of the Danube (Weber Hofer Partner, Zurich;
competition 1998, opened May 2003).

A long flat-roofed box of concrete hung with a skin of glass panels. A great opening cuts through its ground storey, the
"Donaufenster" (sculpture hall and covered entrance court), open to the promenade on one side and to the river on the
other, and the gallery floor above it spans the gap as a bridge. Sources: German Wikipedia and Baunetz Wissen (130 m
long, the opening about 60 m wide, three levels, the bridge free-spanning); Wikimedia Commons photographs from the city
side square on to the opening ("Lentos Art Museum.jpg"), from the Nibelungen bridge ("Lentos Donau.jpg",
"Linz Skyline 2025 - Lentos bis Brücken.jpg"), from across the river ("Lentos Kunstmuseum across the Danube
(287553289).jpg"), of the south-west end with the cafe terrace ("Linz - Donaulände - Lentos-Kunstmuseum.jpg"); Esri satellite imagery,
on which OpenStreetMap's footprint (way 13959723) and its opening (way 223700074) sit well.

Published: the length (130 m) and the opening's width (about 60 m; the mapped opening is 55 m and is kept). Estimated
from the photographs, measured against people in them: the roof about 16 m above the promenade, the opening about 6.5 m
high (some 0.4 of the facade's height in the square-on view). The building stands on a plinth about 5 m above the
riverside path; the model starts at the promenade level.

`along` runs north-east, down the river, from the south-west end (the cafe end) at the city-side corner; `out` runs
square to it, to the right: the city side (the promenade) is out = 0, the river side out = -23.8.
"""


def draw(h):
    s = h.site(50.81, 48.308096, 14.288222)
    part = h.part
    L, W = 129.0, -23.8          # length and width of the mapped footprint
    a0, a1 = 19.0, 74.0          # the opening, from the mapped part
    top, gap = 16.0, 6.5
    p = [
        # The south-west block, with the cafe at its end, full height.
        part(s.box(0, a0, W, 0), 0, top),
        # The north-east block, with the entrance hall and foyer, full height.
        part(s.box(a1, L, W, 0), 0, top),
        # The gallery floor spanning the Donaufenster as a bridge.
        part(s.box(a0, a1, W, 0), gap, top),
    ]
    return {
        'o': [s.box(0, L, W, 0)],
        'p': p,
        'v': 140.8,              # looking south-east from across the river at the long facade and its opening
        'g': ['###########',
              '###########',
              '###########',
              '#####....##',
              '#####....##'],
    }
