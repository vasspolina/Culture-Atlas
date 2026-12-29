"""Osthaus Museum Hagen, Museumsplatz, Hagen: the museum building of 1898-1902, a gabled front with a rounded east end and a long top-lit
hall behind it, and the angular white extension of the 1970s (ruhr-tourismus.de). It forms one group with the glass building of the Emil
Schumacher Museum, drawn in the same frame in emil-schumacher-museum.py, which starts where this one stops (along 12.6).

Measured: plan from North Rhine-Westphalia's open building model (LoD2), roof heights from the state's 0.5 m surface model (old roof
ridge 18.9 m, its raised middle 20.9 m, hall ridge 17.4 m, extension 10, 14.9 and 17 m), outlines of the roof levels from the state aerial.
Seen: the old front, its rounded end, its gabled west end, the glass forecourt, the group from the air.
Estimated: outline of the front gable, the slope of the raised roof, the steps, the cone over the rounded end, the edges between the extension's roof levels.

`along` runs south-east (bearing 134) towards the Schumacher museum, `out` runs south-west, back from the old front.
"""


def draw(h):
    s = h.site(134, 51.3560, 7.4732)
    b, r, part = s.box, s.ring, h.part

    def gable(ring, base, top, rise, d):
        q = part(ring, base, top, rise, 'gabled')
        q[5] = d
        return q
    # the old building
    p = [gable(b(-27.3, -5.6, -25, -12.8), 0, 18.9, 4.5, 224),           # front range
         part(s.circle(-5.7, -18.9, 5.8, 32), 0, 18.6, 4.3, 'cone'),     # its rounded end
         part(b(-21.3, -8.7, -26.4, -12.8), 0, 14.6), gable(b(-20.4, -9.6, -26.9, -12.8), 0, 19.0, 4.2, 134),   # middle, facing the square
         part(b(-18.4, -11.6, -27.2, -26.5), 0, 16.8), part(b(-16.8, -13.2, -27.2, -26.5), 16.8, 18.6),         # front gable
         gable(b(-24.4, -6.1, -12.8, 3), 0, 17.4, 2.7, 134)]             # top-lit hall
    # the raised metal roof over the middle, steep sides and a flat top
    p += [part(b(-21 + .36 * i, -9 - .36 * i, -24.9 + .32 * i, -13 - .26 * i), 14.6 + .9 * i, 15.5 + .9 * i) for i in range(7)]
    p += [part(b(-19.3 - .4 * i, -10.7 + .4 * i, -28.4 - .5 * i, -27.2), 0, 1.6 - .4 * i) for i in range(4)]
    # the extension
    low = [(-31.5, 11), (-28.5, 4.8), (-24.4, 3), (-6.1, 3), (-6.1, -9.6), (10.2, -9.3), (10, .4), (12.6, .4), (12.6, 23.1), (-.9, 22.9),
           (-1.7, 25.4), (-4.1, 22.8), (-31.7, 22.4)]
    p += [part(r(low), 0, 10.0),
          part(r([(-6.1, -9.6), (.5, -9.4), (5.5, -1.5), (2, 3), (-6.1, 3)]), 10.0, 11.9),
          part(r([(-6.1, -7.2), (5, 7), (1.8, 15.3), (-9.5, 15.3), (-14, 10.8), (-14, 3), (-6.1, 3)]), 10.0, 14.9),
          part(r([(-31.5, 10.8), (-28.5, 4.8), (-24.4, 3), (-14, 3), (-14, 10.8)]), 10.0, 17.0)]
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '.#########.',
            '###########',
            '####...####',
            '####...####',
            '###########',
            '#.##.#.##.#',
            '####.#.####',
            '###########']
    o = [r([(-27.3, -25), (-21.3, -25), (-21.3, -27.2), (-8.7, -27.2), (-8.7, -25), (-4.1, -24.7), (-1, -22), (.1, -18.9), (-1, -15.8),
            (-4.1, -13.1), (-6.1, -12.8)] + low[4:] + low[:3] + [(-24.4, -12.8), (-27.3, -12.8)])]
    # From the square: the old front, its rounded end on the left.
    return {'o': o, 'p': p, 'v': 246, 'g': mark}
