"""Museum Rembrandthuis, Jodenbreestraat 4, Amsterdam: Rembrandt's house, built about 1606 and given another storey and
its front with the triangular pediment about 1627, and beside it the museum's new wing (front by Moshe Zwarts and Rein
Jansma, opened 7 May 1998). The corner house at the lock to the north-west (Jodenbreestraat 2) and the flats to the
south-east are not part of it.

Sources: the 3DBAG model (api.3dbag.nl, LoD 2.2 from the national laser survey) of the two BAG panden
0363100012182907 (the house) and 0363100012251237 (the new wing), from which the plan and all roof heights come;
OpenStreetMap way 268782575 covers the same two buildings as one outline. rembrandthuis.nl and Wikipedia for the
dates. The PDOK aerial photograph (from above: the slate roof on the street, the red-tiled wing behind it, the striped
stepped roof of the new wing) and two Flickr photographs of the street front from the north-east (four bays, three
storeys and a basement, the pediment, two chimneys on the ridge, a dormer at each end; the dark flat front
of the new wing on the left). The back was seen only from above.

Measured: the plan, eaves 13.3 m, ridge 18.1 m, chimneys 19.9 m, the back wing's ridge 15.4 m, the new wing 16.3 m on
the street rising in steps to 22.1 m at the back. The survey counts from the courtyard (0.24 m NAP); all heights here
are above the street, 1.85 m higher. Estimates: the height of the pediment, the dormers, the exact place of the chimneys.

`along` runs south-east (bearing 124.3) with the street front, from (52.36935, 4.9013); `out` runs square to it, to the
south-west, away from the street. The house lies between along -7.7 and 1.7, the new wing from 1.7 to 8.7.
"""


def draw(h):
    s = h.site(124.3, 52.36935, 4.9013)
    part = h.part
    p = []
    # The house on the street under its slate roof.
    p.append(part(s.box(-7.7, 1.7, -2.5, 4.0), 0, 13.3))
    p.append(part(s.box(-7.7, 1.7, -2.5, 4.0), 13.3, 18.1, 4.8, 'hipped'))
    # The pediment over the front (its ridge runs back from the street), a dormer on each side of it, the chimneys.
    p.append([[s.box(-6.0, 0.5, -2.7, -0.6)], 13.3, 15.4, 2.1, 'gabled', None, 1])
    p.append(part(s.box(-7.6, -6.2, -2.3, 0.0), 13.3, 15.4))
    p.append(part(s.box(0.6, 1.6, -2.3, -0.4), 13.3, 14.8))
    p.append(part(s.box(-5.8, -4.8, 0.2, 1.1), 16.5, 19.9))
    p.append(part(s.box(-1.5, -0.5, 0.2, 1.1), 16.5, 19.9))
    # The red-tiled wing behind, and the low one beside it.
    p.append(part(s.box(-7.7, -2.5, 4.0, 15.0), 0, 11.2))
    p.append(part(s.box(-7.7, -2.5, 4.0, 15.0), 11.2, 15.4, 4.2, 'gabled'))
    p.append(part(s.box(-2.5, 1.7, 4.0, 8.7), 0, 6.0))
    p.append(part(s.box(-2.5, 1.7, 4.0, 8.7), 6.0, 9.9, 3.9, 'gabled'))
    # The new wing: a flat front on the street, stepping up to the back.
    p.append(part(s.box(1.7, 8.7, -2.4, 0.4), 0, 16.3))
    p.append(part(s.box(1.7, 8.7, 0.4, 2.5), 0, 19.2))
    for i, top in enumerate((20.6, 21.0, 21.4)):
        p.append(part(s.box(1.7, 8.7, 2.5 + 1.6 * i, 4.1 + 1.6 * i), 0, top))
    p.append(part(s.box(1.7, 8.7, 7.3, 15.0), 0, 22.1))
    return {
        'o': [s.ring([(-7.7, -2.5), (8.7, -2.4), (8.7, 15.0), (1.7, 15.0), (1.7, 8.7), (-2.5, 8.7), (-2.5, 15.0), (-7.7, 15.0)])],
        'p': p,
        'v': 205,   # looking south-south-west across the Jodenbreestraat at the front
        'g': [
            '..#.....#..',
            '..#######..',
            '.####.####.',
            '###.....###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.###.#.#',
        ],
    }
