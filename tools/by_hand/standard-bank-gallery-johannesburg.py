"""Standard Bank Gallery, Johannesburg: a closed, dark-painted block between Simmonds, Frederick and Harrison Streets.

Two long wings with blank walls and high parapets hold a square roof between them, and a round well is cut through the
middle of that roof, over the circular hall. The entrance is a low porch with a rounded corner on the Simmonds Street
side, under a wall whose parapet steps up in the middle.

Measured: the outline and the parts from OpenStreetMap; the round well, the raised boxes on the wings and their
parapets from Esri's aerial photograph (about 6 cm a pixel), shifted a few metres onto the outline.
Heights: 17 m for the middle, 14 m for the wings, 7 m for the low ranges are OpenStreetMap's; the photograph of the
entrance side bears out the ratio of porch to wall.
Seen in photographs: the entrance side from the corner of Frederick Street, and from Simmonds Street (Flickr).
Estimated: the depth of the well, the steps of the parapet, the details of the porch.

`along` runs from Simmonds Street to Harrison Street, to the east; `out` runs south, towards the bank's head office.
"""


def draw(h):
    s = h.site(82.2, -26.2087349, 28.0407174)
    part = h.part
    middle = s.ring([(-6.2, -9.6), (12.1, -9.5), (12.1, 6.2), (-6.2, 6.1)])
    well = s.circle(2.9, -1.8, 6.7, 32)
    p = [
        # The wings, the parapets round their roofs, the raised box on each.
        part(s.box(-12.0, -6.0, -15.8, 16.9), 0, 13.2),
        part(s.box(12.0, 17.8, -15.6, 12.0), 0, 13.2),
        part(s.box(-9.9, -6.2, -4.8, 0.6), 13.2, 17.0),
        part(s.box(12.1, 15.9, -4.7, 0.8), 13.2, 17.0),
        # The middle, with the round well cut in its roof.
        part(middle, 0, 11.0),
        [[middle, well], 11.0, 17.0, 0, '', None, 0],
        # The taller block at the Harrison Street corner, the smaller one by the porch.
        part(s.box(8.1, 16.3, 12.0, 16.9), 0, 17.0),
        part(s.box(-21.0, -12.0, 12.0, 16.9), 0, 13.2),
        # The low ranges on the north and south.
        part(s.box(-6.0, 12.0, -15.8, -9.6), 0, 7.0),
        part(s.box(-6.0, 12.0, 6.1, 12.0), 0, 7.0),
        part(s.box(-6.0, 8.1, 12.0, 16.9), 0, 7.0),
        # The parapet over the entrance, stepped up in the middle.
        part(s.box(-12.0, -11.2, -6.6, 4.0), 13.2, 15.2),
        # The porch: a shallow part, the rounded corner, the box over the door.
        part(s.box(-15.4, -12.0, -7.5, 3.4), 0, 7.0),
        part(s.circle(-15.6, -3.4, 1.9, 20), 0, 7.0),
        part(s.box(-17.8, -15.4, -3.0, -1.6), 0, 6.8),
        part(s.box(-17.8, -15.4, 2.4, 3.4), 0, 6.8),
        part(s.box(-17.8, -15.4, -1.6, 2.4), 4.8, 6.8),
    ]
    for a0, a1, o0, o1 in ((-12.0, -6.0, -15.8, 16.9), (12.0, 17.8, -15.6, 12.0), (-21.0, -12.0, 12.0, 16.9)):
        for box in ((a0, a1, o0, o0 + 0.5), (a0, a1, o1 - 0.5, o1), (a0, a0 + 0.5, o0 + 0.5, o1 - 0.5), (a1 - 0.5, a1, o0 + 0.5, o1 - 0.5)):
            p.append(part(s.box(*box), 13.2, 14.0))
    o = s.ring([(-12.0, -15.8), (17.8, -15.6), (17.8, 12.0), (16.3, 12.0), (16.3, 16.9), (-21.0, 16.9), (-21.0, 12.0), (-12.0, 12.0),
                (-12.0, 3.4), (-17.8, 3.4), (-17.8, -3.4), (-15.4, -7.5), (-12.0, -7.5)])
    # Its mark: from above, the round well in the square roof between the two wings.
    mark = ['##.......##',
            '###########',
            '####...####',
            '###.....###',
            '##.......##',
            '##.......##',
            '##.......##',
            '###.....###',
            '####...####',
            '###########',
            '##.......##']
    # From the corner of Simmonds and Frederick Streets, on the entrance side.
    return {'o': [o], 'p': p, 'v': 120, 'g': mark}
