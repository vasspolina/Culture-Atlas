"""Taipei Fine Arts Museum, 181 Zhongshan North Road Section 3 (Kao Erh-pan, opened December 1983).

A white building laid out like the character for "well": long box beams cross in a grid and run out past one another,
their ends cantilevered as boxes with a glazed face. OpenStreetMap maps it as one multipolygon (relation 11736180,
"臺北市立美術館") with no heights; its outline is kept here as the ground. The grid itself is read from Esri's aerial
view (two cross bands, three long ones, the light wells between them, the tall hall to the north-north-east) and the
heights from photographs on Wikimedia Commons: "Taipei Fine Arts Museum 20150919.jpg" and "Taipei Fine Arts Museum
and China Eastern aircraft 20120628.jpg" (the plaza front: the tall hall with the cantilevered box over the entrance,
lower boxes stepping away to the south-south-west), "Taipei Fine Arts Museum South Side 20110425.jpg" (three tiers,
boxes on the top tier, the glass wing to the west) and "Taipei Fine Arts Museum East Side and Car Park.jpg".
Published: three floors above ground, a 9 m lobby ceiling (Chinese Wikipedia). Estimated from the photographs: the hall
18 m, the bands and their boxes 15 m, the ground floor 5.5 m, the underside of the entrance box 8.5 m, the glass wing
8 m. `along` runs north-north-east (bearing 14) from the south front to the entrance on the plaza; `out` runs
east-south-east, from Zhongshan North Road towards the car park. The pin stands where the two middle bands cross.
"""

# OpenStreetMap's outline, as (along, out) in metres from the pin, in the frame below.
OUTLINE = [(14.8, -32.3), (14.0, -29.4), (36.3, -29.4), (36.3, -19.7), (28.0, -19.7), (28.0, -14.6), (58.6, -14.5),
           (58.6, -10.1), (60.2, -10.1), (60.2, 20.5), (59.0, 20.5), (59.0, 24.7), (27.0, 24.7), (27.0, 31.3),
           (36.3, 31.3), (36.3, 40.0), (13.5, 40.0), (13.5, 47.2), (5.6, 47.2), (5.6, 39.5), (-16.3, 39.5),
           (-16.3, 47.0), (-23.7, 47.0), (-23.7, 39.3), (-39.0, 40.7), (-38.7, 38.7), (-47.7, 38.8), (-47.0, -3.2),
           (-33.2, -2.9), (-32.8, -19.6), (-35.6, -19.6), (-35.3, -28.3), (-33.0, -28.4), (-33.4, -36.8),
           (-49.1, -37.1), (-51.6, -15.8), (-48.8, -15.6), (-49.5, 3.1), (-60.0, 2.8), (-59.9, 0.5), (-66.2, 0.2),
           (-65.9, -7.6), (-60.8, -15.9), (-61.3, -16.2), (-60.5, -34.9), (-60.3, -37.8), (-63.8, -37.9),
           (-63.6, -42.4), (-59.9, -42.2), (-59.5, -51.7), (3.6, -45.6), (3.7, -48.9), (7.5, -48.6), (7.3, -45.2),
           (14.4, -44.7), (14.1, -39.5)]


def draw(h):
    s = h.site(14)
    part = h.part
    ground = s.ring(OUTLINE)
    p = [part(ground, 0, 5.5)]
    # The glass wing along Zhongshan North Road.
    p.append(part(s.box(-60, 10, -50, -38), 0, 8.0))
    # The hall on the plaza: 18 m, its north-north-east end a box over the recessed entrance, on two piers.
    p.append(part(s.box(12, 56, -14.6, 24.7), 0, 18.0))
    p.append(part(s.box(56, 60.2, -14.6, 24.7), 8.5, 18.0))
    p.append(part(s.box(56, 58.6, -14.6, -9), 0, 8.5))
    p.append(part(s.box(56, 60.2, 13, 24.7), 0, 8.5))
    # The grid: two cross bands and three long bands at the upper floors, light wells left open between them.
    for a0, a1 in ((-4, 5), (-35, -27)):
        p.append(part(s.box(a0, a1, -42, 41), 5.5, 15.0))
    p.append(part(s.box(-48, 13, -3, 5), 5.5, 15.0))
    p.append(part(s.box(-37, 30, -34, -25), 5.5, 15.0))
    p.append(part(s.box(-48, 27, 25, 34), 5.5, 15.0))
    # The arms beside the hall, west and east, running out to the plaza.
    p.append(part(s.box(14, 36.3, -29.4, -14.6), 0, 15.0))
    p.append(part(s.box(13.5, 36.3, 24.7, 40), 0, 15.0))
    # Cantilevered boxes at the ends of the bands, on the top tier.
    p.append(part(s.box(5.6, 13.5, 40, 47.2), 9.0, 15.0))
    p.append(part(s.box(-23.7, -16.3, 39.5, 47.0), 9.0, 15.0))
    p.append(part(s.box(-51, -48, -3, 5), 10.0, 15.0))
    p.append(part(s.box(-51, -48, 25, 34), 10.0, 15.0))
    p.append(part(s.box(-40, -37, -34, -25), 10.0, 15.0))
    p.append(part(s.box(-4, 5, -46, -42), 10.0, 15.0))
    p.append(part(s.box(-35, -27, -46, -42), 10.0, 15.0))
    p.append(part(s.box(-4, 5, 41, 44), 10.0, 15.0))
    p.append(part(s.box(-35, -27, 41, 44), 10.0, 15.0))
    p.append(part(s.box(36.3, 39.5, -29.4, -21), 10.0, 15.0))
    # Its mark: the plaza front, the hall with its entrance box, boxes stepping away to the right.
    mark = ['######.....',
            '######..##.',
            '######.####',
            '#.....#.##.',
            '#.###.#####',
            '#.###.#.#.#',
            '###########']
    # Seen from the plaza on the north-west, as in the photographs: the camera looks south-east.
    return {'o': [ground], 'p': p, 'v': 125, 'g': mark}
