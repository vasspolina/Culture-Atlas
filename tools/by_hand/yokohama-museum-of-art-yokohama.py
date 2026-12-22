"""Yokohama Museum of Art, 3-4-1 Minatomirai (Kenzo Tange Associates, 1989; renovated, reopened 2025).

From the frontal view across the Art Square of Grand Mall Park (Wikimedia Commons, "Yokohama Museum of Art 2019.jpg"),
the view from the northwest ("Yokohama Museum of Art seen from the northwest.jpg") and OpenStreetMap's outline of the
museum (way 36213480, name 横浜美術館), which this file keeps as the ground. Published: three storeys above ground, part
eight (Japanese Wikipedia), 26,829 m2 of floor. Estimated from the photographs, scaled by the 112 m front between the two
end courts: the long front block about 13 m with a 4.6 m colonnade under it; the central tower about 30 m, two solid
piers about 9 m wide either side of a recessed middle that carries a bowed glazed bay at the top; the glass pyramid on
four columns over the entrance, 13 m to the eaves and 18 m at the apex.
`along` runs with the front from the northwest end to the southeast (bearing 146.7); `out` runs back from the front,
toward the southwest; the colonnade line is at out = -25.4 and the entrance stands on along = -5.2.
"""


def draw(h):
    s = h.site(146.7, 35.457022, 139.630585)
    part = h.part
    p = []
    ca = -5.2                       # the axis of symmetry
    # OpenStreetMap's ground outline, in this frame.
    ring = [(-78.7, -34.5), (-78.7, 6.8), (-61.6, 6.8), (-61.6, 5.0), (-68.4, -1.9), (-61.6, -9.0), (-61.6, -25.4),
            (-10.9, -25.4), (-10.9, -30.9), (0.4, -30.9), (0.4, -25.3), (50.3, -25.3), (50.4, -10.7), (53.0, -9.3),
            (55.2, -7.3), (56.6, -4.4), (57.0, -1.5), (56.3, 1.6), (54.8, 4.1), (52.7, 6.2), (50.9, 7.1), (48.9, 7.6),
            (67.9, 7.6), (67.9, -34.6), (84.2, -34.6), (84.1, 24.7), (67.8, 24.7), (67.8, 20.3), (50.8, 20.2),
            (50.8, 24.7), (11.0, 24.7), (7.5, 27.6), (3.8, 29.6), (-0.6, 31.6), (-5.4, 32.1), (-10.0, 31.6),
            (-14.0, 30.1), (-17.7, 27.9), (-20.5, 24.6), (-62.3, 24.6), (-62.3, 20.1), (-78.5, 20.1), (-78.5, 24.6),
            (-94.7, 24.6), (-94.6, -34.5)]
    o = s.ring(ring)
    H = 13.0                        # the front block's parapet
    # The main block between the two end courts: the colonnade recessed at the ground, the gallery floors above it.
    p.append(part(s.box(-61.6, 50.4, -21.5, 24.6), 0, 4.6))
    p.append(part(s.box(-61.6, 50.4, -25.4, 24.6), 4.6, H))
    # The rounded back of the middle, behind the tower.
    p.append(part(s.arc(ca, 22.0, 0.1, 10.0, 0, 180, 12), 0, H - 1.0))
    # The two end wings, which run forward of the front, and the bars that close the courts at the back.
    for a0, a1 in ((-94.7, -78.7), (67.9, 84.2)):
        p.append(part(s.box(a0, a1, -34.5, 24.6), 0, H))
    p.append(part(s.box(-78.7, -61.6, 6.8, 24.6), 0, H))
    p.append(part(s.box(50.4, 67.9, 7.6, 24.7), 0, H))
    # The colonnade carried across the courts' front, as roofs on the arcade line.
    p.append(part(s.box(-78.7, -61.6, -25.4, -19.0), 4.6, H))
    p.append(part(s.box(50.4, 67.9, -25.4, -19.2), 4.6, H))
    # The tower on the axis: two solid piers, the recessed middle between them, the bowed glazed bay near the top.
    for a0, a1 in ((ca - 15.0, ca - 6.0), (ca + 6.0, ca + 15.0)):
        p.append(part(s.box(a0, a1, -16.0, 6.0), H, 30.0))
    p.append(part(s.box(ca - 6.0, ca + 6.0, -12.0, 6.0), H, 22.0))
    p.append(part(s.box(ca - 6.0, ca + 6.0, -14.0, 6.0), 22.0, 27.5))
    p.append(part(s.circle(ca, -14.0, 4.5, 16), 22.0, 27.5))
    p.append(part(s.box(ca - 6.0, ca + 6.0, -6.0, 6.0), 27.5, 29.0))
    # The step behind the tower, rising from the block to the piers' back.
    p.append(part(s.box(ca - 15.0, ca + 15.0, 6.0, 14.0), H, 20.0))
    # The entrance: four columns under the glass pyramid, stood forward of the colonnade.
    for da, do in ((-5.2, -30.0), (5.2, -30.0), (-5.2, -21.0), (5.2, -21.0)):
        p.append(part(s.box(ca + da - 0.9, ca + da + 0.9, do - 0.9, do + 0.9), 0, 13.0))
    p.append(part(s.box(ca - 6.5, ca + 6.5, -31.3, -19.7), 13.0, 18.0, 4.5, 'pyramidal'))
    # Its mark: the long low front, the tower with its notched top, the pyramid on the axis.
    mark = ['...##.##...',
            '...#####...',
            '...##.##...',
            '...#####...',
            '....###....',
            '###########',
            '###########',
            '#.#.#.#.#.#']
    # The famous front faces northeast over the Art Square: the camera looks southwest.
    return {'o': [o], 'p': p, 'v': 236.7, 'g': mark}
