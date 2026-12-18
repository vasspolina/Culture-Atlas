"""Musee National des Beaux-Arts d'Alger, El Hamma, Algiers (Paul Guion, 1928 to 1930; opened 5 May 1930).

A symmetrical, rectilinear block set into the hillside above the Jardin d'Essai du Hamma, at the head of the garden's
French axis, so it is known from the garden, seen up the avenue of palms with the hill behind. Sources: the Wikipedia
articles (French and English: three levels, casts on the ground floor, sculpture on the first, top-lit painting
galleries on the upper floor); two autochrome photographs of 1930 from the garden with the building in scaffolding
(Wikimedia Commons, "Le jardin Francais et le palais des Beaux-Arts en construction - A61122S/A61123S"); the present
garden front from the axis ("MNBAR.JPG", "MNBA.jpg", "Jardin d'essai ibra.jpg"); the side seen from rue Mohamed
Belouizdad ("Station Jardin d'essai - 2025-05-03 - IMG 101.jpg"); the pergola on the roof terrace ("Terrasse du musee
des beaux arts d'Alger.jpg"); and Esri World Imagery from above. OpenStreetMap (way 264333156) outlines a 72 by 36 m
block; the aerial view shows the building reaching some 8 m further towards the garden and further east, so the outline
here is taken from the aerial view (its imagery set about 2.5 m east-south-east of OpenStreetMap's, corrected).

What the photographs and the aerial view show, front to back: a front block whose garden face carries the tall windows
and a band of small ones under the balustrade; its roof a deep planted terrace; across the terrace, the pergola on
mosaic-banded columns standing before the arched windows of the back range, which holds the top-lit galleries (two long
skylights from above) under a stepped attic; a central block rising through the pergola level on the axis; and at
either end a range from front to back with a pavilion at each corner, the back pair under tiled hipped roofs. No
height is published: all heights are estimated from the photographs against the 81 m width, from the ground at the foot
of the garden front (the hill rises behind, so the back range is partly buried): front block 17 m, back range 23 m,
attic 25 m, end pavilions 26 to 27 m.

`along` runs east-south-east along the garden front (bearing 117), from the pin; `out` runs back into the hill,
south-south-west. The garden front is at out = -31, the back at out = 12; the building runs from along = -50 to 31 and
its axis is at along = -9.5.
"""


def draw(h):
    s = h.site(117)
    part = h.part
    a0, a1 = -50.0, 31.0          # the whole width
    w0, w1 = -42.0, 23.0          # between the end ranges
    front, back = -31.0, 12.0
    p = []
    # The front block, its garden face with the tall windows; its roof is the terrace.
    p.append(part(s.box(w0, w1, front, -8), 0, 17.0))
    # The back range with the arched gallery facing the terrace, and its stepped attic.
    p.append(part(s.box(w0, w1, -8, back), 0, 23.0))
    p.append(part(s.box(w0 + 1, w1 - 1, -4, back - 1), 23.0, 25.0))
    # The two long skylights of the painting galleries, either side of the axis.
    p.append(part(s.box(-38, -15, -2, 7), 25.0, 26.6, 1.6, 'gabled'))
    p.append(part(s.box(-4, 19, -2, 7), 25.0, 26.6, 1.6, 'gabled'))
    # The central block on the axis, rising through the pergola level, with its own skylight.
    p.append(part(s.box(-14, -5, -25, -8), 17.0, 24.0))
    p.append(part(s.box(-11.5, -7.5, -20, -14), 24.0, 25.0))
    # The end ranges, front to back, and their corner pavilions; the back pair under tiled hipped roofs.
    for e0, e1 in ((a0, w0), (w1, a1)):
        p.append(part(s.box(e0, e1, front, back), 0, 21.0))
        p.append(part(s.box(e0, e1, front, front + 8), 21.0, 26.0))
        p.append(part(s.box(e0, e1, back - 9, back), 21.0, 27.0, 3.0, 'hipped'))
    # The pergola along the foot of the arched gallery: two rows of columns under a slab of beams.
    p.append(part(s.box(w0 + 1, w1 - 1, -12.5, -8), 21.0, 21.7))
    for i in range(7):
        a = w0 + 2 + i * (w1 - w0 - 4) / 6
        p.append(part(s.box(a - 0.4, a + 0.4, -12.4, -11.6), 17.0, 21.0))
    # The ground it covers.
    o = s.ring([(a0, front), (a1, front), (a1, back), (a0, back)])
    # Its mark: the garden front, end pavilions, the attic and central block, the pergola, the windowed front block.
    mark = ['##.......##',
            '##..###..##',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.##.#.##.#',
            '###########',
            '#.##.#.##.#',
            '###########']
    # Seen from the Jardin d'Essai, up the garden's axis: the camera looks south-south-west at the garden front.
    return {'o': [o], 'p': p, 'v': 207, 'g': mark}
