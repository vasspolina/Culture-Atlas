"""National Museum of Ethiopia, Addis Ababa, at Arat Kilo / Sidist Kilo on King George VI Street, beside the graduate
school of Addis Ababa University (a concrete building completed in 1976, per Capital; architect not found in the
sources read).

There was no mapped file for this record. The outline is OpenStreetMap's way 200657467 "National Museum of Ethiopia"
(tourism=museum, wikidata Q2652168), a near-square of 22.9 m by 23.1 m on which the pin sits; Esri World Imagery seen
straight down shows the same square roof with a square skylight in its middle, and the footpath from the garden to the
east ends at a flight of steps on the east side. The massing comes from Wikimedia Commons photographs:
"Ethiopian National Museum in Addis Ababa.jpg" and "Museo Nazionale d'Etiopia, esterno 02.jpg" (the east front
square on), "esterno 01.jpg" (the east front and the north side from the north-east) and "National Museum of
Ethiopia.jpg" (the central hall, galleries on three levels round an open well under the skylight). It is a closed
concrete cube: a semi-basement plinth; above it a ground storey of piers with grilled glazing set back between them;
over that a blank two-storey upper block, cantilevered a little over the piers, with pairs of slit windows and the
central mosaic panel; a canopy over the entrance and a straight flight of steps up to it, lawns either side.
Published: the 1976 date. The plan size is OpenStreetMap's, which the imagery confirms (about 23.5 m on the roof).
No heights are published; all are estimates from the square-on photograph, scaled by the 23 m front (36 px per metre)
and checked against people on the steps: plinth 2.6 m, ground storey to 5.8 m, parapet 14.4 m; the skylight
(about 11 m square on the imagery, with a ridge across it east to west) taken as a 1.2 m glazed lantern. The pier
rhythm is read from the front (piers 1.0, 4.4, 7.9, 15.1, 18.6 and 22.0 m from its south end, the mosaic bay between
7.9 and 15.1); the north side is given the same rhythm, as far as the oblique photograph shows. No photograph of the
south or west sides was found, so they carry only the corner piers. Canopy (5 m wide, 3 m deep) and steps (4.5 m
wide, 6.6 m out from the front, on the imagery) are estimates. The imagery is a little off nadir and shows some of
the south face, so the true footprint may lie two or three metres south of the traced roof.
`along` runs north along the east (entrance) front from the building's south-east corner; `out` runs square to it,
east towards the garden and King George VI Street, so the building lies at negative out, from 0 to -23.15, and from
along 0 to 22.85.
"""

A, B = 22.85, 23.15          # along (north-south) and out (east-west) sizes of OpenStreetMap's square


def draw(h):
    # The frame's origin is the south-east corner of OpenStreetMap's outline (way 200657467).
    s = h.site(354.7, 9.0379271, 38.7619711)
    part = h.part
    p = []
    plinth, g1, top = 2.6, 5.8, 14.4
    # The semi-basement plinth under the whole building.
    p.append(part(s.box(0, A, -B, 0), 0, plinth))
    # The ground storey: grilled glazing set back between the piers, under the cantilevered upper block.
    p.append(part(s.box(1.4, A - 1.4, -B + 1.4, -1.4), plinth, g1))
    # The piers, 0.6 m square, 0.7 m in from the upper block's face: the four corners ...
    def pier(a, o):
        p.append(part(s.box(a - 0.3, a + 0.3, o - 0.3, o + 0.3), plinth, g1))
    for a in (1.0, A - 1.0):
        for o in (-1.0, -B + 1.0):
            pier(a, o)
    # ... the east front's bays (the wide middle one holds the entrance) ...
    for a in (4.4, 7.9, 15.1, 18.6):
        pier(a, -1.0)
    # ... and the north side's, as far as the oblique photograph shows them.
    for o in (-4.4, -7.9, -15.2, -18.7):
        pier(A - 1.0, o)
    # The blank upper block: two storeys of galleries round the central well, slit windows, the mosaic on the front.
    p.append(part(s.box(0, A, -B, 0), g1, top))
    # The skylight over the well: a low glazed lantern, its ridge east to west.
    p.append(part(s.box(6.1, 16.7, -17.1, -6.1), top, top + 1.2, 1.2, 'gabled'))
    # The entrance canopy, centred on the front under the mosaic.
    mid = 11.43
    p.append(part(s.box(mid - 2.5, mid + 2.5, -1.4, 3.0), 5.6, 7.2))
    # The landing before the door and the straight flight of steps down to the garden.
    p.append(part(s.box(mid - 2.25, mid + 2.25, 0, 1.5), 0, plinth))
    for i, t in enumerate((2.0, 1.4, 0.8, 0.3)):
        o0 = 1.5 + i * 1.28
        p.append(part(s.box(mid - 2.25, mid + 2.25, o0, o0 + 1.28), 0, t))
    o = s.ring([(0, 0), (11.44, -0.01), (A, -0.01), (A, -B), (-0.01, -23.14)])
    # Its mark: the east front, the slit windows either side of the mosaic, the canopy, the piers, the steps.
    mark = ['###########',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '#...###...#',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '###########',
            '.#.#...#.#.',
            '.#.#...#.#.',
            '.#.#####.#.',
            '...#####...']
    # Seen from the garden to the east, a little from the north, as in the photographs: the camera looks west-south-west.
    return {'o': [o], 'p': p, 'v': 255, 'g': mark}
