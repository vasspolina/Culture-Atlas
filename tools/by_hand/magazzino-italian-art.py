"""Magazzino Italian Art, 2700 Route 9, Philipstown near Cold Spring (1964 dairy warehouse; renovation and addition
Miguel Quismondo, MQ Architecture, 2017).

From MQ Architecture's drawings published on ArchDaily (ground floor plan, axonometric, four elevations), its photographs
(the addition seen across the meadow from the northwest), the museum's own architecture page, and an Esri aerial view.
The old L-shaped warehouse (about 11,000 sq ft, published) is kept as a white single-storey block: a long wing on the
car park side and a short wing towards Route 9. The new gallery (about 14,000 sq ft, published), a taller concrete box
clad in translucent panels over gable trusses, stands parallel to the long wing across a granite courtyard; a glazed
lobby joins them at the east end and a low glass link at the west. OpenStreetMap maps one ring (way 1386132241) whose
overall size, 71 by 38 m, matches the plan; its west wing is drawn wider than the plan shows, so the outline here is
redrawn from the plan at that overall size. Heights are measured from the elevations scaled by the plan (estimates):
old wings 5.2 m, new gallery 8.0 m, lobby 3.4 m, link 3.0 m. The Robert Olnick Pavilion (2023), 100 m to the
south-east, is not drawn. `along` runs north-east along the car park front from the building's south corner; `w`
runs north-west from that front (out = -w).
"""


def draw(h):
    s = h.site(58.8, 41.4295356, -73.9151587)
    part = h.part

    def box(a0, a1, w0, w1):
        return s.box(a0, a1, -w1, -w0)

    p = []
    # The 1964 warehouse: the long wing on the car park, and the short wing towards Route 9.
    p.append(part(box(0, 63.5, 0, 11.8), 0, 5.2))
    p.append(part(box(0, 16.0, 11.8, 32.6), 0, 5.2))
    # Its skylights, low boxes along the long wing's gallery path (aerial view).
    for a in (6, 18, 30, 42):
        p.append(part(box(a, a + 2.6, 5.0, 6.8), 5.2, 5.9))
    for w in (17, 26):
        p.append(part(box(6.5, 9.1, w, w + 1.8), 5.2, 5.9))
    # The 2017 gallery: the tall translucent box across the courtyard.
    p.append(part(box(23.3, 71.0, 23.5, 38.0), 0, 8.0))
    # The glazed lobby at the east end of the courtyard, and the glass link at its west end.
    p.append(part(box(44.0, 56.3, 11.8, 23.5), 0, 3.4))
    p.append(part(box(16.0, 23.3, 23.5, 26.0), 0, 3.0))
    pts = [(0, 0), (63.5, 0), (63.5, 11.8), (56.3, 11.8), (56.3, 23.5), (71.0, 23.5), (71.0, 38.0), (23.3, 38.0),
           (23.3, 26.0), (16.0, 26.0), (16.0, 32.6), (0, 32.6)]
    o = s.ring([(a, -w) for a, w in pts])
    # Its mark: the long pale gallery box, with the low old wing beside it, as seen from the meadow.
    mark = ['...........',
            '#######....',
            '#.#.#.#....',
            '#.#.#.#.###',
            '#.#.#.#.#.#',
            '#######.#.#',
            '###########']
    # Seen from the meadow to the north-west, as in the photographs: the camera looks south-east at the gallery.
    return {'o': [o], 'p': p, 'v': 149, 'g': mark}
