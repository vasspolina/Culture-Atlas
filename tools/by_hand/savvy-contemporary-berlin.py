"""SAVVY Contemporary, Reinickendorfer Strasse 17, Berlin-Wedding (Gesundbrunnen): the corner building at
Reinickendorfer Strasse and Gerichtstrasse, beside the S-Bahn ring, a concrete commercial and residential block of
about the 1970s (architect and date not found) that held a supermarket and later a casino. SAVVY left the former
crematorium Wedding (silent green, Plantagenstrasse) and moved into its ground floor in September 2020; the
fascia over the shop front carries the sequinned letters SAVVY CONTEMPORARY / SAVVY LABORATORY. SAVVY uses the
ground floor only; the whole building is drawn because the space has no building of its own. The record's pin and
address (Reinickendorfer Strasse 110, the house-number point of no. 110 across the street) are about 105 m west of
this building; the page and footer of savvy-contemporary.com give no. 17, and OpenStreetMap's gallery node
"Savvy Contemporary" (node 4306025961, no. 17) stands inside this outline.

Sources: OpenStreetMap way 357559214 (no. 17, building=apartments, 5 levels, flat roof, from the Berlin ALKIS
cadastre), kept as the outline; Esri World Imagery at zoom 20 (the two-storey base over the whole plot with a flat
gravel roof running out to the railway edge, the taller block over its street half with parapets and a recessed top
storey); Wikimedia Commons photographs "SAVVY-CONTEMPORARY RomanDeckert17072021.jpg" (the corner from the south-west:
glazed ground floor and a dark fascia storey round the chamfered corner, a recessed band of windows, a windowless
two-storey box clad in exposed-aggregate concrete panels with a rounded corner cantilevered over it, a recessed top
storey with a rounded corner, a concrete frame on a post above its north-west part, a lower one-storey wing at the
window level to the east on the Gerichtstrasse side) and "SAVVY-CONTEMPORARY-SAVVY RomanDeckert17072021.jpg" (the
fascia over the chamfer). The dark tall block seen behind on the left belongs to no. 17A to the north and is not drawn.

Published: only the plan (ALKIS) and the five levels. Estimates, from the photograph (scaled by the entrance doors)
and the five levels: ground floor 4.2 m and fascia storey to 7.2 m, window storey to 10.2 m, the box to 16.4 m,
the recessed top storey to 19.4 m, the frame to 21 m; the set-backs and the extent of the box and top storey from
the aerial, corrected for its lean to the west.

`along` runs north-north-east (bearing 18) with the front on Reinickendorfer Strasse, from its southern end at the
chamfer (52.544748, 13.370537); `out` runs square to it, east-south-east, into the plot. The front lies at out 0
from along 0 to 24; the chamfer runs to (-3.5, 4.2), the Gerichtstrasse side lies at along -4.4 to -5.4 from out 4
to 18, the railway side runs from there to (18.5, 34.2), and no. 17A adjoins at along 24.
"""
import math

OUTLINE = [
    [13.3705792, 52.5447062], [13.3705746, 52.5446993], [13.3707661, 52.5446514], [13.3709034, 52.5447167],
    [13.3711021, 52.5448112], [13.371127, 52.5448575], [13.3708227, 52.5449184], [13.3706442, 52.544954],
    [13.3706419, 52.5449496], [13.3706681, 52.5449445], [13.370661, 52.5449305], [13.3706346, 52.5449356],
    [13.3706181, 52.5449039], [13.3706268, 52.5449022], [13.3706046, 52.5448601], [13.3705962, 52.5448618],
    [13.370537, 52.544748], [13.3705482, 52.5447459], [13.3705792, 52.5447062]]


def rounded(s, a0, a1, o0, o1, r):
    """A box with its south-west corner (a0, o0), the one on the street corner, rounded to radius r."""
    pts = [(a0 + r - r * math.cos(math.radians(d)), o0 + r - r * math.sin(math.radians(d))) for d in range(0, 91, 15)]
    return s.ring(pts + [(a1, o0), (a1, o1), (a0, o1)])


def draw(h):
    s = h.site(18, 52.544748, 13.370537)
    part = h.part
    p = [
        part(OUTLINE, 0, 7.2, 0, 'flat'),                                 # shop floor and fascia storey, whole plot
        part(s.box(1.5, 23.8, 1.5, 15.5), 7.2, 10.2, 0, 'flat'),          # recessed window storey
        part(s.box(0.5, 5.5, 15.5, 20.5), 7.2, 10.6, 0, 'flat'),          # low wing on the Gerichtstrasse side
        part(rounded(s, 0.5, 23.8, 0.8, 15.5, 2.5), 10.2, 16.4, 0, 'flat'),   # the cantilevered concrete box
        part(rounded(s, 3.0, 23.8, 1.8, 10.5, 2.0), 16.4, 19.4, 0, 'flat'),   # recessed top storey
        part(s.box(14.0, 14.5, 2.0, 2.5), 19.4, 20.2, 0, 'flat'),         # post of the roof frame
        part(s.box(14.0, 14.7, 1.8, 9.0), 20.2, 21.0, 0, 'flat'),         # frame beam, south
        part(s.box(14.0, 23.8, 1.8, 2.5), 20.2, 21.0, 0, 'flat'),         # frame beam, west
        part(s.box(23.1, 23.8, 2.5, 9.0), 20.2, 21.0, 0, 'flat'),         # frame beam, north
    ]
    g = ['..####.....',
         '..#.#####..',
         '..#######..',
         '##########.',
         '##########.',
         '##########.',
         '.#.#.#.#.#.',
         '###########',
         '#..#...#..#']
    return {'o': [OUTLINE], 'p': p, 'v': 63, 'g': g}
