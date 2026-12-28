"""Fox Theatre, 527 North Grand Boulevard, St. Louis ("the Fabulous Fox").

A narrow pale front with a scrolled crest and a marquee between two low shop wings; behind it the lobby block, the
great hipped roof of the auditorium with its flat top, and the stage house on the west.

Measured, from the USGS laser scan of 2017 (USGS_LPC_MO_StLouis_2017_LAS_2018), in metres above the pavement of Grand
Boulevard: every wall line (within about 0.5 m) and every height: front block parapet 24.5, front parapet 25.8, lobby block
30.2, auditorium eaves 28 and top 34.9, stage house 28, side block 24.2, wings 9.7 with a sloped front roof to 11.4, marquee
5.2. The front was checked on a straight-on photograph (its cornice comes to 24.9). From that photograph: the crest (28.9)
and the underside of the marquee (3.5).
OpenStreetMap (way 202419428) gives the outline about 1 m off in places; its height of 35 m agrees with the scan.
Left out: the upright FOX sign, the statues, the relief, the chimney, tanks and machines, the thin awnings of the shops.
Seen: front and south side in photographs, the rest from the air and in the scan.

`along` runs east-south-east to Grand Boulevard (bearing 120), `out` runs south-south-west.
"""


def draw(h):
    s = h.site(120, 38.63906, -90.23233)
    part, box, ring = h.part, s.box, s.ring

    def slope(pts, top, roof, down):
        return [[ring(pts)], 0, top, roof, 'skillion', down, 1]

    p = [
        # The auditorium: a hipped roof with a flat top; its east slope runs lower than the other three.
        part(box(-23.8, 3, -21.7, 8.5), 0, 34.9),
        slope([(-35, -34), (-23.8, -21.7), (-23.8, 8.5), (-35, 20)], 34.9, 6.8, 300),
        slope([(-35, -34), (12.2, -34), (3, -21.7), (-23.8, -21.7)], 34.9, 6.8, 30),
        slope([(-35, 20), (-23.8, 8.5), (3, 8.5), (12.2, 20)], 34.9, 6.8, 210),
        slope([(3, -21.7), (12.2, -34), (17, -34), (17, 20), (12.2, 20), (3, 8.5)], 34.9, 10.6, 120),
        part(ring([(17, -34), (18, -34), (18, -30), (21.8, -24.5), (21.8, -22.5), (17, -22.5)]), 0, 24.2),
        part(box(17, 18.8, 3.7, 20), 0, 24.2),
        # The stage house and its two roof rooms.
        part(ring([(-52.5, -24.8), (-47, -24.8), (-47, -33.7), (-35, -33.7), (-35, 17.3), (-52.5, 17.3)]), 0, 28),
        part(box(-41, -35, -33.7, -24), 28, 30.5),
        part(box(-44.3, -36.5, -11.5, .3), 28, 30.2),
        # The lobby block, the side block south of it, the front block.
        part(box(13.6, 33, -22.6, 3.7), 0, 30.2),
        part(ring([(18.8, 3.7), (30.5, 3.7), (29, 8), (24.5, 9.5), (20.5, 10.2), (18.8, 10.2)]), 0, 24.2),
        part(box(33, 48.4, -17.7, 3.3), 0, 24.5),
        # The front parapet and its scrolled crest, in steps.
        part(box(47.4, 48.4, -17.7, 3.3), 24.5, 25.8),
        part(box(47.4, 48.4, -11.4, -3), 25.8, 27.2),
        part(box(47.4, 48.4, -9.4, -5), 27.2, 28.9),
        # The shop wings, each with a sloped roof along the street.
        part(box(33, 45, -23.8, -17.7), 0, 9.7),
        slope([(45, -23.8), (48.4, -23.8), (48.4, -17.7), (45, -17.7)], 11.2, 1.1, 120),
        part(ring([(18.8, 10.2), (20.5, 10.2), (24.5, 9.5), (29, 8), (30.5, 3.7), (33, 3.3), (45, 3.3), (45, 19.9), (18.8, 19.9)]), 0, 9.7),
        slope([(45, 3.3), (48.4, 3.3), (48.4, 19.9), (45, 19.9)], 11.4, 1.3, 120),
        # The marquee.
        part(box(48.4, 51.8, -17.9, 3.5), 3.5, 5.2),
    ]
    outline = ring([(-52.5, -24.8), (-47, -24.8), (-47, -33.7), (-35, -33.7), (-35, -34), (18, -34), (18, -30), (21.8, -24.5),
                    (21.8, -22.6), (33, -22.6), (33, -23.8), (48.4, -23.8), (48.4, 19.9), (18.8, 19.9), (18.8, 20), (-35, 20),
                    (-35, 17.3), (-52.5, 17.3)])
    # The front: crest, cornice, the great arched window, the marquee between the low wings.
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '..#######..',
            '..###.###..',
            '..##...##..',
            '..##...##..',
            '####...####',
            '###########',
            '#.#######.#',
            '#.#.#.#.#.#']
    return {'o': [outline], 'p': p, 'v': 325, 'g': mark}
