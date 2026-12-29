"""The Peepul Centre, Orchardson Avenue, Belgrave, Leicester (Andrzej Blonski Architects, opened 2005): a long white building of
three joined blocks: the sports hall and theatre block at the south with a sloping roof above its walls, the entrance hall in
the middle under a tall glazed box, and an office and teaching wing at the north whose upper floors stand on slender columns.

Measured: plan and all roof levels, from the Environment Agency's open 1 m laser survey (first return), moved 0.6 m along and
1.2 m across to fit OpenStreetMap's buildings (its own outline, way 84012939, is right to within about 3 m). Heights are above
the pavement at the entrance on Orchardson Avenue (54.9 m above sea level).
From the architects' published elevations: the height of the open ground floor under the north wing (3 m) and how far its
walls stand back from the north end (5.7 m).
Estimated: how far they stand back on the west side; the number and spacing of the columns.
Seen: all sides in photographs, and the roofs from the air.
Left out: plant on the roofs, the small canopy over the south block's side door, the fence between the columns.

`along` runs north-north-east beside Orchardson Avenue (bearing 18), `out` runs towards that street, metres from h.site's point.
"""


def draw(h):
    s = h.site(18, 52.6449915, -1.1219858)
    part, box, ring = h.part, s.box, s.ring
    west = lambda a: -6.8 - (a - 16) * 3.7 / 42.8          # the north wing's long walls
    east = lambda a: 14.7 - (a + 1) * .3 / 55
    end = lambda o: 58.8 - (o + 10.5) * 4.8 / 25           # its north end
    south = [(-45.2, -14.5), (15.4, -11.8), (15.4, 9), (-2.8, 9), (-2.8, 9.8), (-48.2, 12.3)]
    n0, n1 = end(west(58)), end(east(54))
    p = [
        part(ring(south), 0, 11.6),
        [[ring([(-41.5, -9.3), (-16.5, -9.3), (-16.5, 9), (-41.5, 6.9)])], 0, 15.5, 2.3, 'skillion', 18, 0],      # sports hall
        part(box(-6, 17.3, -7, 9), 0, 14.9),                                                                      # entrance hall
        # north wing: ground floor standing back, open floor above it on columns
        part(ring([(15.4, west(16) + 1), (20, west(20) + 4.5), (51.5, west(50) + 4.5), (49, east(49)), (-1, 14.7), (-1, 9), (15.4, 9)]), 0, 3),
        part(ring([(15.4, west(15.4)), (42, west(42)), (42, east(42)), (-1, 14.7), (-1, 9), (15.4, 9)]), 3, 10),
        [[ring([(-1, 14.2), (42, east(42) - .5), (42, east(42)), (-1, 14.7)])], 10, 13.2, 2.4, 'skillion', 198, 0],                 # street wall, rising
        [[ring([(21.3, west(21.3)), (42, west(42)), (42, 1), (21.3, 1)])], 10, 14.1, 1.3, 'skillion', 198, 0],
        [[ring([(42, west(42)), (n0, -10.4), (n1, 14.4), (42, east(42))])], 3, 14, .8, 'skillion', 198, 0],                         # end block
        [[box(21.3, 32.5, 3, 7.4)], 10, 13.8, .5, 'skillion', 198, 0],                                                              # roof lanterns
        [[box(37, 42, 2.3, 8.7)], 10, 14.4, .3, 'skillion', 198, 0],
    ]
    p += [part(s.circle(a, west(a) + .5, .2, 8), 0, 3) for a in (22, 27.2, 32.4, 37.6, 42.8, 48, 53.2)]
    p += [part(s.circle(end(o) - .5, o, .2, 8), 0, 3) for o in (-9.8, -5, -.2, 4.6, 9.4, 14)]
    outline = ring([(-45.2, -14.5), (15.4, -11.8), (15.4, west(15.4)), (n0, -10.4), (n1, 14.4), (-1, 14.7), (-1, 9), (-2.8, 9), (-2.8, 9.8), (-48.2, 12.3)])
    # From Orchardson Avenue: the south block with its sloping hall roof, the glazed box over the entrance, the rising wing.
    mark = ['.###.......',
            '.####.###.#',
            '.####.#.###',
            '#####.#####',
            '#..##.#####',
            '#..##.#.#.#',
            '#####.#####',
            '#.###.#.#.#',
            '#####.#####']
    return {'o': [outline], 'p': p, 'v': 325, 'g': mark}
