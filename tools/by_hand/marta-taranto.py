"""MArTA, the national archaeological museum of Taranto, Via Cavour 10: the former convent of the Alcantarine friars, built soon after 1750, whose
fronts were remade from 1903 to a design by Guglielmo Calderini (Ministry of Culture page), with its square cloister, and the taller red range
behind.

Plan: the Region of Apulia's 1:5,000 map of 2008, which agrees with OpenStreetMap's outline; roof steps from the Region's plumb aerials of 2016 and
2019. No open source gives heights. They come from how far each roof leans off its walls in the Region's slanting aerial of 2023, scaled by the stone
front (14.3 m to its cornice, from a square-on photograph and the front's 36 m width): red range 18.5, stair block 20, low ranges 11 to 12, all good
to about 1.5 m. The terrace over the cloister walk (6.5 m) is estimated and the arches under it are drawn shut. The church of San Pasquale, which joins
the west side, is not the museum's and is left out, as are plant, skylights and balconies.

`along` runs a little south of east (bearing 102.5), with the stone front; `out` runs from the red range towards the piazza.
"""


def draw(h):
    s = h.site(102.5, 40.4736, 17.2384)
    part, b = h.part, s.box
    c = 14.3
    p = [part(b(-10.0, 26.0, 19.0, 26.4), 0, c - 1.0), part(b(17.0, 26.0, -23.3, 19.0), 0, c - 1.0),          # stone front and side
         part(b(-10.0, 26.6, 19.0, 27.0), c - 1.0, c), part(b(17.0, 26.6, -23.3, 19.0), c - 1.0, c),          # their cornice
         part(b(-10.0, 26.3, 26.4, 26.8), 7.0, 7.5), part(b(26.0, 26.3, -23.3, 26.8), 7.0, 7.5),              # string course
         part(b(4.2, 11.8, 25.2, 26.6), c, 15.4),                                                            # attic over the door
         part(b(-9.6, -3.4, 25.4, 26.8), c, 15.5, 1.2, 'gabled'), part(b(19.4, 25.6, 25.4, 26.8), c, 15.5, 1.2, 'gabled'),
         part(b(19.0, 26.0, -23.3, -20.5), c, 15.6),                                                         # step where the stone front stops
         part(b(-10.0, -7.0, -8.0, 19.0), 0, 6.5), part(b(-7.0, 17.0, 15.2, 19.0), 0, 6.5),                    # terraces round the cloister
         part(b(12.8, 17.0, -8.0, 15.2), 0, 6.5), part(b(-7.0, 12.8, -8.0, -4.7), 0, 6.5),
         part(b(-10.0, 17.0, -14.5, -8.0), 0, 11.8), part(b(-26.5, -4.0, -19.2, -11.8), 0, 11.8),              # low ranges between
         part(b(-30.5, 20.8, -39.0, -29.6), 0, 18.5), part(b(-30.5, -21.0, -29.6, -18.5), 0, 18.5),            # red range
         part(b(9.0, 20.8, -29.6, -21.0), 0, 18.5), part(b(9.0, 17.0, -21.0, -14.5), 0, 15.0),
         part(b(-2.0, 9.0, -29.6, -14.5), 0, 16.5), part(b(6.5, 10.8, -32.0, -12.5), 11.8, 20.0),              # core and stair
         part(b(-11.3, -2.0, -24.6, -20.6), 0, 11.0)]
    p += [part(b(25.2, 26.0, -37.0, -25.5), 0, 3.6),                                                         # the wall that says MUSEO, round the ramp
          part(s.ring([(20.8, -37.0), (21.6, -39.2), (23.4, -40.0), (25.2, -39.2), (26.0, -37.0), (25.2, -37.0), (24.6, -38.6), (23.4, -39.2),
                       (22.2, -38.6), (21.6, -37.0)]), 0, 4.4)]
    o = [s.ring([(-30.5, -39.0), (20.8, -39.0), (20.8, -23.3), (26.0, -23.3), (26.0, 26.4), (-10.0, 26.4), (-10.0, -11.8), (-26.5, -11.8), (-26.5, -18.5),
                 (-30.5, -18.5)]),
         b(-7.0, 12.8, -4.7, 15.2)]
    mark = ['....###....',
            '###########',
            '###########',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '###########',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '###########']
    # From the piazza at the corner of Via Cavour: the stone front and side, the red range rising behind.
    return {'o': o, 'p': p, 'v': 335, 'g': mark}
