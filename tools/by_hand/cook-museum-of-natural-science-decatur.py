"""Cook Museum of Natural Science, Decatur, Alabama: a flat-roofed two-storey block with a corner pavilion between two rounded
corners at the south-east, a lobby front beside it, and a long exhibition hall behind.

Measured: walls, roofs and parapets from the USGS open laser scan of 2020 (AL_17Co_1_2020), counted from the paving in front
(174.5 m above sea). The OpenStreetMap outline (way 480962892) lies 1.8 m west of the scan; the scan is followed.
Seen in photographs: the pavilion, both rounded corners with an open terrace between two curved bands, the lobby front, and
the canopy on the south side. Estimated: the undersides of the curved bands, the wall set back behind them, the canopy posts.
Left out: the glass canopy over the lobby door, sun louvres, roof machinery, signs, fountain and garden walls. The expansion
announced in 2025 had no start date in December 2026 and is not drawn.
`along` runs east, `out` south, both from the record's pin.
"""


def draw(h):
    s = h.site(90, 34.60511, -86.98339)
    P = h.part
    B = lambda a0, a1, o0, o1, b, t: P(s.box(a0, a1, o0, o1), b, t)
    # the east block without its two rounded corners
    core = [(-1.9, -25.3), (21.6, -25.3), (21.6, -27), (37.7, -27), (37.1, -18.6), (40.9, -14), (45, -17.2), (57.8, -4.1), (43.2, 9.8),
            (42.2, 10.8), (42.6, 18.5), (44.9, 19.6), (46.8, 21.4), (40, 28.3), (37.2, 25.8), (35.5, 23.6), (30.2, 22.6), (28.4, 25),
            (13, 25), (8.3, 20.6), (8.3, 17.6), (1.2, 17.6), (1.2, 15.6), (-1.9, 15.6)]
    east = [(43.2, 9.8), (43.4, 11.5), (44.1, 13.2), (44.9, 15), (45.3, 16.4), (45.4, 17.8), (44.9, 19.6), (42.6, 18.5), (42.2, 10.8)]
    south = [(30.2, 22.6), (31.6, 24.1), (32.8, 25.6), (34, 26.7), (35.2, 27.1), (36.4, 26.8), (37.2, 25.8), (35.5, 23.6)]
    p = [P(s.ring(core), 0, 9.4)]
    for bay in (east, south):
        p += [P(s.ring(bay), 0, 3.0), P(s.ring(bay), 3.8, 5.1), P(s.ring(bay), 7.7, 9.4)]
    p += [
        # the long hall to the west, its walls standing above the roof on three sides
        P(s.ring([(-40.2, -26.4), (-13, -26.4), (-13, -25.3), (-1.9, -25.3), (-1.9, 9.1), (-40.2, 9.1)]), 0, 8.2),
        P(s.ring([(-13, -26.4), (-13, -26.9), (-40.7, -26.9), (-40.7, 9.6), (-1.9, 9.6), (-1.9, 9.1), (-40.2, 9.1), (-40.2, -26.4)]), 0, 9.5),
        # low rooms on its west end and in the south corner
        B(-46.4, -40.7, 4.6, 9.4, 0, 4.1),
        B(-8.4, -1.9, 9.6, 15, 0, 3.8),
        # the canopy on the south side, on four posts
        B(15.8, 24.8, 25, 32.4, 3.2, 3.8),
    ]
    for a in (15.8, 24):
        for o in (25.4, 31.6):
            p.append(B(a, a + 0.8, o, o + 0.8, 0, 3.2))
    o = [(-46.4, 4.6), (-40.7, 4.6), (-40.7, -26.9), (-13, -26.9), (-13, -25.3), (21.6, -25.3), (21.6, -27), (37.7, -27), (37.1, -18.6), (40.9, -14),
         (45, -17.2), (57.8, -4.1)] + east[:7] + [(46.8, 21.4), (40, 28.3)] + south[6:0:-1] + [(30.2, 22.6), (28.4, 25), (24.8, 25), (24.8, 32.4),
         (15.8, 32.4), (15.8, 25), (13, 25), (8.3, 20.6), (8.3, 17.6), (1.2, 17.6), (1.2, 15.6), (-1.9, 15.6), (-1.9, 15), (-8.4, 15), (-8.4, 9.6), (-46.4, 9.4)]
    return {'o': [s.ring(o)], 'p': p, 'v': 312,
            'g': ['.#######...',
                  '.#.....#...',
                  '##.....####',
                  '##.....#..#',
                  '.#######..#',
                  '##.....#..#',
                  '##.....#..#',
                  '###########']}
