"""Kovalenko Art Museum, Krasnaya 13, Krasnodar: the house of the engineer Batyrbek Shardanov, 1905, two storeys on a street
corner, with a cut corner carrying a dormer and a scaled dome. Its pinnacles and iron cresting are left out.

The outline is OpenStreetMap's; Esri's satellite picture agrees. The heights are estimates, scaled from people in one
of three Flickr photographs of the corner: corner bay about 11 m to its cornice, fronts 9.8 m, dormer 15 m, dome
about 15.9 m. The rear wing is known only from above and its height is a guess. The museum's second house,
the former State Bank at Krasnaya 15A across Sovetskaya, is not drawn: no photograph of it could be opened.
`along` runs north up Krasnaya (13 degrees); `out` runs east, to the street. The cut corner is the north-east one.
"""


def draw(h):
    s = h.site(13, 45.0176, 38.9678)
    part, box = h.part, s.box
    a0, a1, o0, o1 = -3.5, 22.6, -10.9, 10.7
    t, cut = 6.6, 3.6                    # the corner bay: its side, and what the corner loses

    def corner(g):
        """The corner bay's plan, grown outward by g."""
        k = cut - 0.6 * g
        return s.ring([(a1 - t, o1 - t), (a1 + g, o1 - t), (a1 + g, o1 + g - k), (a1 + g - k, o1 + g), (a1 - t, o1 + g)])

    body = [(a0, o0), (a1, o0), (a1, o1 - cut), (a1 - cut, o1), (a0, o1)]
    p = [
        part(s.ring(body), 0, 9.2),
        part(box(a0, a1 - t, o0, o1 + 0.4), 9.2, 9.8),                 # cornices of the two fronts
        part(box(a1 - t, a1 + 0.4, o0, o1 - t), 9.2, 9.8),
        part(box(a0 + 1, a1 - 1.5, o0 + 1, o1 - 1.5), 9.8, 11, 1.2, 'hipped'),
        part(box(-3.6, 5, -25.8, o0), 0, 7.5, 1, 'gabled'),            # rear wing
        # Corner bay: two storeys and a deep cornice.
        part(corner(0.35), 0, 10.2),
        part(corner(0.9), 10.2, 11),
    ]
    q = cut / 2 - 0.1                    # middle of the cut corner, and the way it faces
    m = (a1 - q, o1 - q)

    def turned(u0, u1, v0, v1):
        """A box square to the cut corner: u along its face, v outward."""
        r = 0.70711
        return s.ring([(m[0] + r * (v - u), m[1] + r * (v + u)) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))])

    p += [
        # The dormer: posts, window head and gable; the six-sided dome behind it.
        part(turned(-1.7, 1.7, -2.4, 0), 11, 11.7),
        part(turned(-1.25, 1.25, -2.4, -0.2), 11.7, 14),
        part(turned(-1.55, 1.55, -2.4, 0), 14, 14.3),
        part(turned(-1.1, 1.1, -2.4, 0), 14.3, 14.7),
        part(turned(-0.5, 0.5, -2.4, 0), 14.7, 15.1),
    ]
    d = (a1 - t / 2 - 0.2, o1 - t / 2 - 0.2)
    p.append(part(s.circle(*d, 2.7, 6), 11, 14.4, 3, 'dome'))
    p.append(part(s.circle(*d, 1.1, 6), 13.8, 15.9, 1.1, 'dome'))

    # The end bays, one on each street.
    p.append(part(box(a0 - 0.1, a0 + 3.4, o1 - 3, o1 + 0.35), 0, 10.4))
    p.append(part(box(a1 - 3, a1 + 0.35, o0 - 0.1, o0 + 3.4), 0, 10.4))
    outline = body[:1] + [(a1, o0), (a1, o1 - cut), (a1 - cut, o1), (a0, o1)]
    outline = [(5, o0)] + outline[1:] + [(-3.6, -25.8), (5, -25.8)]
    # The corner with its dormer and dome.
    mark = ['.....#.....',
            '....###....',
            '....#.#....',
            '...#####...',
            '..#######..',
            '####.#.####',
            '#.##.#.##.#',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#']
    return {'o': [s.ring(outline)], 'p': p, 'v': 238, 'g': mark}
