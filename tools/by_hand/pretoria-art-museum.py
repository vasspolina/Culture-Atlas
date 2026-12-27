"""Pretoria Art Museum, Arcadia Park, Pretoria (Burg, Lodge and Burg with W. G. McIntosh; begun 1962, opened 20 May 1964).

A long, low International Style pavilion on a terrace: a flat roof with a deep overhang and a light stone fascia, and
under it a dark granite band that seems to float, with a strip of windows above it and another below. Rooflights and
plant stand on the roof; workrooms and a loading block step back toward Francis Baard Street behind.

Measured: the plan, from Esri World Imagery (OpenStreetMap way 433789316 is the walled plot, larger than the building).
Estimated: the heights, from a photograph of the west front whose length is known from the plan: terrace 1.8 m, window
strips and granite band to 5.8 m, roof edge to 6.4 m, plant to 7.9 m. The rooflights and the back blocks are seen only
from above, so their heights are a guess. Seen: west front, its corner with the south front, details, and from above;
not the north side from the ground.

`along` runs east (bearing 85.5), `out` runs south into the park; the south edge of the roof is at out = 35.
"""


def draw(h):
    s = h.site(85.5, -25.74807, 28.21363)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, to=None, across=0):
        p.append([[ring], base, top, rise, shape, to, across])

    # The terrace, then the pavilion: window strip, granite band standing out a little, window strip, roof slab.
    p.append(part(box(-61.5, 61.3, 8, 39.5), 0, 1.8))
    p.append(part(box(-53.2, 58.8, 9, 32.4), 1.8, 2.4))
    p.append(part(box(-53.6, 59.2, 9, 32.8), 2.4, 5))
    p.append(part(box(-53.2, 58.8, 9, 32.4), 5, 5.8))
    p.append(part(box(-56, 61.3, 8.5, 35), 5.8, 6.4))
    # On the roof: the west galleries' three rooflights, the long one over the east gallery, the plant in the middle.
    p.append(part(box(-52, -46.5, 14, 30), 6.4, 6.8))
    for o0, o1 in ((11.8, 18), (18.4, 22.6), (23, 31.2)):
        roof(box(-46, -11.5, o0, o1), 6.4, 7.3, .7, 'gabled')
    roof(box(12, 49.5, 20.5, 27.3), 6.4, 8, 1.4, 'gabled')
    p.append(part(box(-10.5, 11.5, 20.5, 26.5), 6.4, 7.9))
    # Behind: the middle wing with its plant, the workrooms to the west, the loading block toward the street.
    p.append(part(box(-10.3, 10, -8.6, 8.5), 0, 6.4))
    p.append(part(box(-8.5, 7.5, -4.5, 3), 6.4, 7.6))
    p.append(part(box(-36.3, -10.3, -16.4, 8.5), 0, 5.6))
    p.append(part(box(-36, -22, -15.6, -.8), 5.6, 6.2))
    roof(box(-34, -14.5, .8, 8.2), 5.6, 7.2, 1.6, 'hipped')
    p.append(part(box(-14.7, 9.7, -26.5, -8.6), 0, 5.2))
    p.append(part(box(-11.5, -8, -20.5, -14), 5.2, 6))

    outline = s.ring([(-61.5, 39.5), (61.3, 39.5), (61.3, 8), (10, 8), (10, -26.5), (-14.7, -26.5), (-14.7, -16.4),
                      (-36.3, -16.4), (-36.3, 8), (-61.5, 8)])
    # The wide roof, the dark band between two strips of windows, the terrace.
    mark = ['....###....',
            '###########',
            '.#.#.#.#.#.',
            '.#########.',
            '.#########.',
            '.#.#.#.#.#.',
            '###########']
    return {'o': [outline], 'p': p, 'v': 50, 'g': mark}
