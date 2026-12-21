"""North Pyongan Provincial Revolutionary History Museum, Sinuiju (architect and date not published).

A large block of pale stone on the north-west side of Kim Il Sung Square, behind the bronze statues of Kim Il Sung and
Kim Jong Il: a long front of plain panelled stone under a deep flat eave, with a second, higher tier set back behind it
under its own eave, the entrance a low recessed portico on the right of the front. Behind the front, ranges under low
hipped metal roofs close two courtyards, a long narrow one behind the front range and a squarer one at the back; the
back range stops short of the south-west end, leaving a notch. OpenStreetMap maps the building (relation 2900164,
name 평안북도혁명사적관, the name on the board over the doors) with the two courtyards; its outline is used here as it
stands. Esri World Imagery shows the same plan, the courtyards, the setback upper tier and the hipped back ranges,
about 7 m to the north-east of the mapped outline. Views actually seen: Koryo Tours' photograph of the front from the
square, with the statues, and the aerial view. Published: two storeys of exhibition (Koryo Tours). Everything else is
an estimate. Heights are scaled from the doors in the photograph (taken as 3 m): the lower eave about 21 m, the upper
tier about 28 m; the back ranges, seen only from above, are put lower (eave 18 m, a 2 m hipped roof), since
they do not show over the front in the photograph and the front range casts its shadow into the long courtyard. The upper
tier's extent (from 23 m to 80 m along the front, 9 m to 20 m behind it) is measured off the aerial view.
The record's pin lies on the back of the building, between the notch and the rear courtyard. The frame is set at the
south-west corner of the front: `along` runs with the front, from south-west to north-east; `out` runs forward,
towards the square, so the building lies at negative `out`.
"""


def draw(h):
    s = h.site(42.7, 40.1074275, 124.3993692)
    part = h.part
    EAVE, UPPER, BACK, RISE = 21.0, 28.0, 18.0, 2.0
    outline = [[124.3987494, 40.1080799], [124.3990871, 40.1078461], [124.3988412, 40.1076467],
               [124.3992668, 40.1073424], [124.3993692, 40.1074275], [124.3999241, 40.1078884],
               [124.4000204, 40.1079677], [124.3992766, 40.1085100], [124.3987494, 40.1080799]]
    p = [
        # The front range, the full length, up to the lower eave, and the higher tier set back on it.
        part(s.box(-12.9, 83.2, -21.2, 0), 0, EAVE),
        part(s.box(23, 80, -20, -9), EAVE, UPPER),
        # The south-west end, beside the long courtyard, out to the notch.
        part(s.box(-12.9, 5.3, -49.5, -21.2), 0, BACK + RISE, RISE, 'hipped'),
        # The range between the long courtyard and the back one.
        part(s.box(5.3, 83.2, -47.2, -30.5), 0, BACK + RISE, RISE, 'hipped'),
        # The north-east end range, from the front range to the back.
        part(s.box(65.1, 83.2, -88.0, -21.2), 0, BACK + RISE, RISE, 'hipped'),
        # The back range and the piece between the notch and the back courtyard.
        part(s.box(17.6, 65.1, -88.0, -69.4), 0, BACK + RISE, RISE, 'hipped'),
        part(s.box(17.6, 34.6, -69.4, -47.2), 0, BACK + RISE, RISE, 'hipped'),
    ]
    return {
        'o': [outline],
        'p': p,
        'v': 313,
        'g': [
            '..#########',
            '...#######.',
            '...#######.',
            '###########',
            '.#########.',
            '.#########.',
            '.#########.',
            '.#########.',
            '.######.#.#',
        ],
    }
