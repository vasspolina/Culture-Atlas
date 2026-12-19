"""Aga Khan Museum, 77 Wynford Drive, Toronto (Fumihiko Maki / Maki and Associates with Moriyama & Teshima, 2010-2014).

A two-storey box clad in white Brazilian granite, turned 45 degrees off north, with a glazed courtyard open to the sky
in its middle, upper walls that lean outward (the "canted box"), and on the west corner of its entrance front the
auditorium: a low wall, a prow that leans out over the corner, sloping metal panels and an octagonal lantern. Charles
Correa's Ismaili Centre stands across the garden to the west, a separate building, and is not drawn.

Sources: OpenStreetMap's footprint (way 229680078, "Aga Khan Museum"), which matches Esri World Imagery exactly and is
the outline of the roof; the aerial view for the courtyard, the octagonal lantern with its flat top, the raised glazed
block on the north side, the small sawtooth skylights along the north-east and south-east edges and the pyramid
skylight near the south corner; Wikimedia Commons photographs of the entrance front across the reflecting pools
("Aga Khan Museum 2022.jpg", "Aga Khan Museum in Toronto - Reflecting Pool.jpg"), from the west corner, the south corner
and the east corner. Published: the plan (OpenStreetMap, 57 by 84 m), two storeys, the 43 ft (13 m) courtyard glass
walls (Architectural Record) and 19.8 m to the auditorium roof (RIBA Journal). Estimated from the photographs (people
and the tile courses for scale): the parapet at 15 m, the low wall and the start of the lean at 7.5 m, the lean of about
2 m, the entrance recess 10 m high, the raised block, skylights and canopy.

`along` runs along the entrance front, which faces south-west onto the garden and pools, from the auditorium's west
corner (along = -28.6) to the south corner (28.5); `out` runs from the north-east face (out = -41) toward the garden
(the entrance front at out = 43.2).
"""

import math


def draw(h):
    s = h.site(123, 43.7253016, -79.3319921)
    part = h.part
    p = []

    def cells(a0, a1, o0, o1, holes, base, top):
        """The rectangle a0..a1 by o0..o1 less the holes (rectangles), as few boxes as a grid allows."""
        As = sorted({a0, a1} | {x for hh in holes for x in hh[:2] if a0 < x < a1})
        Os = sorted({o0, o1} | {x for hh in holes for x in hh[2:] if o0 < x < o1})
        rows = []
        for j in range(len(Os) - 1):
            om = (Os[j] + Os[j + 1]) / 2
            runs, start = [], None
            for i in range(len(As) - 1):
                am = (As[i] + As[i + 1]) / 2
                inside = any(hh[0] < am < hh[1] and hh[2] < om < hh[3] for hh in holes)
                if not inside and start is None:
                    start = As[i]
                if inside and start is not None:
                    runs.append((start, As[i])); start = None
            if start is not None:
                runs.append((start, As[-1]))
            rows.append([Os[j], Os[j + 1], runs])
        merged = []
        for r in rows:
            if merged and merged[-1][2] == r[2] and merged[-1][1] == r[0]:
                merged[-1][1] = r[1]
            else:
                merged.append(r)
        for lo, hi, runs in merged:
            for x0, x1 in runs:
                p.append(part(s.box(x0, x1, lo, hi), base, top))

    court_in = (-9.0, 5.5, -12.5, 4.5)       # the courtyard, open to the sky
    court_out = (-12.8, 9.0, -16.2, 6.1)     # with the low roof round it at the top of its glass walls
    corner = (-30.0, -7.6, 33.0, 44.0)       # the auditorium's corner of the front, drawn on its own
    recess = (4.2, 12.1, 39.5, 44.0)         # the entrance, cut into the front

    # The box: vertical to 7.5 m, then leaning out on the north-west, north-east and south-east faces in three bands to
    # the roof outline at 15 m. The entrance front stays plumb.
    for (base, top, lean, holes) in ((0, 7.5, 2.0, (court_in, corner, recess)), (7.5, 10.0, 1.4, (court_in, corner, recess)),
                                     (10.0, 12.5, 0.7, (court_in, corner)), (12.5, 15.0, 0.0, (court_out, corner))):
        cells(-28.6 + lean, 28.5 - lean, -41.0 + lean, 43.2, list(holes), base, top)

    # The auditorium's corner: the low wall, the prow leaning out over the corner, the sloping metal panels between.
    p.append(part(s.box(-26.6, -7.6, 33.0, 43.2), 0, 7.5))
    for base, top, lean in ((7.5, 10.0, 1.4), (10.0, 12.5, 0.7), (12.5, 15.0, 0.0)):
        p.append(part(s.box(-28.6 + lean, -17.5, 33.0, 43.2), base, top))
    p.append(part(s.box(-17.5, -7.6, 34.0, 40.8), 7.5, 11.2))
    p.append(part(s.box(-17.5, -7.6, 33.0, 37.0), 11.2, 13.5))

    # The lantern over the auditorium: an octagon, its sides stepping in to a flat top at 19.8 m.
    def octagon(a, o, r):
        return s.ring([(a + r * math.cos(math.radians(34.5 + 45 * i)), o + r * math.sin(math.radians(34.5 + 45 * i))) for i in range(8)])
    for r, base, top in ((9.6, 0, 16.3), (8.2, 16.3, 17.5), (6.9, 17.5, 18.7), (5.6, 18.7, 19.8)):
        p.append(part(octagon(-12.7, 24.1, r), base, top))

    # The raised glazed block on the north side, and the sawtooth skylights along the north-east and south-east edges.
    p.append(part(s.box(-14.2, 12.8, -37.0, -21.5), 15.0, 18.5))
    for a in (-12.0, -6.0, 0.0, 6.0, 11.0):
        p.append(part(s.box(a - 1.8, a + 1.8, -41.0, -37.8), 15.0, 17.3, 2.3, 'skillion'))
    for o in (-9.0, 0.3, 9.2):
        p.append(part(s.box(24.8, 28.5, o - 1.8, o + 1.8), 15.0, 17.3, 2.3, 'skillion'))
    # The pyramid skylight near the south corner and the small one beside the lantern.
    p.append(part(s.box(15.1, 24.1, 30.7, 39.7), 15.0, 17.5, 2.5, 'pyramidal'))
    p.append(part(s.circle(-2.8, 12.5, 2.6, 6), 15.0, 16.2, 1.2, 'pyramidal'))
    # The entrance canopy, a thin blade over the doors.
    p.append(part(s.box(3.4, 13.0, 43.2, 47.5), 4.0, 4.6))

    # The ground the building covers: OpenStreetMap's outline (the roof seen from above), in along/out.
    outline = [(-28.4, -41.1), (28.7, -40.8), (28.4, 15.4), (28.4, 43.3), (6.1, 43.2), (-5.5, 43.2), (-7.5, 41.0),
               (-15.4, 41.0), (-17.5, 43.2), (-28.6, 43.1), (-28.6, 40.8)]
    o = s.ring(outline)
    # Its mark: the entrance front, the lantern over the prow and low wall on the left, the doors cut in on the right.
    mark = ['...###.....',
            '..#####....',
            '###########',
            '.##########',
            '..####..###',
            '######..###',
            '######..###',
            '######..###']
    # The camera looks north-east across the pools at the entrance front.
    return {'o': [o], 'p': p, 'v': 33, 'g': mark}
