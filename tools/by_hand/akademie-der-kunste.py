"""Akademie der Kuenste, Pariser Platz 4, Berlin (Behnisch & Partner with Werner Durth, opened April 2005, around the
remains of Ernst von Ihne's exhibition halls of 1904 to 1907).

The plot runs 102 m from Pariser Platz south to Behrenstrasse, 35.7 m wide, between the DZ Bank (west) and the Hotel
Adlon (east). On the square stands the glass head building, its facade a grid of glass with a rod frame hung in front,
under a recessed glazed top storey and a canopy of printed glass that oversails it. Behind it the main foyer runs as a
spine through to Behrenstrasse under a glass roof; in the middle of the plot are Ihne's top-lit halls with a large
glass-roofed hall on their east side, and a service strip along the DZ Bank wall; on Behrenstrasse a rendered block
(Baunetz calls it the archive building) closes the plot, with a glazed rooftop room (the China Club) on it.

Sources: OpenStreetMap (way 237816189, the academy, 22 m flat; way 131487805, the Behrenstrasse block, tagged as part
of the hotel at Behrenstrasse 72; both kept as mapped, together a clean 35.7 by 101.7 m rectangle); Baunetz Wissen
(facade about 40 m wide, archive building closing the plot on Behrenstrasse, central hall with glass roof); Berliner
Zeitung (foyer linking Pariser Platz and Behrenstrasse); Tagesspiegel (the club's rooftop at the rear of the academy);
Wikimedia Commons photographs of the front from the square (Berlin Pariser Platz dk0989, Berlin Hotel Adlon dk0999,
Akademie der Kuenste Berlin 1 and 4, the 2008 panoramio view) and the Esri World Imagery tiles at zoom 19 for the roof
plan. No photograph of the Behrenstrasse side or of the roofs from an angle was seen.

Published: none of the heights. Estimated: the front glass to 22 m, level with the Adlon's eaves in the photographs
(and the Pariser Platz rule of 22 m eaves); the recessed top storey to 25 m and the canopy at 25.6 to 26.2 m, about
level with the DZ Bank's top; the middle of the plot lower, 17 to 20 m, as the aerial view's shadows suggest (it lies
in the shadow of the Behrenstrasse block); the Behrenstrasse block 22 m with its rooftop room to 25.5 m. Depths and
widths of the parts are measured from the aerial view.

`along` runs east along the Pariser Platz front from the academy's north-west corner (next to the DZ Bank); `out`
runs south, from the square towards Behrenstrasse.
"""


def draw(h):
    s = h.site(83.8, 52.5158252, 13.3792794)
    part = h.part
    W, D = 35.7, 101.7
    outline = s.box(0, W, 0, D)
    p = []
    # The head building on Pariser Platz: glass to the eaves, full width.
    p.append(part(s.box(0, W, 0, 16), 0, 22.0))
    # Its back half, narrower: the service strip along the DZ Bank wall is lower.
    p.append(part(s.box(8, W, 16, 27), 0, 22.0))
    p.append(part(s.box(0, 8, 16, 27), 0, 20.0))
    # The recessed glazed top storey and the printed-glass canopy that oversails the front.
    p.append(part(s.box(2.5, W - 2.5, 2.5, 26), 22.0, 25.0))
    p.append(part(s.box(0, W, -1.0, 16), 25.6, 26.2))
    # The middle of the plot: the service strip along the DZ Bank, the roof terrace, and the glass-roofed hall
    # around Ihne's exhibition halls, its glass roof rising towards the back.
    p.append(part(s.box(0, 8, 27, 82), 0, 20.0))
    p.append(part(s.box(8, W, 27, 40), 0, 18.0))
    p.append(part(s.box(8, W, 40, 82), 0, 19.5, 2.5, 'skillion'))
    # The Behrenstrasse block, and the glazed room on its roof.
    p.append(part(s.box(0, W, 82, D), 0, 22.0))
    p.append(part(s.box(15, W - 1, 90, 99), 22.0, 25.5))
    p.append(part(s.box(2, 12, 86, 96), 22.0, 24.0))
    # Its mark: the glass front under its canopy, with the entrance doors.
    mark = ['###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#...#.#.']
    # Seen from Pariser Platz, looking south at the glass front.
    return {'o': [outline], 'p': p, 'v': 174, 'g': mark}
