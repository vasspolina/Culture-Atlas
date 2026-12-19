"""Josef Albers Museum Quadrat, Anni-Albers-Platz 1, Bottrop, in the Stadtgarten.

Four parts, all in OpenStreetMap as separate footprints, which are kept as mapped (they agree with the architects'
site plan to about a metre): the Amtsrichtervilla (1903, the local history museum since the 1960s); three equal steel
and glass cubes by Bernhard Kueppers (opened 1976), stepped diagonally from the villa; Kueppers' larger square Albers
pavilion (1981 to 1983), set apart to the north and joined to the cubes by a glass bridge; and Gigon/Guyer's two-storey
extension (with pbr; opened 19 October 2022), a box clad in black metal panels, joined to the Albers pavilion by a
short bridge, with a sawtooth roof hidden behind a brim that tips outward over the last skylight on its northeast
side, and a folded hood over the delivery door on its northwest side.
Sources: Gigon/Guyer's project page (site plan, ground-floor plan, section A-A, photographs from the pond and from the
park); stadt-bauten-ruhr.tu-dortmund.de (photographs of the cubes and the villa, Kueppers' wooden model of about 1980
and his 1979 sketch of the Albers pavilion with its raised middle hall); bigbeautifulbuildings.de (three equal cubes,
a fourth larger one). Published: the extension's 1,996 m2 floor area and the dates. Taken from section A-A, scaled by
the extension's mapped width (26.4 m): the extension 11.1 m high with its upper floor at 3.3 m, the brim 2 m out over
its top 1.7 m; the Albers pavilion 8.7 m at its rim and 10.1 m over its raised middle; the bridge 2.7 to 7.6 m.
Estimated from photographs: the cubes 6.5 m, the links 4 to 5 m, the villa 8.5 m to the eaves and 14.5 m to the ridge.
`along` runs northeast (bearing 51.5) with the grid all four parts share, from the villa towards the extension;
`out` runs southeast, from the extension towards the pond and the cubes. The pin is on the extension.
"""


def draw(h):
    s = h.site(51.5, 51.5317, 6.91826)
    part = h.part
    p = []
    # Gigon/Guyer's extension: the box, the brim tipped out over the northeast side, the hood over the delivery door.
    ext = [(-12.9, -15.4), (13.5, -15.2), (13.3, 18.0), (-13.1, 17.8)]
    p.append(part(s.ring(ext), 0, 11.1))
    p.append(part(s.box(13.4, 14.4, -15.2, 18.0), 8.6, 11.1))
    p.append(part(s.box(14.4, 15.5, -15.2, 18.0), 9.6, 11.1))
    p.append(part(s.box(-12.9, 3.6, -17.5, -15.3), 3.8, 6.4))
    # The bridge from the Albers pavilion's upper floor, open below.
    p.append(part(s.box(-21.0, -12.9, -5.3, -1.4), 2.7, 7.6))
    # Kueppers' Albers pavilion (1983): two glazed storeys round a raised middle hall lit from above.
    alb = [(-49.9, -22.4), (-21.5, -22.5), (-21.3, 5.9), (-50.0, 6.0)]
    p.append(part(s.ring(alb), 0, 8.7))
    p.append(part(s.box(-42.2, -29.3, -14.7, -1.8), 8.7, 10.1))
    # The glass bridge south to the cubes.
    p.append(part(s.box(-47.7, -44.8, 6.0, 28.9), 0, 5.0))
    # Kueppers' three cubes (1976), each 21.5 m square, stepped towards the park; under them, the mapped ground of the
    # whole group at link height (the joints, the entrance, the passage to the villa).
    group = s.ring([(-42.7, 28.7), (-42.6, 43.2), (-20.1, 42.5), (-20.0, 64.1), (-41.5, 64.1), (-41.6, 49.9),
                      (-64.0, 49.9), (-64.0, 49.4), (-72.6, 50.3), (-80.8, 50.3), (-80.7, 46.7), (-63.9, 46.9),
                      (-64.0, 35.5), (-86.4, 36.1), (-86.2, 14.7), (-65.2, 14.8), (-65.1, 29.2), (-63.9, 28.7)])
    p.append(part(group, 0, 4.0))
    for a0, o0 in ((-41.6, 42.6), (-63.9, 28.7), (-86.3, 14.7)):
        p.append(part(s.box(a0, a0 + 21.5, o0, o0 + 21.4), 0, 6.5))
    # The entrance canopy between the middle cube and the villa.
    p.append(part(s.box(-55.9, -50.4, 49.9, 57.6), 2.6, 3.4))
    # The Amtsrichtervilla: its mapped walls, a hipped roof over the main block.
    villa = [(-72.3, 55.2), (-72.3, 50.3), (-83.9, 50.3), (-83.9, 52.2), (-87.2, 52.2), (-87.1, 57.9), (-85.5, 57.9),
             (-85.4, 62.0), (-84.0, 62.0), (-84.0, 66.8), (-80.9, 66.7), (-80.9, 67.6), (-71.8, 67.8), (-71.7, 59.5),
             (-70.9, 58.3), (-70.8, 56.8), (-71.6, 56.2), (-71.5, 55.2)]
    p.append(part(s.ring(villa), 0, 8.5))
    p.append(part(s.box(-85.8, -71.8, 51.0, 67.4), 8.5, 14.5, 6.0, 'hipped'))
    o = [s.ring(ext), s.ring(alb), group, s.ring(villa), s.box(-21.0, -12.9, -5.3, -1.4), s.box(-47.7, -44.8, 6.0, 28.9)]
    # Its mark: the extension seen across the pond, the brim at its right, its few windows, the glass pavilion beside it.
    mark = ['...........',
            '...........',
            '....#######',
            '....######.',
            '....####.#.',
            '....######.',
            '##########.',
            '#.#.##.#.#.',
            '#.#.##.#.#.',
            '##########.']
    # From the pond, as in the architects' photograph: the camera looks northwest at the extension's southeast face.
    return {'o': o, 'p': p, 'v': 321.5, 'g': mark}
