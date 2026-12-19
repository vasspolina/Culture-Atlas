"""Bishop Museum, Honolulu: the Main Building of bluestone (basalt), Romanesque Revival. The first building with its
entrance tower, 1889-90 (William F. Smith); Polynesian Hall, 1894, and Hawaiian Hall, 1903 (Ripley and Dickey).

Sources: SAH Archipedia / Buildings of Hawaii (Hibbard): a three-storey entrance bay with a pyramidal copper roof,
flanked by steep hipped one- and two-storey halls, and the three-storey Polynesian and Hawaiian halls added behind and
beside them; Hawaiian Hall's ground floor 6,800 sq ft (published). Photographs seen: the HABS set HI-26 (front from the
Great Lawn, the long side of Hawaiian Hall, the west end with the tower behind the one-storey hall) and Commons views
"Bishop Museum exterior.jpg", "Bishop Museum 2016 A.jpg", "BPBishopMuseum-Hawaiianhall-frontend.JPG". The plan is
measured on aerial imagery: Hawaiian Hall 20.6 by 34.8 m, its hipped roof round a flat skylight top (which fits the
published 6,800 sq ft inside its walls); Polynesian Hall behind the one-storey hall, the same kind of roof; a
flat-roofed block of plant between it and Hawaiian Hall. OpenStreetMap's "Hawaiian Hall" outline covers the whole
complex but sits about 6 m east of where the aerial shows the walls; the model follows the aerial.
Heights are estimates scaled from the HABS front photograph against Hawaiian Hall's measured 20.6 m end: Hawaiian Hall
cornice about 13.8 m, roof top 17.5 m; the tower 13.3 m to the cornice, 17.5 m at the peak; the two-storey hall 10.3 m,
the one-storey hall 6.2 m; Polynesian Hall 13 m to the eaves.
`along` runs with the front, west-south-west to east-north-east (bearing 73); `out` runs toward the Great Lawn (south-
south-east). Origin: the north-east corner of OpenStreetMap's outline. The front of the halls is at out = 27.5,
Hawaiian Hall's end at out = 30.
"""


def draw(h):
    s = h.site(73, 21.333414, -157.870771)
    part = h.part
    box = s.box
    p = []
    # Hawaiian Hall: three storeys over a low ground storey, a hipped roof round a flat skylight top.
    p.append(part(box(-25.6, -5.0, -4.6, 30.0), 0, 17.5, 3.7, 'mansard'))
    # Its four corner dormers: a stone gable to the end and to the long side at each corner.
    for a0, a1, o0, o1 in ((-25.0, -19.5, 24.0, 29.4), (-11.1, -5.6, 24.0, 29.4), (-25.0, -19.5, -4.0, 1.4), (-11.1, -5.6, -4.0, 1.4)):
        p.append(part(box(a0 + 0.6, a1 - 0.6, o0 - 0.6, o1 + 0.6), 12.8, 17.6, 3.0, 'gabled'))   # longer out: gable to the end
        p.append(part(box(a0 - 0.6, a1 + 0.6, o0 + 0.6, o1 - 0.6), 12.8, 17.6, 3.0, 'gabled'))   # longer along: gable to the side
    # The two-storey hall between the tower and Hawaiian Hall, hipped, with a low lantern on top.
    p.append(part(box(-34.5, -25.6, 13.0, 27.5), 0, 13.3, 3.0, 'hipped'))
    p.append(part(box(-31.5, -26.5, 13.5, 22.0), 12.6, 13.8))
    # The entrance tower: three storeys, a pyramidal copper roof with a gable over the front, and the arched porch.
    p.append(part(box(-43.0, -34.5, 12.5, 24.0), 0, 17.5, 4.2, 'pyramidal'))
    p.append(part(box(-41.2, -36.3, 18.0, 24.4), 12.6, 16.6, 3.0, 'gabled'))
    p.append(part(box(-42.5, -35.0, 24.0, 27.5), 0, 6.3))
    # The one-storey hall west of the tower, a steep hipped roof, and the gabled dormer on its west end.
    p.append(part(box(-55.8, -43.0, 17.0, 27.5), 0, 10.2, 4.0, 'hipped'))
    p.append(part(box(-56.4, -51.4, 20.4, 24.1), 5.6, 9.0, 2.6, 'gabled'))
    # Polynesian Hall behind it: three storeys, a hipped roof round a flat top.
    p.append(part(box(-55.8, -36.0, -4.4, 12.5), 0, 17.0, 4.0, 'mansard'))
    # Low link between Polynesian Hall and the one-storey hall.
    p.append(part(box(-55.0, -43.0, 12.5, 17.0), 0, 5.0))
    # The flat-roofed block behind the tower and the two-storey hall, with plant on its roof.
    p.append(part(box(-36.0, -25.6, -4.4, 13.0), 0, 12.0))
    p.append(part(box(-34.5, -27.0, -3.0, 9.0), 12.0, 13.8))
    p.append(part(box(-41.5, -36.0, 8.8, 12.5), 0, 13.0))
    o = s.ring([(-56.4, -4.6), (-5.0, -4.6), (-5.0, 30.0), (-25.6, 30.0), (-25.6, 27.5), (-35.0, 27.5), (-42.5, 27.5),
                (-55.8, 27.5), (-55.8, 24.1), (-56.4, 24.1)])
    # Its mark: the front from the lawn, the low hall, the tower's pyramid over the arched porch, the two-storey hall and
    # Hawaiian Hall's end with its two dormer gables.
    mark = ['....#......',
            '...###.#..#',
            '...###.####',
            '...###.####',
            '..#########',
            '.##########',
            '###########',
            '####.######',
            '####.######']
    # Seen from the Great Lawn: the front faces south-south-east, so the camera looks north-north-west.
    return {'o': [o], 'p': p, 'v': 343, 'g': mark}
