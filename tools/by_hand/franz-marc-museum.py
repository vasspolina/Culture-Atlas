"""Franz Marc Museum, on a slope above Lake Kochel: the stone-clad block by Diethelm & Spillmann, Zurich (2008), joined by a glazed
link to the villa of about 1900 in which the museum opened in 1986 and which now holds its restaurant, education rooms, archive
and offices (baunetzwissen.de, bauwelt.de, artsandculture.google.com). In the park to the north stands the Blau Raum of 2023-24,
a studio and art store: two dark timber boxes with a terrace between them on one pale stone base (cube-magazin.de).

The block is three storeys of layered limestone. Two of its roof fields, set corner to corner, rise a metre above the rest, and a
large framed window juts from the north-west corner towards the lake. The villa has a plain gabled roof with wide eaves.

Measured: outlines (OpenStreetMap; the Blau Raum from the aerial, 3 m off its mapped place), heights and roof fields (Bavaria's
open 20 cm surface model): block 13.0 and 11.9 m above the entrance court, link 3.4, villa eaves 6.5 and ridge 10.3; Blau Raum
base 3.3 and boxes 6.9 above its yard. Estimated: the window's height (5.4 m, scaled on a photograph), the villa's
wall line under the eaves and its flat dormers' height. The ground really rises about 4 m behind the block and the Blau Raum.
Left out: the villa's balconies and terrace, the entrance fins, the rail and awning on the Blau Raum's terrace, all plant.

`along` runs east-north-east (bearing 63.2) from the villa to the block, `out` runs south-south-east, away from the approach.
"""


def draw(h):
    s = h.site(63.2, 47.650582, 11.36523)
    b, r, part = s.box, s.ring, h.part
    p = [part(r([(-6.6, -16.1), (8.7, -16.1), (8.8, 8.4), (-6.5, 8.4)]), 0, 11.9),      # the block
         part(b(-3.7, 8.7, -16.1, -4.9), 11.9, 13.0),                                   # its two higher roof fields
         part(b(-6.5, 4.8, -4.2, 8.4), 11.9, 13.0),
         part(b(-7.9, -6.6, -16.1, -10.1), 6.5, 11.9),                                  # the corner window
         part(b(-18.2, -6.5, 2.1, 8.4), 0, 3.4),                                        # the link and the canopy along the villa
         part(b(-18.2, -16.2, -2.5, 2.1), 2.9, 3.2),
         part(b(-36.4, -18.2, -4.0, 6.9), 0, 6.9),                                      # the villa
         part(b(-37.2, -17.6, -5.2, 7.9), 6.5, 10.3, 3.8, 'gabled')]
    for a0, a1 in ((-30.6, -26.4), (-24.5, -21.5)):                                     # its flat dormers
        p += [part(b(a0, a1, -3.1, -.6), 7.4, 9.2), part(b(a0, a1, 3.3, 5.8), 7.4, 9.2)]
    # The Blau Raum: base, the small box, the large box.
    t = h.site(36.8, 47.65106, 11.3656)
    p += [part(t.box(-4.2, 8.4, -11.8, 15.5), 0, 3.3),
          part(t.box(-4.2, 7.8, -11.8, -8.1), 3.3, 6.9),
          part(t.box(-3.7, 8.7, 2.0, 15.5), 3.3, 6.9)]
    o = [r([(-7.9, -16.1), (8.7, -16.1), (8.8, 8.4), (-18.2, 8.4), (-18.2, 6.9), (-36.4, 6.9), (-36.4, -4.0), (-18.2, -4.0), (-18.2, 2.1),
            (-6.5, 2.1), (-6.6, -10.1), (-7.9, -10.1)]),
         t.box(-4.2, 8.6, -11.8, 15.5)]
    # Its mark: the stone block with the big corner window, the link, the villa's gable.
    mark = ['#######....',
            '#######....',
            '#...###....',
            '#...###..#.',
            '#...###.###',
            '###########',
            '#######.#.#',
            '#####.#.###',
            '###########',
            '#######.#.#',
            '#######.###']
    # From the approach below, on the north-west: the corner window, the court and the villa.
    return {'o': o, 'p': p, 'v': 118, 'g': mark}
