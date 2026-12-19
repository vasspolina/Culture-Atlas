"""National Museum of Natural History, Smithsonian, on the north side of the National Mall between 9th and 12th Streets,
Washington (Hornblower & Marshall, 1904 to 1911; east and west wings Mills, Petticord & Mills, 1960s).

OpenStreetMap outlines the building well (way 66418787: the granite main block, about 170 m by 98 m, the south portico,
and the two later wings on its east and west ends), but stands all of it at 19.2 m, with a dome on no drum. The outline
is kept here (copied below, so the file does not read its own output) and the heights come from photographs on
Wikimedia Commons: the Madison Drive front ("National Museum of Natural History - Madison Drive - 2026"), the dome over
the east range ("Smithsonian National Museum of Natural History - facade view.jpg", "National Museum of Natural History
(side).jpg") and two aerial views from the Washington Monument side and from Federal Triangle ("Federal Triangle -
facing east.jpg", "Aerial view of Federal Triangle - facing west.jpg"). Published: the main block's length (about
170 m, as mapped), the exterior dome's width, 73 ft 11 in (22.5 m, Smithsonian Archives), and the rotunda's height
inside, 124 ft (37.8 m) above the first floor. Estimated from the photographs: the ranges' cornice at 20 m with low
grey hipped roofs to 23.5 m; the six-column portico's entablature at 21 m; the cross-gabled attic round the drum, its
pediments to 33 m; the drum to 35 m and the tiled dome to 43 m; the court infills' flat roofs at 23.5 m; the wings at
21.5 m with a set-back storey and a penthouse to 29 m. The plan of the courts and ranges is read from the aerial views.
`along` runs east along the Mall front from the pin; `out` runs south, towards the Mall; the main block lies from
along = -85 to 86 and out = -48 (Constitution Avenue) to 50 (Madison Drive), the dome's middle at along 0.5, out 28.
"""

OUTLINE = [[[-77.026114, 38.890759], [-77.026116, 38.890804], [-77.026948, 38.890798], [-77.026953, 38.891098],
            [-77.027019, 38.891097], [-77.02702, 38.891066], [-77.027547, 38.891059], [-77.027553, 38.891561],
            [-77.026979, 38.891569], [-77.02698, 38.891554], [-77.026872, 38.891554], [-77.026871, 38.891632],
            [-77.026849, 38.891634], [-77.026818, 38.89166], [-77.026816, 38.891673], [-77.026204, 38.891676],
            [-77.026206, 38.89174], [-77.025763, 38.891745], [-77.025762, 38.891683], [-77.025154, 38.891694],
            [-77.025154, 38.891683], [-77.025113, 38.891656], [-77.025098, 38.891658], [-77.0251, 38.891584],
            [-77.025007, 38.891586], [-77.025009, 38.891608], [-77.0244, 38.891614], [-77.02439, 38.891101],
            [-77.024922, 38.891097], [-77.024922, 38.891126], [-77.024984, 38.891124], [-77.024978, 38.890823],
            [-77.025813, 38.890807], [-77.025813, 38.89076], [-77.026114, 38.890759]]]


def draw(h):
    s = h.site(90, 38.891245, -77.02597)
    part = h.part
    p = []
    # The granite main block to its cornice: the ranges round two courts, and the central range north of the rotunda.
    p.append(part(s.box(-85.5, 86, -48, 49.5), 0, 20.0))
    # The low grey roofs on the ranges: south, north, west and east, and the central range from the rotunda north.
    for a0, a1, o0, o1 in ((-85.5, 86, 31, 49.5), (-85.5, 86, -48, -29), (-85.5, -66, -48, 49.5),
                           (67, 86, -48, 49.5), (-16, 17, -48, 12)):
        p.append(part(s.box(a0, a1, o0, o1), 20.0, 23.5, 3.5, 'hipped'))
    # The two courts, filled in with flat-roofed blocks ringed by glazing.
    p.append(part(s.box(-62, -20, -25, 27), 0, 23.5))
    p.append(part(s.box(21, 63, -25, 27), 0, 23.5))
    # The south pavilion: the portico of six Corinthian columns on Madison Drive, and the attic behind it.
    p.append(part(s.box(-12, 14, 48, 54), 0, 21.0))
    p.append(part(s.box(-18, 19, 10, 48.5), 0, 23.0))
    # Its cross-gabled attic round the drum, with a pediment and a lunette on each face.
    p.append(part(s.box(-12, 13, 11, 48.5), 20.0, 33.0, 5.5, 'gabled'))
    p.append(part(s.box(-18.5, 19.5, 17, 39), 20.0, 33.0, 5.5, 'gabled'))
    # The drum, the stepped rings and the tiled dome, and the ring round its oculus.
    p.append(part(s.circle(0.5, 28, 12.2), 20.0, 34.0))
    p.append(part(s.circle(0.5, 28, 11.8), 34.0, 35.2))
    p.append(part(s.circle(0.5, 28, 11.25), 35.2, 43.0, 7.8, 'dome'))
    p.append(part(s.circle(0.5, 28, 2.6, 16), 42.0, 43.6))
    # The west wing (12th Street) and the east wing (9th Street): the block, a set-back storey and a penthouse.
    for a0, a1, o0, o1 in ((-137, -85, -35, 21), (83, 137, -41, 16)):
        p.append(part(s.box(a0, a1, o0, o1), 0, 21.5))
        p.append(part(s.box(a0 + 3, a1 - 3, o0 + 3, o1 - 3), 21.5, 25.5))
        p.append(part(s.box(a0 + 11, a1 - 11, o0 + 12, o1 - 12), 25.5, 29.0))
    # Its mark: the dome over the pediment, the portico and the long colonnaded front.
    mark = ['....###....',
            '...#####...',
            '.....#.....',
            '...#####...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Mall, looking north at the portico and the dome.
    return {'o': OUTLINE, 'p': p, 'v': 0, 'g': mark}
