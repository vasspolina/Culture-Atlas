"""Mosul Cultural Museum (Mohamed Makiya, opened 1974; damaged after 2014, under restoration): a blind stone box,
its front split in the middle by a screen of slots and arches round a tall arched portal, with an open entrance court
behind the screen.

Plan: OpenStreetMap maps no building here, so the plan is measured on an aerial photograph (Esri World Imagery): the box about
36 m across the front and 44 m deep, the court, the balcony cut in each side, and the three roof bands. The front is
drawn from photographs of 1972 and 2018 and an oblique one of about 1971 that shows the south side; the long blank walls
have no other openings. Heights are estimated: 11.3 m to the parapet, read off the frontal photograph of 1972
against the measured width of the screen (11.6 m). The side balconies were closed up later; they are drawn open, as
built and as the restoration plans them. The older royal hall and the big neighbour to the west are left out.
`along` runs south-south-east down the front (bearing 164.5), `out` runs west-south-west, into the building; the front is
at out = -41.5. The origin is the record's pin, at the rear of the building.
"""


def draw(h):
    s = h.site(164.5, 36.3377594, 43.1392446)
    b, part = s.box, h.part
    F, T, R = -41.5, 11.3, 10.6      # front, parapet, roof
    p = [
        # The body: north and south of the court, then behind it, up to the side balconies.
        part(b(-10, 2.5, F, -16.7), 0, R),
        part(b(14, 26.5, F, -16.7), 0, R),
        part(b(2.5, 14, -29.5, -16.7), 0, R),
        # Behind the balconies, and the balconies' floors.
        part(b(-3.6, 20, -16.7, -9.2), 0, R),
        part(b(-10, -3.6, -16.7, -9.2), 0, 5.4),
        part(b(20, 26.5, -16.7, -9.2), 0, 5.4),
        part(b(-10, -9.7, -16.7, -9.2), 5.4, 6.4),
        part(b(26.2, 26.5, -16.7, -9.2), 5.4, 6.4),
        part(b(-10, 26.5, -9.2, 3), 0, R),
        # Parapets.
        part(b(-10, 26.5, F, F + 0.6), R, T),
        part(b(-10, -9.4, F + 0.6, -16.7), R, T),
        part(b(25.9, 26.5, F + 0.6, -16.7), R, T),
        part(b(-10, -9.4, -9.2, 3), R, T),
        part(b(25.9, 26.5, -9.2, 3), R, T),
        part(b(-9.4, 25.9, 2.4, 3), R, T),
        # The two long beams that divide the roof into three.
        part(b(0.6, 1.8, F + 0.6, 2.4), R, 11.1),
        part(b(14, 15.2, F + 0.6, 2.4), R, 11.1),
        # The podium before the front, and the arched door across the court.
        part(b(-1, 17.5, -45.5, F), 0, 0.7),
        part(b(2.5, 14, F, -29.5), 0, 0.7),
        part(b(5.6, 6.6, -30.3, -29.5), 0.7, 6.2),
        part(b(9.9, 10.9, -30.3, -29.5), 0.7, 6.2),
        part(b(5.6, 10.9, -30.3, -29.5), 6.2, 7.6),
    ]
    # The screen: lintel, sill bands, the frame of the portal.
    f0, f1 = F, F + 1.3
    p += [
        part(b(2.5, 14, f0, f1), 10.4, R),
        part(b(9.7, 14, f0, f1), 0.7, 3.0), part(b(2.5, 6.1, f0, f1), 0.7, 3.0),
        part(b(10.2, 14, f0, f1), 6.7, 7.4), part(b(2.5, 6.0, f0, f1), 6.7, 7.4),
        part(b(9.4, 10.2, f0, f1), 0.7, 10.4), part(b(6.0, 6.8, f0, f1), 0.7, 10.4),
        # Over the arch, set back, the tiled panel; then the arch's own ring, a step at a time.
        part(b(6.8, 9.4, f0 + 0.6, f1), 7.9, 10.4),
        part(b(9.0, 9.4, f0 + 0.2, f1), 0.7, 7.0), part(b(6.8, 7.2, f0 + 0.2, f1), 0.7, 7.0),
        part(b(8.7, 9.4, f0 + 0.2, f1), 7.0, 7.5), part(b(6.8, 7.5, f0 + 0.2, f1), 7.0, 7.5),
        part(b(6.8, 9.4, f0 + 0.2, f1), 7.5, 7.9),
    ]
    # Four slots above and two arched openings below, on each side.
    for a in (11.0, 12.0, 13.0, 3.3, 4.2, 5.1):
        p.append(part(b(a - 0.17, a + 0.17, f0 + 0.1, f1), 7.4, 10.4))
    for a in (12.0, 4.2):
        p.append(part(b(a - 0.35, a + 0.35, f0 + 0.1, f1), 3.0, 6.7))
    for a in (13.8, 2.7):
        p.append(part(b(a - 0.2, a + 0.2, f0 + 0.1, f1), 3.0, 10.4))
    o = b(-10, 26.5, F, 3)
    # The blank wall with the slots, the arches and the tall portal in its middle.
    mark = ['###########',
            '###########',
            '##.#####.##',
            '##.##.##.##',
            '##.#...#.##',
            '####...####',
            '##.#...#.##',
            '##.#...#.##',
            '####...####']
    return {'o': [o], 'p': p, 'v': 255, 'g': mark}
