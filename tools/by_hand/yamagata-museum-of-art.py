"""Yamagata Museum of Art (the building of August 1985): one great gable roof, split down the middle by a glass tower with a roof of its own.

The opening date and the three storeys "in the manner of a many-storeyed farmhouse" are given by tokyoartbeat.com. Neither its height nor its
architect was found, and no measured heights are open for the city. The front, 63 m wide, and the ridge are set from the aerial of Japan's
mapping agency, allowing for its lean; OpenStreetMap draws the west end about 8 m too far out, over trees. Heights are scaled from the
front width in a square-on photograph (kamakesi.seesaa.net) and checked against a raised view
(tabi-mag.jp): eaves 5.3 m, roof at the glass 19 m, top of the glass tower 23.5 m, within about a metre and a half. The low raised roofs on the
slopes are seen in both. The wing at the back is known from the aerial only and its height is a guess. Left out: a grey flat-roofed
block behind the west side, which no photograph shows.
`along` runs east-south-east (114.9 degrees) with the front, `out` runs south-south-west, towards the square.
"""

def draw(h):
    s = h.site(114.9, 38.25592, 140.33249)
    c = -.5      # the middle of the gable
    p = []
    def half(a0, a1, o0, o1, z0, z1, base):
        """A roof falling from z0 at a0 to z1 at a1, measured from the middle, on both sides."""
        for k in (1, -1):
            q = h.part(s.box(*sorted((c + k * a0, c + k * a1)), o0, o1), base, z0, round(z0 - z1, 2), 'skillion')
            q[5] = 114.9 if k > 0 else 294.9
            p.append(q)
    # The two slopes: walls to the ground, the front storeys carried out over a recessed ground floor, the eaves over the ends.
    half(3.4, 29, -6.5, 16.8, 19, 6.5, 0)
    half(3.4, 29, 16.8, 20.6, 19, 6.5, 3.8)
    half(29, 31.6, -6.5, 20.6, 6.5, 5.3, 4.4)
    half(3.4, 31.6, 20.6, 21.4, 19, 5.3, 4.4)
    half(12.6, 25, 0, 13, 14.5, 11, 5)
    for k in (1, -1):
        p.append(h.part(s.box(*sorted((c + k * 7.6, c + k * 16)), 16.8, 20.4), 0, 3.8))
    # The glass tower and its roof.
    p.append(h.part(s.box(c - 3.4, c + 3.4, -6.5, 17.6), 0, 19))
    p.append(h.part(s.box(c - 6.6, c + 6.6, -6.5, 18.6), 18.8, 23.5, 4.7, 'gabled'))
    # The wing at the back.
    p.append(h.part(s.box(c - 5.4, c + 5.4, -23, -6.5), 0, 16, 3, 'gabled'))
    p.append(h.part(s.box(c - 10.8, c - 5.4, -22, -6.5), 0, 11))
    p.append(h.part(s.box(c + 5.4, c + 10.2, -22, -6.5), 0, 11))
    o = [(-32.1, -6.5), (-11.3, -6.5), (-11.3, -23), (9.7, -23), (9.7, -6.5), (31.1, -6.5), (31.1, 21.4), (-32.1, 21.4)]
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '....#.#....',
            '...##.##...',
            '..###.###..',
            '.####.####.',
            '#####.#####',
            '.###...###.']
    return {'o': [s.ring(o)], 'p': p, 'v': 5, 'g': mark}
