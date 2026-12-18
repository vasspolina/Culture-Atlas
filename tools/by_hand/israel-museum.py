"""Israel Museum, Givat Ram, Jerusalem (Alfred Mansfeld and Dora Gad, 1965; renewal by Efrat-Kowalsky Architects and
James Carpenter Design Associates, 2010).

The museum's main building: a cluster of square limestone pavilions on a hilltop, each with a flat concrete roof that
seems to float over a band of clerestory windows, many with a raised square lantern in the middle. Carpenter's
underground Route of Passage and the entrance pavilions by the car park to the north are left out; so are the Shrine of
the Book and the art garden to the west.

Sources: the aerial photograph from the south in the museum's Wikipedia article ("Israel_museum.JPG", the Knesset
behind), the view from the upper plaza with the Kapoor sculpture and the Springer auditorium ("Israel_museum_exterior.jpg"),
Esri World Imagery at zoom 19 for the plan of every block, and OpenStreetMap's outline of the building (way 136009895),
used as `o`. Published: the 20-acre campus and the modular pavilion plan (Architectural Record). Estimated from the
photographs: every height (pavilions 11 to 13 m with lanterns to about 16 m; the tall wing with the gridded skylight
roofs at the south-west corner, whose blank south wall faces the road, about 18 to 21 m; the auditorium block about
16 m), and the block sizes, traced from the imagery to within a few metres. The ground falls away to the north and to
the road on the south; heights are from the building's own foot.

`along` runs north, `out` runs east, both in metres from the record's pin, which stands in the art garden about 30 m
west of the building; the museum's Wikipedia coordinates (31.7725, 35.2042) fall inside it.
"""


def draw(h):
    s = h.site(0, 31.771888, 35.203387)
    part = h.part
    p = []

    def box(e0, e1, n0, n1):
        return s.box(n0, n1, e0, e1)

    def pavilion(e0, e1, n0, n1, top, lantern=3.2):
        # The body to the roof slab, and a raised square lantern over the middle, inset by a quarter of the width.
        p.append(part(box(e0, e1, n0, n1), 0, top))
        if lantern:
            ie, inn = (e1 - e0) * 0.25, (n1 - n0) * 0.25
            p.append(part(box(e0 + ie, e1 - ie, n0 + inn, n1 - inn), top, top + lantern))

    # The south: the galleries on the hilltop. A low podium under everything, filling the courts between pavilions.
    p.append(part(box(28, 117, -112, -5), 0, 6.0))
    # The south-west wing with the gridded skylight roofs: a front block with a blank wall to the road, a higher block
    # behind it, and a third running north beside the dark roof at the west edge.
    p.append(part(box(-4, 30, -122, -100), 0, 18.0))
    p.append(part(box(-4, 36, -100, -58), 0, 20.5))
    p.append(part(box(0, 13, -79, -36), 0, 14.0))
    p.append(part(box(13, 50, -58, -40), 0, 17.0))
    # The low slab at the south-west corner and the stepped block in front of the wing.
    p.append(part(box(-10, 20, -138, -122), 0, 7.0))
    p.append(part(box(29, 47, -130, -114), 0, 9.0))
    # The louvred block and the box beside it on the south front.
    p.append(part(box(36, 70, -100, -84), 0, 16.0))
    p.append(part(box(47, 72, -114, -100), 0, 14.0))
    # The pavilions with lanterns.
    pavilion(34, 59, -38, -13, 13.0, 0)        # the Springer auditorium block, flat
    pavilion(69, 95, -30, -6, 13.0)
    pavilion(52, 79, -70, -46, 13.0)
    pavilion(85, 116, -57, -33, 12.0)
    # The east side: flat blocks down to the service road, and the thin tower by its curve.
    p.append(part(box(81, 117, -91, -57), 0, 11.0))
    p.append(part(box(70, 118, -108, -91), 0, 10.0))
    p.append(part(box(105, 109, -101, -97), 0, 22.0))
    # The middle: the plaza block with the gallery entrance, at the head of the Carter Promenade.
    p.append(part(box(40, 66, 20, 46), 0, 7.0))
    p.append(part(box(64, 100, -6, 50), 0, 8.0))
    pavilion(81, 98, 39, 50, 11.0, 0)
    pavilion(90, 105, 20, 33, 11.0, 0)
    # The northern cluster: a podium, small pavilions with lanterns, a long block on the east, a large pavilion.
    p.append(part(box(47, 100, 50, 90), 0, 8.0))
    pavilion(53, 67, 54, 67, 11.0, 2.6)
    pavilion(81, 98, 54, 69, 11.0, 2.6)
    pavilion(86, 99, 72, 83, 11.0, 2.6)
    p.append(part(box(99, 112, 50, 90), 0, 11.0))
    pavilion(46, 72, 81, 117, 12.0)
    # The north end: a low block, the taller block at its south end, and the wing to the east.
    p.append(part(box(65, 100, 117, 163), 0, 6.0))
    p.append(part(box(75, 100, 123, 146), 0, 11.0))
    p.append(part(box(94, 111, 111, 149), 0, 7.0))

    # The ground the building covers, as OpenStreetMap outlines it, in metres east and north of the pin.
    outline = [(65.2, 162.6), (65.0, 139.8), (70.7, 140.0), (70.9, 118.9), (47.3, 117.9), (47.5, 79.0), (47.7, 66.2),
               (53.1, 65.6), (53.0, 54.8), (66.8, 54.6), (66.2, 45.5), (40.9, 46.0), (42.7, 19.8), (66.5, 20.0),
               (66.5, 24.5), (82.8, 24.7), (83.1, -9.0), (64.5, -9.1), (64.5, -14.2), (30.3, -14.5), (30.5, -31.5),
               (5.8, -31.7), (6.5, -101.4), (-12.6, -101.5), (-12.3, -136.3), (9.3, -136.1), (9.2, -120.2),
               (27.2, -120.0), (27.2, -127.1), (63.3, -126.8), (63.2, -112.4), (104.8, -112.0), (104.7, -100.6),
               (117.8, -100.5), (116.1, 89.4), (72.2, 89.2), (72.4, 111.3), (94.3, 111.5), (94.7, 117.1),
               (111.0, 118.0), (110.5, 148.7), (99.2, 149.2), (99.3, 157.0), (82.8, 157.8), (81.9, 163.4)]
    o = [s.at(n, e) for e, n in outline]
    # Its mark: a pavilion with its floating roof and raised lantern, lower pavilions to either side.
    mark = ['...#####...',
            '....#.#....',
            '.#########.',
            '..#######..',
            '##.#####.##',
            '###########',
            '###########']
    # Seen from the south, as in the aerial photograph: the camera looks north-north-east at the tall south wing.
    return {'o': [o + [o[0]]], 'p': p, 'v': 15, 'g': mark}
