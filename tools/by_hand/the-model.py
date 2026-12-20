"""The Model, The Mall, Sligo: the former Model School (James Owen for the Board of Works, 1862), with the gallery
extension of 2000-01 (McCullough Mulvin) and the northern extension of 2008-10 (Sheridan Woods: studios, performance
space, new entrance from the north).

Sources: OpenStreetMap's footprint (way 555767257, "Sligo Model School"; the site polygon 97817320 carries the name and
Wikidata), Esri aerial imagery, the National Inventory of Architectural Heritage entry 32007143 (two-storey Italianate
palazzo; main east-west front block with a forward break at its east end; hipped slate roof; ashlar chimneys on the
ridges; single-storey rear wings at east and west; extension under a standing-seam copper roof with glazing panels), and
the photograph "Sligo - The Model gallery, 2011.jpg" (Wikimedia Commons), taken from the lawn on The Mall, showing the
long front range and the taller hipped east pavilion with its bracketed eaves and a single-storey wing beyond.
No heights are published: eaves (9.5 m, pavilion 10.5 m), ridges, and the north extension's 11 m (read from its shadow
on the aerial) are estimates. The footprint is OpenStreetMap's, which is rectilinear on a bearing of 82.5 degrees.

`along` runs east along the front (bearing 82.5) from the footprint's south-west corner; `back` runs north, away from The
Mall (back = -out). The record's pin lies on the lawn about 60 m south-west of the building.
"""


def draw(h):
    s = h.site(82.5, 54.272804, -8.468856)
    part = h.part

    def box(a0, a1, b0, b1):
        return s.box(a0, a1, -b0, -b1)

    p = []
    # The 1862 school: the long two-storey front range under a hipped slate roof.
    p.append(part(box(0, 35.4, 0, 12), 0, 13.5, 4.0, 'hipped'))
    # The east block, taller, with its two-bay forward break towards the lawn (the pavilion of the photograph).
    p.append(part(box(27.2, 42.6, 0, 20.3), 0, 15.0, 4.5, 'hipped'))
    p.append(part(box(35.4, 42.6, -4.8, 3), 0, 14.0, 3.5, 'hipped'))
    # Ashlar chimneys on the ridges.
    for a, b, top in ((6, 6, 15.0), (18, 6, 15.0), (34.5, 16, 16.8)):
        p.append(part(box(a - 0.6, a + 0.6, b - 0.9, b + 0.9), 9.0, top))
    # West wing along the lane: two storeys at the front, then a low range running back.
    p.append(part(box(0, 4.1, 10.1, 21.1), 0, 9.0))
    p.append(part(box(0.4, 4.1, 21.1, 34.8), 0, 5.0))
    # The 2000-01 galleries behind the school, under copper roofs with glazing.
    p.append(part(box(4.1, 27.2, 12, 29.2), 0, 9.0, 1.5, 'gabled'))
    p.append(part(box(27.2, 42.6, 20.3, 29.2), 0, 8.0))
    # Single-storey east wing at the rear, with its parapet.
    p.append(part(box(42.6, 49.5, 20.3, 29.2), 0, 5.0))
    # The link between galleries and the north extension.
    p.append(part(box(4.1, 29.2, 29.2, 34.8), 0, 8.0))
    # Sheridan Woods' 2008-10 extension across the north side: studios, performance space, the north entrance.
    p.append(part(box(0.4, 50.5, 34.8, 47.5), 0, 11.0))

    outline = [(0, 0), (0, 10.1), (4.1, 10.2), (4.1, 21.1), (0.4, 21.1), (0.4, 47.5), (50.5, 47.5), (50.5, 34.7),
               (29.2, 34.8), (29.2, 29.2), (49.4, 29.2), (49.5, 20.3), (42.7, 20.3), (42.6, -4.8), (35.4, -4.8),
               (35.4, 0.1), (27.2, 0.0)]
    o = s.ring([(a, -b) for a, b in outline])
    # Its mark: the palazzo front, chimneys over the long range and the taller pavilion at the east end.
    mark = ['..#.....#..',
            '..#...#####',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the lawn on The Mall, a little east of south, as in the photograph.
    return {'o': [o], 'p': p, 'v': 335, 'g': mark}
