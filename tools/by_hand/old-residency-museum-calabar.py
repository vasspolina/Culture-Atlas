"""Old Residency Museum, Calabar: the consul's house shipped from Britain in parts and put up in 1884, a wide upper floor of
shutters and sash windows carried on thin iron columns, with a gabled kiosk stepping forward over the front steps.

The plan is measured from the two floor plans redrawn from Walter Egerton's drawings (J. Godlewski, "Drawing from the
archives", Art & Human Open Access Journal, scale in feet): upper floor 26.5 by 17.6 m, kiosk 6.9 by 6.9 m, rear wing
10.5 by 9.5 m. It fits the cross OpenStreetMap maps (29 by 20 m with the eaves), which places it and shows the kiosk
facing west-south-west. The heights are scaled to those widths from seven photographs of the front and both front
corners (Flickr, and the article): upper floor at 3.5 m, eaves 7.2 m, kiosk gable about 9.8 m. The roof's ridge height
is estimated. No photograph of the rear was found: its wing is drawn from the plans and the satellite picture, and the
separate kitchen block behind is left out. `along` runs south-south-east with the front (153.9 degrees), `out` runs to
the front.
"""


def draw(h):
    s = h.site(153.9, 4.966952, 8.321157)
    part, box = h.part, s.box
    p = [
        # The slab, and the ground-floor rooms set back behind the columns, with the passage between.
        part(box(-14.2, 14.2, -9.6, 10.6), 0, 0.2),
        part(box(-4.6, 4.6, 10.6, 17), 0, 0.2),
        part(box(-9.4, -1.3, -17.4, 5.9), 0.2, 3.5),
        part(box(1.3, 12.2, -5, 5.9), 0.2, 3.5),
        part(box(-1.3, 1.3, -5, 1), 0.2, 3.5),
        part(box(0.9, 4.9, -17.4, -12), 0.2, 3.5),
        # The upper floor: main house, kiosk in front, wing behind.
        part(box(-13.25, 13.25, -8.8, 8.8), 3.5, 7.4),
        part(box(-3.45, 3.45, 8.8, 15.7), 3.5, 7.4),
        part(box(-5.25, 5.25, -18.3, -8.8), 3.5, 7.4),
        # The band of boarding under the windows, set slightly out.
        part(box(-13.35, 13.35, -8.9, 8.9), 3.5, 4.7),
        part(box(-3.55, 3.55, 8.9, 15.8), 3.5, 4.7),
        # The awning over the kiosk's windows.
        part(box(-3.6, 3.6, 15.8, 16.7), 6.5, 6.7),
        # Roofs: the hipped main roof with its ridge vent, the kiosk's gable, the wing's hip.
        part(box(-14.9, 14.9, -10.4, 10.4), 7.0, 10.4, 3.4, 'hipped'),
        part(box(-2.8, 2.8, -0.9, 0.9), 10, 10.9, 0.4, 'gabled'),
        part(box(-5.3, 5.3, 0, 17.2), 7.3, 9.8, 2.5, 'gabled'),
        part(box(-6.4, 6.4, -19.4, -2), 7.0, 9.4, 2.4, 'hipped'),
    ]
    # The iron columns.
    posts = [(a, 8.5) for a in (-12.9, -9.7, -6.6, -3.2, 3.2, 6.6, 9.7, 12.9)]
    posts += [(-12.9, o) for o in (4.6, 0.7, -3.2, -7.1, -8.6)] + [(12.9, -8.6), (9, -8.6), (6, -8.6)]
    posts += [(a, o) for a in (-3.2, 3.2) for o in (12, 15.4)] + [(0, 15.4)]
    p += [part(box(a - 0.1, a + 0.1, o - 0.1, o + 0.1), 0.2, 3.5) for a, o in posts]
    # The kiosk's gable over the wide hipped roof, the row of windows, the open columns below.
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    ring = s.ring([(-13.25, -8.8), (-5.25, -8.8), (-5.25, -18.3), (5.25, -18.3), (5.25, -8.8), (13.25, -8.8),
                   (13.25, 8.8), (3.45, 8.8), (3.45, 15.7), (-3.45, 15.7), (-3.45, 8.8), (-13.25, 8.8)])
    return {'o': [ring], 'p': p, 'v': 85, 'g': mark}
