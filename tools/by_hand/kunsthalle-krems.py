"""Kunsthalle Krems: the former tobacco factory of 1852, two long two-storey wings under low hipped roofs meeting at the corner
of Museumsplatz, turned into an exhibition house by Adolf Krischanitz (competition 1992, opened 1995; castyourart.com). His
hall and a glass-roofed middle fill the angle behind them; a flat glass pavilion stands before the front.

Measured: the plan, from OpenStreetMap, which agrees with Austria's open aerial and its shaded surface model (basemap.at);
these also give the ridges, the glass roof and the step between it and the hall.
Seen in photographs: the square and street fronts from the corner, the front with its pavilion, an old view of the whole front.
Measured in Austria's open 1 m lidar (BEV 2023), above the square: eaves 11 m, ridges 14.8, the hall 11.6, its north end and the glass
roof 9.6. No photograph shows the back.
Left out: the inscribed concrete pillar in front, dormers, roof lights, the yard sheds. The Landesgalerie across the street
and the university buildings are other houses.

`along` runs south-east, square to the front on Museumsplatz (bearing 129.3); `out` runs south-west with that front.
"""


def draw(h):
    s = h.site(129.3, 48.4046, 15.5875)
    b, part = s.box, h.part
    p = [part(b(-21.1, -4.9, -19.3, 38.9), 0, 14.8, 3.8, 'hipped'),       # the wing on the square
         part(b(-50.2, -4.9, 22.8, 38.9), 0, 14.8, 3.8, 'hipped'),        # the wing on Steiner Landstrasse
         part(b(-42.4, -21.0, -3.2, 1.7), 0, 9.6),                       # the hall round the glass roof
         part(b(-42.4, -34.9, 1.7, 22.9), 0, 11.6),
         part(b(-34.9, -21.0, 1.7, 22.9), 0, 9.6),                        # the glass-roofed middle
         part(b(-4.9, -0.3, 12.2, 28.9), 0, 4.0)]                         # the pavilion
    outline = s.ring([(-4.9, 38.9), (-50.2, 38.8), (-50.2, 22.8), (-42.4, 22.8), (-42.4, -3.2), (-21.1, -3.2), (-21.1, -19.3), (-4.9, -19.3),
                      (-4.9, 12.2), (-0.3, 12.2), (-0.3, 28.9), (-4.9, 28.9)])
    # Its mark: the long front with its two rows of windows under the low roof, the dark pavilion before it.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#######.#',
            '#.#######.#',
            '###########']
    # From the south-south-east, across the roundabout: the corner, the front on the square to the right.
    return {'o': [outline], 'p': p, 'v': 335, 'g': mark}
