"""Pavilion Arts Centre, St John's Road, Buxton: the theatre of 1889 (listed as the Paxton Suite) beside the gardens.

OpenStreetMap maps it inside one outline with the whole Pavilion Gardens range (way 117880918), so the theatre's own
block is taken from the Environment Agency 1 m lidar, and checked on the aerial and on photographs of the street front.
Measured from the pavement of St John's Road: eaves about 7 m, ridge 13.7 m, the two shaped gables 11.8 m. Estimated:
the steps of the gables' outline. The ground is about 2 m lower on the garden side, which the drawing leaves out.
The flat-roofed block at the west end, 7.9 m, holds the door signed Pavilion Arts Centre (and Pavilion Gardens).
Left out: the rest of the Pavilion Gardens range, which touches it on both sides; the finials and door canopy.
`along` runs east-north-east with the street front, `out` runs south-south-east, towards the gardens.
"""


def draw(h):
    s, p = h.site(67, 53.258255, -1.917965), h.part
    west = [(-39, -6.5), (-16.8, -6.5), (-16.8, 9), (-23, 9), (-23, 7), (-29, 7), (-29, -1), (-36.5, -1)]
    parts = [p(s.box(-16.8, 20.5, -6.5, 9.5), 0, 13.7, 6.7, 'hipped'),
             p(s.box(-16.8, 20.5, -7.2, -6.4), 0, 7.6),                  # street wall
             p(s.ring(west), 0, 7.9),                                    # entrance block
             p(s.box(-36.5, -29, -1, 5), 0, 4.6)]                        # lower roof behind it
    for a in (-12.2, 14.4):                                             # its two shaped gables
        for w, z0, z1 in ((2.9, 0, 8.3), (2.3, 8.3, 8.9), (1.8, 8.9, 9.6), (1.4, 9.6, 10.9), (1.0, 10.9, 11.4), (0.6, 11.4, 11.8)):
            parts.append(p(s.box(a - w, a + w, -7.5, -6.4), z0, z1))
    return {'o': [s.ring([(-39, -6.5), (-16.8, -6.5), (-16.8, -7.5), (20.5, -7.5), (20.5, 9.5), (-16.8, 9.5), (-23, 9), (-23, 7), (-29, 5), (-36.5, 5), (-36.5, -1)])], 'p': parts, 'v': 130,
            'g': ['.#.......#.',
                  '###.....###',
                  '###########',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########']}
