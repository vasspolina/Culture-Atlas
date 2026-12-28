"""Stadtmuseum Simeonstift, Trier: the four wings of the canons' house begun after 1035 beside the Porta Nigra, saved in the early 20th
century by Friedrich Kutzbach, the city's museum since after the war; the pale annex on the line of the town wall is by Dieter and Lukas
Baumewerd, 2007 (museum-trier.de).

The tall stone wing on the north has a very steep slate roof with hipped ends, and a glazed walk along its foot in the court. Lower
wings close the court on the west (with the arched gateway), south and east; the east wing is lower still where it nears
the Porta Nigra. The annex is a long plain bar under a low roof, running west from the north wing.

Measured: outlines, eaves and ridges (Germany's open building model; OpenStreetMap agrees): north wing 11.2 and 19.8 m, annex 12.8 and
15.1, west wing 10.2 and 12.3, south and east wings 9.7 and 11.8. Seen in photographs: the west square, the north wing and the east
wing from the court. The model spreads the north roof over the glazed walk; it is drawn over the stone walls only, as photographed.
Estimated: the glazed walk 5.0, scaled on a photograph, and the small link beyond the north wing, 9.0. Known only from the
aerial: the north side and the south wing. The gateway and the arcade of the east wing are drawn closed; the last piece of the link,
at the Porta Nigra's wall, is left out.

`along` runs east-south-east (bearing 117.3) with the north wing towards the Porta Nigra, `out` runs south-south-west, into the court.
"""


def draw(h):
    B = 117.3
    s = h.site(B, 49.7597, 6.64333)
    b, r, part = s.box, s.ring, h.part

    def lean(pts, low, top, fall):
        """A slope from `low` up to `top`; fall 0 = along, 90 = out."""
        q = part(r(pts), low, top, round(top - low, 2), 'skillion')
        q[5] = round((B + fall) % 360, 1)
        return q

    west = [(-29.1, -16.9), (-17.2, -16.9), (-19.1, 16.9), (-19.4, 22.3), (-31.4, 22.4)]
    p = [part(b(-20.9, 17.2, -26.3, -16.9), 0, 11.2),                                                  # north wing
         lean([(-20.9, -26.3), (17.2, -26.3), (14.0, -21.6), (-16.8, -21.6)], 11.2, 19.8, 270),
         lean([(-20.9, -16.9), (17.2, -16.9), (14.0, -21.6), (-16.8, -21.6)], 11.2, 19.8, 90),
         lean([(-20.9, -26.3), (-20.9, -16.9), (-16.8, -21.6)], 11.2, 19.8, 180),
         lean([(17.2, -26.3), (17.2, -16.9), (14.0, -21.6)], 11.2, 19.8, 0),
         part(b(-17.2, 16.8, -16.9, -13.0), 0, 5.0),                                                   # the glazed walk
         part(b(17.2, 22.3, -22.6, -16.9), 0, 9.0),                                                    # link to the Porta Nigra
         part(b(13.3, 17.5, -29.0, -26.3), 0, 9.8),                                                    # stub on the north side
         lean([(13.3, -29.0), (17.5, -29.0), (17.5, -26.3), (13.3, -26.3)], 9.8, 11.2, 270),
         part(b(-67.7, -20.9, -25.7, -16.9), 0, 12.8),                                                 # the annex
         lean([(-67.7, -25.7), (-20.9, -25.7), (-20.9, -21.3), (-67.7, -21.3)], 12.8, 15.1, 270),
         lean([(-67.7, -21.3), (-20.9, -21.3), (-20.9, -16.9), (-67.7, -16.9)], 12.8, 15.1, 90),
         part(r(west), 0, 10.2),                                                                        # west wing
         lean([(-29.1, -16.9), (-23.0, -16.9), (-25.4, 22.3), (-31.4, 22.4)], 10.2, 12.3, 183.5),
         lean([(-23.0, -16.9), (-17.2, -16.9), (-19.1, 16.9), (-19.4, 22.3), (-25.4, 22.3)], 10.2, 12.3, 3.5),
         part(r([(-19.1, 16.9), (15.5, 16.9), (16.4, -2.4), (21.7, -2.2), (20.6, 22.2), (-19.4, 22.3)]), 0, 9.7),   # south, east wings
         lean([(-22.0, 16.9), (15.5, 16.9), (18.1, 19.5), (-22.0, 19.5)], 9.7, 11.8, 270),
         lean([(-22.0, 19.5), (18.1, 19.5), (20.6, 22.2), (-22.0, 22.3)], 9.7, 11.8, 90),
         lean([(16.4, -2.4), (18.6, .1), (18.1, 19.5), (15.5, 16.9)], 9.7, 11.8, 182),
         lean([(18.6, .1), (21.7, -2.2), (20.6, 22.2), (18.1, 19.5)], 9.7, 11.8, 2),
         lean([(16.4, -2.4), (21.7, -2.2), (18.6, .1)], 9.7, 11.8, 272),
         part(r([(16.8, -16.9), (22.1, -16.9), (21.7, -2.2), (16.4, -2.4)]), 0, 8.9),                 # east wing, lower part
         lean([(16.8, -16.9), (19.5, -16.9), (19.0, -2.3), (16.4, -2.4)], 8.9, 10.0, 182),
         lean([(19.5, -16.9), (22.1, -16.9), (21.7, -2.2), (19.0, -2.3)], 8.9, 10.0, 2)]
    o = [r([(-67.7, -25.7), (-20.9, -25.7), (-20.9, -26.3), (13.3, -26.3), (13.3, -29.0), (17.5, -29.0), (17.5, -22.6), (22.3, -22.6),
            (22.1, -16.9), (20.6, 22.2), (-31.4, 22.4), (-29.1, -16.9), (-67.7, -16.9)]),
         r([(-17.4, -13.0), (16.6, -13.0), (15.5, 16.9), (-19.1, 16.9)])]
    # Its mark: from the square, the plain annex with its slit windows, the steep roof behind, the west wing with its arch.
    mark = ['....##.....',
            '####..#....',
            '#####.#####',
            '#.#.#######',
            '#.#.##.#.#.',
            '#.#.#######',
            '#######...#',
            '#####.#...#',
            '#######...#',
            '#.#.#.#...#',
            '#.#.###...#']
    # From the Simeonstiftplatz on the west: annex on the left, west wing with the entrance ahead.
    return {'o': o, 'p': p, 'v': 80, 'g': mark}
