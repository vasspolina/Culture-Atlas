"""Tikhaya Studio, ulitsa Ulyanova 4B, Nizhny Novgorod: an artist-run studio founded in spring 2015 by Artem Filatov,
in two old courtyard buildings behind the street house at Ulyanova 4 (architects and dates unknown).

The record is an artist-run studio; by the organisation rule it is drawn as the buildings it occupies. A travel post
(varandej, via samokatus.ru) names two buildings in a courtyard off Ulyanova: a long yellow building of workshops and a
red one with the exhibition hall, storage (in the basement), offices and the residency. RTVI says the second building,
opened in spring 2022, stands directly across from the workshops and is faced in clinker brick; Snob puts the residency
on its third floor. The studio's address is Ulyanova 4B (Afisha, Russian Art Archive). In OpenStreetMap, way 151302772
(addr 4B, 2 levels) is the long block on the west side of the courtyard, and way 151302844 (addr 4V, 3 levels, skillion
roof) is the only three-level building facing it across the courtyard, so the workshops are drawn as 4B and the red
building as 4V. Both outlines are kept from OSM. Esri satellite imagery shows the courtyard used as parking (as Filatov
says in Snob), a long grey gabled roof on 4B and a red-brown roof on 4V. No exterior photograph was found.

Published: the storey counts (OSM levels; residency on the third floor). Estimated: every height (old floors of about
3.5 m: 4B eaves 7 m, ridge 9.5 m; its western wing 8 m; 4V 11 m to the high side of its single-pitch roof).

Frame: a site at the south-east corner of 4B, `along` running 15.5 degrees (north-north-east, with the courtyard),
`out` square to it, positive to the east-south-east (toward 4V). The camera looks north up the courtyard from its
entrance (v = 15), with the workshops on the left and the red building on the right.
"""


def draw(h):
    s = h.site(15.5, 56.3268313, 44.0089263)
    part = h.part
    # OSM way 151302772 (Ulyanova 4B), corners in the frame
    b = [(21.3, 0.0), (0.0, 0.0), (0.0, 1.4), (-10.9, 1.0), (-10.4, -7.4), (-3.0, -7.0), (-2.8, -9.4),
         (2.9, -9.2), (3.6, -15.5), (13.9, -15.4), (13.9, -10.1), (20.9, -10.1)]
    # OSM way 151302844 (Ulyanova 4V)
    v = [(11.0, 17.8), (11.6, 9.1), (26.2, 9.9), (25.8, 18.5)]
    p = []
    # Workshops (yellow, two storeys): the long bar on the courtyard, in two runs under gabled roofs.
    p.append(part(s.ring([(21.3, 0.0), (2.9, 0.0), (2.9, -9.2), (13.9, -10.1), (20.9, -10.1)]), 0, 9.5, 2.5, 'gabled'))
    p.append(part(s.ring([(2.9, 0.0), (0.0, 0.0), (0.0, 1.4), (-10.9, 1.0), (-10.4, -7.4), (-3.0, -7.0),
                          (-2.8, -9.4), (2.9, -9.2)]), 0, 9.5, 2.5, 'gabled'))
    # Its western wing, toward the university block, a little lower.
    p.append(part(s.ring([(2.9, -9.2), (3.6, -15.5), (13.9, -15.4), (13.9, -10.1)]), 0, 8.0, 1.5, 'hipped'))
    # Red clinker-brick building (three storeys over a basement): exhibition hall, storage, residency.
    p.append(part(s.ring(v), 0, 11.0, 1.5, 'skillion'))
    mark = [
        '...........',
        '.......####',
        '.......####',
        '.......#.#.',
        '..#....####',
        '.###...#.#.',
        '#####..####',
        '#.#.#..#.#.',
        '#####..####',
        '#.#.#..#.##',
        '#####..####',
    ]
    return {'o': [s.ring(b), s.ring(v)], 'p': p, 'v': 15, 'g': mark}
