"""Soroe Kunstmuseum: a listed two-storey street house in yellow brick on Storgade with a half-roofed side wing behind it, and the
extension by Lundgaard & Tranberg opened in 2011 (e-architect.com, Wikipedia): a gabled wing along the back street and a lower link, walls
and roofs alike in dark brick shingles, closing the court.

Seen in photographs (lex.dk, trap.lex.dk, whichmuseum.com, e-architect.com): the square side, the back street corner, the court both
ways, the street front.
Measured: the plan, from OpenStreetMap, about 2.5 m north of Esri's aerial, as are the houses round it.
Estimated from the photographs, scaled by the mapped widths: gabled wing eaves 7.3 m and ridge 13.1, link 7.3, street house eaves 8.3
and ridge 12.6, side wing 8.3 toward the court and 12 at its blind south wall.
Left out: the two round roof lights on the link, chimneys, roof glass, the archway. The north neighbours are other houses.

`along` runs east from the back street to Storgade (bearing 104.5); `out` runs south to the square.
"""


def draw(h):
    s = h.site(104.5, 55.4327, 11.5558)
    r, b, part = s.ring, s.box, h.part
    side = part(b(-0.8, 9.6, -3.0, 4.9), 0, 12.0, 3.7, 'skillion')     # the side wing, high at the south wall, falling to the court
    side[5] = 14.5
    p = [part(b(-26.65, -14.7, -22.15, 5.0), 0, 13.1, 5.8, 'gabled'),      # the new gabled wing
         part(b(-14.7, -0.8, -2.6, 4.6), 0, 7.3),                         # the link
         side,
         part(r([(9.1, 4.9), (11.5, -18.6), (22.3, -17.6), (19.9, 4.9)]), 0, 12.6, 4.3, 'gabled')]     # the house on Storgade
    outline = r([(-26.6, 5.0), (-26.7, -22.2), (-14.7, -22.1), (-14.7, -2.6), (-0.8, -2.6), (-0.8, -3.0), (9.8, -3.0), (11.5, -18.6), (22.3, -17.6),
                 (19.9, 4.9), (-0.8, 4.9), (-0.8, 4.5), (-14.6, 4.6), (-14.6, 5.0)])
    # Its mark: the dark gable and the low link with their long windows, from the square.
    mark = ['..#........',
            '.###.......',
            '#####......',
            '###########',
            '###########',
            '###########',
            '###########',
            '##..#...#.#',
            '##..#...###']
    # From the square, a little to the west: the gable, the link, the side wing.
    return {'o': [outline], 'p': p, 'v': 35, 'g': mark}
