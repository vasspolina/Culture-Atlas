"""Sámiid Vuorká-Dávvirat / De Samiske Samlinger (the Sámi Collections), Mari Boine geaidnu, Karasjok: the museum
building of RiddoDuottarMuseat, by Magda Eide Jessen and Vidar Corn Jessen with Iver Jåks, built 1970 to 1972.

RiddoDuottarMuseat is a foundation that runs several Sámi museums; its pin stands for its seat in Karasjok, the
Sámi Collections, the first purpose-built Sámi cultural building. The building is low. A long one-storey
administration wing clad in black-stained boards runs north-west to south-east along the slope. Behind it, a
corridor and the permanent exhibition hall lead to three board-formed concrete exhibition cubes, each deeper than
the one before, with stair passages between them. The floors step up the terrace toward the north-east, and the
black entrance block stands at the north-west end of the cubes.

Sources: OpenStreetMap way 318633158 "Sámiid Vuorká-Dávvirat / De Samiske Samlinger" (one outline, no heights). Its
stepped north-east side matches the architects' 1:350 plan, published in the UiT architecture guide (item 1061):
the 5.4 m admin bar, the 2.4 m corridor, and the three cubes about 7.3 m wide with 2.3 m stair passages. The outline
here is that way. Photographs seen, all from the same guide: the black entrance block with the concrete hall
behind it, the concrete cubes with their corner windows, and the admin wing from the south-west on its plinth.
Every height is an estimate scaled from those photographs: the admin wing at about 3.6 m, the entrance block at
4 m, the exhibition hall at 5 m, and the cubes rising from 5.5 m to 6.5 m. A new museum is planned in place of this
building (zoning work from 2025); no demolition had been reported when this file was drawn.

Frame: h.site(129.95) at the north-west corner of the admin wing's south-west face: `along` runs south-east along
that face (50.6 m), `out` runs south-west, so the wing is at out 0 to -5.8 and the cubes reach out = -29.6.
"""


def draw(h):
    s = h.site(129.95, 69.4734713, 25.5192875)
    part = h.part
    box = s.box
    p = []
    # The administration wing: one storey, black boards, flat roof, the whole length of the building.
    p.append(part(box(0.0, 50.6, -5.8, 0.0), 0, 3.6))
    # The corridor behind it, and the low strip in front of the entrance.
    p.append(part(box(2.5, 48.0, -8.2, -5.8), 0, 3.3))
    p.append(part(box(14.4, 19.3, -8.4, -8.2), 0, 3.3))
    # The black entrance block with the display case and the doors.
    p.append(part(box(14.4, 19.3, -13.7, -8.2), 0, 4.0))
    # The permanent exhibition hall behind the corridor.
    p.append(part(box(19.3, 45.8, -15.8, -8.2), 0, 5.0))
    # The three concrete exhibition cubes, stepping up the terrace, and the stair passages between them.
    p.append(part(box(19.3, 26.6, -22.5, -15.8), 0, 5.5))
    p.append(part(box(26.6, 28.9, -23.6, -15.8), 0, 4.6))
    p.append(part(box(28.9, 36.2, -26.1, -15.8), 0, 6.0))
    p.append(part(box(36.2, 38.5, -27.1, -15.8), 0, 5.0))
    p.append(part(box(38.5, 45.8, -29.6, -15.8), 0, 6.5))
    # The south-east end of the corridor, beside the last cube.
    p.append(part(box(45.8, 48.0, -8.2, -15.8), 0, 3.3))
    # The ground the building covers: OpenStreetMap way 318633158, in metres along and out.
    outline = [(0.0, 0.0), (50.6, 0.0), (50.6, -5.8), (48.0, -5.8), (48.0, -8.2), (45.8, -8.2), (45.8, -29.6),
               (38.5, -29.6), (38.5, -27.1), (36.2, -27.1), (36.2, -26.1), (28.9, -26.1), (28.9, -23.6),
               (26.6, -23.6), (26.6, -22.5), (19.3, -22.5), (19.3, -13.7), (14.4, -13.7), (14.4, -8.4), (2.5, -8.4),
               (2.5, -6.2), (0.0, -6.1)]
    # Its mark: the long low wing with the concrete cubes stepping up behind it.
    mark = ['........###',
            '....##..###',
            '....#######',
            '###########',
            '###########']
    # Seen from the south-west, across the admin wing to the cubes: the camera looks north-east.
    return {'o': [s.ring(outline)], 'p': p, 'v': 45, 'g': mark}
