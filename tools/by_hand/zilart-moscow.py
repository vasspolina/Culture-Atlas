"""ZILART Museum, Bulvar Bratiev Vesninykh 3, Moscow (SPeeCH: Sergei Tchoban, Igor Chlenov, Alina Garnovskaya; 2025).

From the architects' drawings and Andrey Belimov-Guschin's photographs published by Metalocus ("Interlocking trapezoidal
geometry. ZILART Museum by SPeeCH", 2026): the ground-floor plan (axes 1-5 = 50.0 m, axes A-I = 54.0 m), section 1-1
(parapet at +37.50 on both faces, roof slab about +34.6, five floors over a basement), and views of the copper-mesh
cube from the park and from the corner of Rodchenko Street, and of the glazed atrium front. OpenStreetMap's footprint
(way 1304073654, "ЗИЛАРТ", height 36) is a rectangle 50.8 by 57.7 m at the same place and turn; the model keeps its
centre and bearing and uses the published 50 by 54 m. Its main-entrance node lies on the west-northwest face, which is
the glazed atrium front (row A of the plan). Published: plan 50 x 54 m, parapet 37.5 m. Estimated from the photographs:
the top-floor loggia with its timber struts on the east-southeast face (about 27-65 % along the face, from about 26 m
to 36 m, under the copper top band) and its depth (one 7.5 m bay, as in the plan's back row); the roof level inside
the parapet (35.5 m). `along` runs up the atrium front from its south-southwest corner (bearing 20); `out` runs from
that front into the building (bearing 110), so the atrium front is at out = 1.85 and the park face at out = 55.85.
"""


def draw(h):
    s = h.site(20, 55.6969751, 37.638797)     # the south-southwest corner of the mapped footprint, on the atrium front
    part = h.part
    a0, a1 = 0.4, 50.4      # the atrium front, 50 m, centred on the mapped 50.8 m edge
    o0, o1 = 1.85, 55.85    # the depth, 54 m, centred on the mapped 57.7 m edge
    la0, la1 = 14.0, 33.0   # the loggia, along the park face
    lo = o1 - 7.5           # its back wall
    eave, top, wall = 35.5, 37.5, 0.6
    p = []
    # The cube up to the loggia's floor.
    p.append(part(s.box(a0, a1, o0, o1), 0, 26.0))
    # The top floor round the loggia: the full depth either side of it, and the part in front of its glazed back wall.
    p.append(part(s.box(a0, la0, o0, o1), 26.0, eave))
    p.append(part(s.box(la1, a1, o0, o1), 26.0, eave))
    p.append(part(s.box(la0, la1, o0, lo), 26.0, eave))
    # The parapet: the copper faces run up past the roof to 37.5 m all round.
    p.append(part(s.box(a0, a1, o0, o0 + wall), eave, top))
    p.append(part(s.box(a0, a0 + wall, o0, o1), eave, top))
    p.append(part(s.box(a1 - wall, a1, o0, o1), eave, top))
    p.append(part(s.box(a0, la0, o1 - wall, o1), eave, top))
    p.append(part(s.box(la1, a1, o1 - wall, o1), eave, top))
    # The copper band that crosses over the loggia's opening.
    p.append(part(s.box(la0, la1, o1 - wall, o1), 36.0, top))
    # Two of the timber struts that stand in the loggia's opening.
    for a in (20.0, 27.0):
        p.append(part(s.box(a, a + 0.8, o1 - 1.6, o1 - 0.8), 26.0, 36.0))
    o = s.box(a0, a1, o0, o1)
    # Its mark: the copper cube with the open loggia at the top and the slanting ribs of its grid below.
    mark = ['###########',
            '#.#.....#.#',
            '#.#.#.#.#.#',
            '#.#.....#.#',
            '###########',
            '#..#...#..#',
            '#.#...#...#',
            '###########',
            '#...#...#.#',
            '#..#...#..#',
            '###########']
    # Seen from the park, as in the photographs: the camera looks west-northwest at the face with the loggia.
    return {'o': [o], 'p': p, 'v': 280, 'g': mark}
