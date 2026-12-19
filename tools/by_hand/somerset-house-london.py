"""Somerset House, London (Sir William Chambers, 1776 to 1796; New Wing on Lancaster Place, James Pennethorne, 1851 to
1856).

The whole quadrangle round the courtyard: the Strand block on the north (the Courtauld Gallery, in the rooms built for
the Royal Academy and the learned societies), the east and west ranges, the river (south) range with its dome over the
centre, the river terrace in front of it, and Pennethorne's New Wing beyond the west range. OpenStreetMap outlines it
in two pieces (the multipolygon 'Somerset House' for the west, south and east ranges, and an unnamed way for the Strand
block and the north ranges) with one flat height; their walls are all square to one another, so the parts here are
boxes in a frame laid on them, at the mapped positions. Checked against Esri World Imagery and three Wikimedia Commons
photographs: the river front from the Victoria Embankment, the Strand front, and the courtyard looking south from the
Strand entrance.

Published: the courtyard, about 91 by 61 m (Wikipedia; the mapped walls give 90 by 64 m); the Strand front, 135 ft
(41 m, matching the mapped 41 m); the two small clock turrets over the east and west ranges. Estimated from the
photographs: the ranges stand to their balustrade at 18.5 m above the courtyard, with slate mansards behind to 22 m;
the Strand block 21 m, roof to 24 m, its central attic 25.5 m, and the green hipped roof of the Great Room behind it
to 26 m; the dome over the river range's centre, 12 m across, to 29.5 m and its lantern to 32.5 m. All heights are
from the courtyard; the Embankment lies about 9 m lower, so the river terrace stands 9.5 m (the mapping says 6 m) and
the river range, seen from the Thames, really rises that much higher than drawn.

`along` runs east-north-east, with the Strand and the river front; `out` runs south-south-east, from the Strand to the
Thames. The frame's origin is the middle of the courtyard: the courtyard lies between along = -32 and 32 and between
out = -50 (the north ranges) and 40 (the river range); the Strand front stands at out = -83.
"""


def draw(h):
    s = h.site(65, 51.511072, -0.117145)
    part = h.part
    p = []

    def wing(a0, a1, o0, o1, wall=18.5, top=22.0, shape='mansard'):
        p.append(part(s.box(a0, a1, o0, o1), 0, top, top - wall, shape))

    # The Strand block (the Courtauld Gallery), its central attic, and the Great Room's raised hipped roof.
    wing(-19.6, 21.3, -83.0, -62.8, 21.0, 24.0)
    p.append(part(s.box(-6.5, 6.5, -83.0, -79.0), 0, 25.5))
    p.append(part(s.box(-12.0, 4.0, -81.0, -67.0), 21.0, 26.0, 4.0, 'hipped'))
    # The north ranges either side of the entrance from the Strand, with a transverse court in front of them.
    wing(-60.9, -15.0, -56.2, -50.3, 18.0, 21.0, 'hipped')
    wing(-60.9, -51.3, -61.6, -56.2, 18.0, 21.0, 'hipped')
    wing(-19.1, -15.0, -62.8, -56.2, 18.0, 21.0, 'hipped')
    wing(15.4, 48.9, -64.5, -50.1)
    # The east and west ranges, each with its small clock turret over the middle.
    wing(32.2, 50.6, -39.8, 39.7)
    wing(-48.3, -32.0, -39.7, 48.5)
    wing(-61.3, -48.3, -38.6, 11.3)
    for a in (-40.0, 41.4):
        p.append(part(s.box(a - 2.2, a + 2.2, -2.2, 2.2), 18.5, 24.5))
        p.append(part(s.circle(a, 0, 1.9, 16), 24.5, 27.5, 2.0, 'dome'))
    # The river range, from the New Wing to the east range, and the dome over Seamen's Hall with its pediment in front.
    wing(-32.0, 53.0, 39.7, 57.7)
    wing(-83.8, -32.0, 48.5, 57.7)
    p.append(part(s.box(-7.0, 7.0, 36.0, 51.0), 0, 21.5, 3.0, 'gabled'))
    p.append(part(s.circle(0, 47.5, 6.5), 18.5, 23.5))
    p.append(part(s.circle(0, 47.5, 6.0), 23.5, 29.5, 6.0, 'dome'))
    p.append(part(s.circle(0, 47.5, 1.4, 16), 29.5, 32.5, 1.5, 'dome'))
    # Pennethorne's New Wing on Lancaster Place: two end pavilions forward of a recessed middle.
    wing(-85.6, -61.3, -21.0, 29.2)
    wing(-101.5, -65.4, -47.0, -21.0)
    wing(-101.0, -65.4, 29.2, 53.2)
    wing(-87.8, -83.8, 53.2, 56.3)
    # The river terrace over the arches, its top at the courtyard's level.
    p.append(part(s.ring([(-89.8, 72.6), (-90.5, 53.1), (-87.8, 53.2), (-87.8, 57.6), (49.3, 58.0),
                          (49.0, 74.5)]), 0, 9.5))

    outline = [s.ring([(-19.6, -83.0), (21.3, -83.0), (21.3, -64.5), (48.9, -64.5), (48.9, -50.1), (50.6, -50.1),
                       (50.6, 41.7), (53.0, 41.7), (53.0, 57.7), (49.0, 58.0), (49.0, 74.5), (-89.8, 72.6),
                       (-90.5, 53.2), (-101.0, 53.2), (-101.5, -47.0), (-65.4, -47.0), (-65.4, -61.6),
                       (-60.9, -61.6), (-60.9, -56.2), (-19.1, -56.2)]),
               # the courtyard with the transverse court at its north end
               s.ring([(-32.0, 39.7), (32.2, 39.7), (32.2, -39.8), (48.0, -39.8), (48.0, -50.1), (15.4, -50.1),
                       (15.4, -62.8), (-15.0, -62.8), (-15.0, -50.3), (-60.9, -50.3), (-60.9, -38.6),
                       (-32.0, -39.7)]),
               # the court behind the west range
               s.box(-65.4, -48.3, 11.3, 48.5)]
    # Its mark: the river front with the dome over its pedimented centre, above the terrace's arches.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.##.#.##.#',
            '###########']
    # From Waterloo Bridge and the Embankment: the camera looks north-north-west at the river front.
    return {'o': outline, 'p': p, 'v': 335, 'g': mark}
