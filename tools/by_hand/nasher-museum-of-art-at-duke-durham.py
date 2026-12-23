"""Nasher Museum of Art, Duke University, 2001 Campus Drive, Durham (Rafael Viñoly Architects, opened 2 October 2005).

Five closed, stone-clad rectangular pavilions stand in a loose ring around an irregular pentagonal great hall, which a
folded glass-and-steel roof covers. Sources: the museum's page about the building (65,000 sq ft; the glass roof is
13,000 sq ft and rises to 45 ft, 13.7 m, above the great hall), Viñoly's project page (five rectangular volumes in a
loose radial pattern around a glazed central court that is the entrance), two Wikimedia Commons photographs
("NasherMuseum.jpg", the café between the south and west pavilions seen from the lawn; "2008-07-24 Nasher Museum of
Art.jpg", the loading dock and terrace between the south and east pavilions), Esri World Imagery of the roofs, and
OpenStreetMap way 30424777 (the outline, used as it is, and the entrance nodes on its east side).

Published: the 13.7 m peak of the glass roof. Estimated: the pavilions' heights (from the photographs and the
roofs' shadows: the two-storey south pavilion with its band of office windows 12.5 m, the three gallery pavilions 11.5
to 12 m, the low west pavilion 9.5 m), how far each pavilion runs in under the glass (from the imagery: the outer
corners are the mapped ones), the hall's glazed walls at 8 m, and the glass roof drawn as one five-sided pyramid whose
ridges meet near the middle of the hall, where the imagery shows its folds converging.

The frame is set at the pin with bearing 0, so `along` is metres north of the pin and `out` metres east; each pavilion
is laid off from its two mapped outer corners.
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def slab(a, b, depth):
        """A rectangle on the mapped outer side a-b (east, north), running `depth` metres inwards, to the side's right."""
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = (dx * dx + dy * dy) ** 0.5
        wx, wy = dy / n * depth, -dx / n * depth
        pts = [a, b, (b[0] + wx, b[1] + wy), (a[0] + wx, a[1] + wy)]
        return s.ring([(y, x) for x, y in pts])

    o = s.ring([(n, e) for e, n in [
        (-35.9, -16.2), (-37.5, -1.5), (-28.2, -0.8), (-25.9, 10.1), (-18.2, 11.6), (-28.4, 26.8), (-11.8, 37.6),
        (-3.0, 24.7), (9.9, 26.0), (15.4, 34.2), (36.8, 20.8), (30.0, 9.8), (31.2, 9.1), (33.6, 7.7), (33.1, 5.1),
        (31.3, -0.1), (52.9, -9.1), (44.9, -28.3), (29.7, -22.1), (19.7, -27.0), (12.0, -25.5), (8.1, -46.4),
        (-16.6, -42.5), (-14.3, -26.3), (-22.0, -21.6), (-22.8, -15.4)]])
    p = []
    # The great hall: glazed walls between the pavilions, over the whole ground the building covers.
    p.append(part(o, 0, 8.0))
    # The folded glass roof, drawn as a low five-sided pyramid over the hall, to the published 45 ft.
    hall = s.ring([(n, e) for e, n in [(-12.5, 1.0), (4.0, 17.0), (24.0, 2.0), (12.0, -18.0), (-11.0, -16.5)]])
    p.append(part(hall, 8.0, 13.7, 5.7, 'pyramidal'))
    # The five pavilions, each on its two mapped outer corners (clockwise round the side's right = inwards).
    p.append(part(slab((-28.4, 26.8), (-11.8, 37.6), 29.0), 0, 11.5))    # northwest gallery
    p.append(part(slab((15.4, 34.2), (36.8, 20.8), 16.0), 0, 11.5))      # northeast gallery
    p.append(part(slab((52.9, -9.1), (44.9, -28.3), 32.0), 0, 12.0))     # east gallery, over the loading dock
    p.append(part(slab((8.1, -46.4), (-16.6, -42.5), 27.0), 0, 12.5))    # south: offices, classrooms, café
    p.append(part(slab((-35.9, -16.2), (-37.5, -1.5), 24.0), 0, 9.5))    # west: auditorium
    # Seen from the entrance drive on the east, between the northeast and east pavilions: the camera looks west.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '####...####',
            '####...####',
            '####...####',
            '####...####',
            '###########']
    return {'o': [o], 'p': p, 'v': 250, 'g': mark}
