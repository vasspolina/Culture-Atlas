"""Beursschouwburg, Auguste Ortsstraat 20-28, Brussels (Brasserie Flamande, 1885; no. 26-28 joined 1922; theatre by
Jacques Cuisinier, 1946-47; arts centre by Vink, 1991 design, finished 2004; renovation by Bovenbouw due from 2027).

Sources: the plans and sections at 1:150 in De Smet Vermeulen's feasibility study (beursschouwburg.be, 23 Jan 2019:
levels 0 and 5, sections A to D), measured off the sheets; the Commons photographs of the street front
("Brussel-Beursschouwburg (1)" to "(6)", "Beursschouwburg 2015-06", "Bruxelles rue Auguste Orts 20-24"); an Esri
aerial view. OpenStreetMap's outline (way 244955711, from UrbIS) lies on the study's level-0 plan almost line for line,
so it is kept as the outline and the parts follow it. Heights are read from the sections (ground = street level), so
they are measured, not published: the low front (nos. 20-24) with its roof terrace at 16.4 m and balustrade to 17.6 m;
the tall bay (nos. 26-28) with the big arched window, to 25.6 m under its dormer roof; the Zilveren Zaal on top of the
Gouden Zaal, a box to 24 m; the fly tower behind it, 24 m; the technical room under a mansard roof to 30.1 m behind the
tall bay; the 2004 wing through to the Karperbrug, a gabled house with eaves at 16.5 m and ridge at 21.7 m. The glass
and iron canopy over the pavement is OpenStreetMap's (building=roof), at the height the sections give it.

`along` runs down the Ortsstraat from the north-west corner of the front (next to no. 32) towards the Beurs, the front
is 18.9 m long; `out` runs from the front into the block, south-west. The building opens looking at the front.
"""


def draw(h):
    s = h.site(123.575, 50.848720, 4.3482827)
    part = h.part
    p = []

    def poly(pts, base, top, roof=0, shape='', across=0):
        p.append([[s.ring(pts)], base, top, roof, shape, None, across])

    # The low front, nos. 20-24: café, foyer and the Gouden Zaal's foyer, then the roof terrace behind a balustrade.
    p.append(part(s.box(5.9, 18.9, 0, 7.3), 0, 16.4))
    p.append(part(s.box(5.9, 18.9, 0, 0.6), 16.4, 17.6))
    # The tall bay, nos. 26-28: the arched window and two storeys above it, a dormered roof.
    p.append(part(s.box(0, 5.9, 0, 9.7), 0, 25.6, 2.1, 'mansard'))
    # Behind it: a low step, the technical room under its tall mansard, and the back block by the stage.
    p.append(part(s.box(0, 5.9, 9.7, 12.7), 0, 21.5))
    p.append(part(s.box(0, 5.9, 12.7, 25.3), 0, 25.2))
    p.append(part(s.box(0, 5.9, 12.7, 25.3), 25.2, 30.1, 4.9, 'mansard'))
    poly([(0, 25.3), (5.9, 25.3), (5.9, 30.0), (5.1, 30.5), (0.2, 31.7), (0, 31.7)], 0, 25.0)
    # The halls: the Gouden Zaal (1946) and the Zilveren Zaal stacked on it, one box to 24 m.
    p.append(part(s.box(5.9, 16.9, 7.3, 27.0), 0, 24.0))
    # The fly tower at the back, on the five-sided end of the plot.
    poly([(5.9, 27.0), (16.9, 27.0), (17.3, 31.9), (15.4, 33.4), (15.5, 35.0), (13.8, 36.5), (10.6, 38.6), (5.1, 30.5)],
         0, 24.0)
    # Along the south-east party wall: the stair to the Zilveren Zaal, and the café's low back under a flat roof.
    p.append(part(s.box(16.9, 18.9, 7.3, 17.5), 0, 21.0))
    poly([(16.9, 17.5), (18.9, 17.5), (18.8, 17.9), (19.3, 19.9), (19.6, 21.0), (21.4, 23.8), (19.0, 27.0), (17.3, 26.6),
          (16.9, 27.0)], 0, 5.5)
    # North-west of the tall bay, behind no. 32: the stair and lift tower, then the glass-roofed link.
    poly([(0, 9.7), (0, 25.3), (-3.9, 25.0), (-4.0, 19.0), (-4.1, 15.7), (-3.0, 15.6), (0.1, 15.4)], 0, 21.5)
    poly([(0, 25.3), (0, 31.7), (-1.4, 32.7), (-3.5, 33.3), (-3.4, 33.6), (-3.9, 25.7)], 0, 18.0)
    # The house on the Karperbrug bought in 2004: its ridge runs with that street.
    poly([(-3.9, 25.7), (-5.6, 26.2), (-5.8, 25.7), (-7.6, 26.2), (-12.8, 28.0), (-12.7, 28.4), (-18.7, 30.2),
          (-18.1, 32.1), (-16.8, 35.8), (-16.2, 37.8), (-3.4, 33.6)], 0, 21.7, 5.2, 'gabled', across=1)
    # The glass and iron canopy over the pavement, the whole width of the front.
    p.append(part(s.box(0, 18.9, -4.2, 0), 4.3, 4.9))
    # OpenStreetMap's outline (way 244955711), which the study's plans confirm.
    outline = [(9.5, 0.0), (2.2, 0.0), (0.0, 0.0), (0.1, 15.4), (-3.0, 15.6), (-4.1, 15.7), (-4.0, 19.0), (-3.9, 25.0),
               (-3.9, 25.7), (-5.6, 26.2), (-5.8, 25.7), (-7.6, 26.2), (-12.8, 28.0), (-12.7, 28.4), (-18.7, 30.2),
               (-18.1, 32.1), (-16.8, 35.8), (-16.2, 37.8), (-3.4, 33.6), (-3.5, 33.3), (-1.4, 32.7), (0.2, 31.7),
               (5.1, 30.5), (10.6, 38.6), (13.8, 36.5), (13.6, 36.2), (15.5, 35.0), (15.4, 33.4), (17.4, 31.9),
               (17.3, 26.6), (19.0, 27.0), (21.4, 23.8), (19.6, 21.0), (19.3, 19.9), (18.8, 17.9), (18.9, 0.0),
               (15.2, 0.0)]
    o = s.ring(outline)
    # Its mark: the front, the low part with its balustrade, the tall bay with the arched window, the canopy.
    mark = ['.......###.',
            '......#####',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.##.##',
            '#.#.#.#...#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#']
    # Seen from across the Ortsstraat, looking south-west at the front.
    return {'o': [o], 'p': p, 'v': 214, 'g': mark}
