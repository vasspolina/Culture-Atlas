"""Horsens Kunstmuseum, in the park Caroline Amalielund: a white classicist pavilion of 1843, Pavillon Lunden, built for the town's
marksmen's guild and an art museum since 1984, with white galleries behind and beside it by Niels Thorup Pedersen and Poul Schwarz
Tegnestue (1992) and Poul Schwarz Tegnestue (2006) (lex.dk, the museum's site). A further block on the north-west appears on
the aerials after 2019.

The pavilion faces south: two storeys, a hipped slate roof, a pediment, and a porch of four piers carrying a balcony; two
hipped wings run back from it. A glass link leads to the galleries, whose flat roofs carry rows of ridged skylights.

Seen in photographs: the front, the south-west and west sides, the galleries from the south and, before the last extension, from
the west; the architect's site plan of 2006. Measured: the outline (OpenStreetMap), the inner division from the site plan fitted
to it, the skylights from Esri's aerial (corrected for its lean). Estimated: all heights, scaled on the front by its mapped width:
pavilion eaves 8.5 m, ridge 11.4; galleries 6 to 8.2 m; the last block is known from the aerial only.
Left out: the garden stairs and terrace walls, the pergolas, the round terrace on the west, the balcony rail, the plant on the
roof, and a low dark annex north of the pavilion that no photograph shows.

`along` runs east with the front (bearing 81.5), `out` runs south to the park.
"""


def draw(h):
    s = h.site(81.5, 55.86446, 9.86082)
    b, r, part = s.box, s.ring, h.part
    # The pavilion: main house, two wings behind, the flat piece between them, the small annex on the west.
    p = [part(b(-37.0, -18.9, 10.7, 22.7), 0, 11.4, 2.9, 'hipped'),
         part(b(-36.9, -28.4, 1.7, 17.5), 0, 9.8, 2.2, 'hipped'),
         part(b(-23.6, -16.2, 1.7, 15.0), 0, 9.6, 2.0, 'hipped'),
         part(b(-28.4, -23.6, 6.1, 10.7), 0, 6.0),
         part(b(-40.2, -34.0, 10.3, 14.9), 0, 5.2, 1.6, 'hipped')]
    # Its pediment and porch.
    m = -28.2
    for a, fall in ((m - 4.3, 261.5), (m + 4.3, 81.5)):
        q = part(b(min(a, m), max(a, m), 16.8, 22.9), 8.5, 11.0, 2.5, 'skillion')
        q[5] = fall
        p.append(q)
    p.append(part(b(m - 3.9, m + 3.9, 22.7, 25.7), 3.9, 4.5))
    p += [part(b(x - .25, x + .25, 25.0, 25.5), 0, 3.9) for x in (m - 3.6, m - 1.2, m + 1.2, m + 3.6)]
    # The glass link and the galleries.
    p += [part(b(-16.2, -10.1, 10.7, 14.7), 0, 6.3), part(b(-16.2, -10.1, 7.0, 10.7), 0, 5.0),
          part(b(-10.1, 10.7, 7.2, 14.9), 0, 6.6),
          part(r([(-3.0, 14.9), (3.6, 14.9), (3.0, 15.9), (1.7, 16.5), (.3, 16.7), (-1.1, 16.5), (-2.4, 15.9)]), 0, 6.8),    # the bowed window
          part(b(-10.1, 13.6, -7.7, 7.2), 0, 7.0),
          part(r([(-6.4, -18.7), (9.7, -18.7), (9.7, -27.6), (20.6, -27.6), (20.6, -24.7), (20.7, -22.9), (21.4, -21.6), (23.2, -20.2),
                  (25.9, -19.8), (25.9, -16.2), (23.2, -16.2), (23.2, -7.7), (-6.4, -7.7)]), 0, 6.3),
          part(b(-10.1, -6.4, -11.5, -7.7), 0, 5.5),
          part(b(-2.8, 9.7, -31.5, -18.7), 0, 8.2),
          part(r([(-10.1, -42.0), (20.6, -42.1), (20.6, -27.6), (9.7, -27.6), (9.7, -31.5), (-10.1, -31.5)]), 0, 7.4),
          part(r([(-20.6, -41.9), (-10.1, -42.0), (-10.1, -31.5), (-2.8, -31.5), (-2.8, -18.7), (-6.4, -18.7), (-6.4, -11.5), (-20.6, -11.5)]),
               0, 6.8)]
    # The ridged skylights: first along, last along, first out, how many, the roof they stand on.
    for a0, a1, o, n, z in ((-1.6, 8.6, -30.2, 5, 8.2), (10.4, 17.2, -26.9, 4, 6.3), (-5.3, 1.3, -17.9, 4, 6.3), (15.0, 21.8, -16.0, 4, 6.3),
                            (0, 12.4, -6.9, 7, 7.0)):
        p += [part(b(a0, a1, o + 2 * k, o + 2 * k + 1.8), z, z + 1.4, 1.4, 'gabled') for k in range(n)]
    o = [r([(10.7, 14.9), (10.7, 7.2), (13.6, 7.2), (13.6, -7.7), (23.2, -7.7), (23.2, -16.2), (25.9, -16.2), (25.9, -19.8), (23.2, -20.2),
            (21.4, -21.6), (20.7, -22.9), (20.6, -42.1), (-20.6, -41.9), (-20.6, -11.5), (-10.1, -11.5), (-10.1, 7.0), (-16.2, 7.0),
            (-16.2, 1.7), (-23.6, 1.7), (-23.6, 6.1), (-28.4, 6.1), (-28.4, 1.7), (-37.0, 1.7), (-37.0, 10.3), (-40.2, 10.3), (-40.2, 14.9),
            (-37.0, 14.9), (-37.0, 22.7), (-18.9, 22.7), (-18.9, 14.9)])]
    # Its mark: the pediment, the two rows of windows, the porch with its piers.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#######.#',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '###.#.#.###']
    # From the park, a little from the right: the pavilion's front and the galleries beside it.
    return {'o': o, 'p': p, 'v': 330, 'g': mark}
