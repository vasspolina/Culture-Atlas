"""WAM Museum of Contemporary Art (until 2026 the Wäinö Aaltonen Museum), Itäinen Rantakatu 38, Turku.

Matti and Irma Aaltonen, 1967; renovated and extended, reopened 31 October 2026 (wam.fi and the city's announcements). A
stepped group of flat-roofed boxes going up the rock from the river street: a low wing round a courtyard, the entrance
hall, a blank box that overhangs the terrace, two long galleries behind, a tall gallery on top, and at the south-west the
extension of 2026.

Sources: the city's project plan of 2022 (10695-2021, kaupunkisuunnittelu.turku.fi: site plan, floor plans, three
sections with levels, an axonometric), OpenStreetMap relation 14702073 (checked there in December 2026, extension
included; it fits the site plan) and Jari Lauren's photograph of the finished building from the river street (wam.fi).
Published: street +4.4, floors +3.45, +6.65, +7.85, +13.05. Scaled from the sections, good to about 0.3 m: all roofs
except the courtyard wing's, which is estimated from the photograph. Heights here are above the street; the ground at the
back is about 7 m higher. The extension's roofs come from the plan, not from a picture of it as built; the canopy that the
plan shows over the driveway behind is left out, since no picture or map confirms it.

`along` runs north-east up the river street, `out` runs away from the river, up the hill.
"""


def draw(h):
    s = h.site(55.6, 60.44505, 22.2604)
    part, box = h.part, s.box
    p = []
    # The terrace along the street, 2.2 m up.
    p.append(part(s.ring([(-37.5, -16.6), (25, -16.6), (31.6, -11), (31.6, 1.4), (-37.5, 1.4)]), 0, 2.2))
    # The low wing round the courtyard: along the river and across the north-east end.
    p.append(part(box(-7.5, 18.9, -12.3, -6.0), 0, 5.7))
    p.append(part(box(9.8, 18.9, -6.0, 1.4), 0, 5.7))
    # The entrance hall, and the lower link behind the overhanging box.
    p.append(part(box(-22.8, -7.5, -13.6, 1.4), 0, 8.9))
    p.append(part(box(-34.0, -22.8, -2.9, 6.7), 0, 8.7))
    p.append(part(box(-36.2, -34.0, -2.9, 6.7), 0, 8.7))
    # The blank box over a set-back glazed cafe.
    p.append(part(box(-34.6, -22.8, -13.7, -2.9), 0, 4.9))
    p.append(part(box(-36.2, -22.8, -15.3, -2.9), 4.9, 10.7))
    # Four rows of skylights on it.
    for a in (-33.6, -30.2, -26.8):
        for o in (-13.6, -10.9, -8.2, -5.5):
            p.append(part(box(a, a + 1.7, o, o + 1.7), 10.7, 11.1))
    # The middle gallery, and the higher one behind it.
    p.append(part(box(-22.7, 23.3, 1.4, 17.0), 0, 9.9))
    p.append(part(box(-22.7, 23.0, 17.0, 25.5), 0, 10.7))
    p.append(part(box(-22.7, -13.7, 13.6, 17.0), 0, 10.7))
    # Their long prism skylights.
    p.append(part(box(-3.0, 18.6, 4.6, 6.4), 9.9, 12.0, 2.1, 'gabled'))
    p.append(part(box(-3.0, 18.6, 21.2, 23.0), 10.7, 12.6, 1.9, 'gabled'))
    # The tall gallery that rises through both and stands out at the end.
    p.append(part(box(5.7, 23.2, 9.0, 19.6), 0, 14.6))
    p.append(part(box(23.2, 27.5, 8.7, 19.6), 3.6, 14.6))
    # The extension: a loading hall at the back, two storeys and an office floor in front of it, a stair at the corner.
    p.append(part(box(-50.1, -22.7, 25.4, 30.4), 0, 9.0))
    p.append(part(box(-52.5, -50.1, 19.8, 25.4), 0, 9.0))
    p.append(part(box(-50.1, -22.7, 6.7, 25.4), 0, 13.1))
    p.append(part(box(-52.5, -50.1, 6.7, 19.8), 0, 13.1))
    p.append(part(box(-25.6, -22.7, 1.4, 6.7), 0, 13.1))
    p.append(part(box(-33.3, -25.6, 5.0, 6.7), 0, 13.1))
    outline = [(23.0, 25.6), (-22.7, 25.5), (-22.6, 30.4), (-50.1, 30.4), (-50.0, 25.4), (-52.5, 25.3), (-52.5, 6.7),
               (-36.2, 6.7), (-36.2, -15.3), (-22.9, -15.3), (-22.9, -13.6), (-7.4, -13.6), (-7.4, -12.3), (18.9, -12.3),
               (18.9, 1.4), (23.5, 1.4), (23.5, 8.7), (27.5, 8.7), (27.5, 19.6), (23.1, 19.6)]
    mark = ['........###',
            '....#######',
            '....#######',
            '######.####',
            '######.####',
            '######.....',
            '######.####',
            '.####..#.#.',
            '###########']
    # From the river street at the south-west end, as in the photograph: the overhanging box in front.
    return {'o': [s.ring(outline)], 'p': p, 'v': 112, 'g': mark}
