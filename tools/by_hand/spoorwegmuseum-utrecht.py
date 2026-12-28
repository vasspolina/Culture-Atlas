"""Spoorwegmuseum (railway museum), Utrecht: the Maliebaan station of 1874, a long brick front with a two-storey middle,
and behind the tracks the museum's great hall under one low-pitched roof, opened in 2005.

Sources: the national building register (buildings 0344100000028153, 0344100000128112 and 0344100000016317: outlines),
3DBAG (roof planes measured from the air, 2023), the AHN lidar surface and the national aerial (PDOK); street photographs
of the front from the forecourt (Panoramax, July 2025 and December 2026). ArchiNed and the stations site stationsweb.nl
for the hall's date.
Measured: all plans and roofs: the station's wings with eaves at 6.2 and ridge at 8.3 m, its middle with eaves at 13 and
top at 15.6 m, the two end bays with gables to 14.3 m, the entrance canopy at 5.6 m, the platform canopy at 6.1 m; the
hall's roof from 7.8 m on the tracks to 10 m and down to 4.4 m on the garden, its raised strip at 11.5 m and the flat
boxes standing through it at 10 and 11.5 m; the attraction building beside it at 4.9 and 3.5 m. Estimated: the columns of the canopies (number
and thickness) and the depth of the roof slabs. The sides of the hall and the attraction building were seen from the air
only. Left out: trains, tracks, the forecourt and the playground.
`along` runs from the forecourt through the station to the hall (bearing 113); `out` runs to the right, south-south-west.
"""


def draw(h):
    s = h.site(113, 52.087777777, 5.131666666)
    part = h.part
    p = []
    N, S, W, E = 23, 203, 293, 113              # toward -out, +out, -along, +along

    def slope(ring, base, low, high, falls):
        q = part(s.ring(ring), base, high, round(high - low, 2), 'skillion')
        q[5] = falls
        p.append(q)

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The station: two long wings, ridge running with the front
    box(-40.9, -27.4, -45.2, -14.0, 0, 8.3, 2.1, 'gabled')
    box(-40.8, -27.4, 10.0, 40.9, 0, 8.3, 2.1, 'gabled')
    # its middle, with the two end bays under gables toward the forecourt
    box(-40.7, -27.4, -14.0, -8.1, 0, 8.3)
    box(-40.7, -27.4, 4.0, 10.0, 0, 8.3)
    box(-47.9, -27.4, -8.1, 4.0, 0, 15.6, 2.6, 'hipped')
    for o0, o1 in ((-14.1, -8.1), (4.0, 10.0)):
        m = (o0 + o1) / 2
        box(-48.3, -40.7, o0, o1, 0, 12.9)
        slope([(-48.3, o0), (-40.7, o0), (-40.7, m), (-48.3, m)], 12.9, 12.9, 14.3, N)
        slope([(-48.3, m), (-40.7, m), (-40.7, o1), (-48.3, o1)], 12.9, 12.9, 14.3, S)
    # the entrance canopy on four columns
    box(-52.7, -47.9, -7.1, 3.4, 4.6, 5.6)
    for o in (-6.6, -3.4, -0.3, 2.9):
        box(-52.4, -51.9, o - 0.25, o + 0.25, 0, 4.6)
    # the platform canopy behind the station, with its raised strip
    box(-27.4, -20.2, -45.0, 42.0, 5.7, 6.1)
    box(-32.6, -19.2, 42.0, 85.5, 5.7, 6.1)
    box(-26.0, -24.2, -45.0, 85.5, 6.1, 6.9)
    for o in range(-42, 85, 14):
        box(-21.4, -21.1, o - 0.15, o + 0.15, 0, 5.7)
        if o > 42:
            box(-31.0, -30.7, o - 0.15, o + 0.15, 0, 5.7)

    # The hall: one roof, highest along the raised strip
    west = [(0.8, -47.0), (13.8, -47.0), (14.0, -13.5), (27.0, 0.4), (28.1, 1.6), (28.1, 161.3), (6.6, 159.5), (5.1, 145.9), (1.1, 98.0)]
    east = [(28.1, 1.6), (33.8, 7.7), (59.7, 35.6), (59.8, 50.0), (73.2, 64.4), (73.5, 81.0), (85.7, 81.0), (85.7, 93.6), (94.3, 102.8),
            (79.3, 141.0), (63.2, 158.3), (33.2, 160.9), (28.1, 161.3)]
    slope(west, 0, 7.8, 10.2, W)
    slope(east, 0, 4.4, 10.2, E)
    box(26.0, 30.3, 11.5, 155.6, 9.6, 11.5, 1.0, 'gabled')
    # the flat boxes that stand through it
    box(6.5, 21.6, 97.8, 146.0, 7.5, 10.0)
    box(30.3, 55.8, 117.2, 155.5, 7.0, 10.0)
    box(30.3, 55.8, 109.4, 117.2, 7.0, 10.0)
    box(33.5, 42.8, 109.4, 117.2, 10.0, 11.6)
    box(46.0, 55.8, 109.4, 117.2, 10.0, 11.5)
    box(58.9, 85.7, 81.1, 122.5, 4.0, 10.0)

    # The attraction building beside the hall, a slice of a circle
    slice_ = [(99.3, 44.0), (94.4, 44.0), (93.5, 48.3), (93.3, 53.0), (93.9, 58.3), (95.4, 63.0), (97.5, 67.4), (99.2, 70.2), (98.2, 71.0),
              (101.0, 74.7), (102.5, 73.5), (107.7, 77.5), (108.5, 70.4), (110.0, 71.2), (110.6, 66.2), (115.0, 68.6), (118.5, 48.9)]
    p.append(part(s.ring(slice_), 0, 3.5))
    p.append(part(s.ring([(99.1, 44.1), (98.9, 49.2), (95.5, 49.2), (97.2, 58.6), (98.9, 63.7), (109.0, 69.8), (110.0, 71.1), (110.6, 66.2),
                          (115.0, 68.5), (118.4, 49.0)]), 3.5, 4.9))
    station = [(-40.9, -45.2), (-20.2, -45.2), (-20.2, 42.0), (-19.2, 42.0), (-19.2, 85.5), (-32.6, 85.5), (-32.6, 40.9), (-40.8, 40.9), (-40.8, 10.0),
               (-48.3, 10.0), (-48.3, 3.4), (-52.7, 3.4), (-52.7, -7.1), (-48.3, -7.1), (-48.3, -14.1), (-40.9, -14.1)]
    hall = west[:4] + east[1:] + west[6:]
    mark = ['...........',
            '...#...#...',
            '..#######..',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [s.ring(station), s.ring(hall), s.ring(slice_)], 'p': p, 'v': 125, 'g': mark[1:]}
