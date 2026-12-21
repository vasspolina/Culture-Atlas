"""Liu Manor Museum, Anren, Dayi County: the old residence of Liu Wencai (Liu Wencai gongguan, the "old manor"), built
in stages from about 1928 to 1942, a museum since 1959, with the Rent Collection Courtyard (clay figures, Sichuan Fine
Arts Institute, 1965) in its own courtyard south of the house.

The pin (OpenStreetMap node 12137002795, "Liu shi zhuangyuan", Wikidata Q10938219) stands in the entrance forecourt on
the north side of the Liu Wencai residence, about 10 m north of its front range. That residence (OpenStreetMap area
1340956883, which also takes in the gardens to the south) is the compound drawn here: the irregular cluster of
one-storey courtyard ranges under grey tiled gable roofs, splayed in a fan rather than on one axis, and, about 90 m
south, the square courtyard of the Rent Collection Courtyard (OpenStreetMap node 5109428285 lies inside it). The
smaller brothers' residences to the west (areas 1340956879 to 1340956882) are left out. OpenStreetMap maps no building
outlines here, so every range was traced from Esri World Imagery at zoom 18 (about 0.5 m a pixel) and is good to
perhaps 2 to 3 m; ranges hidden under trees are not drawn. Wikimedia Commons photographs seen: "Liu Wencai residence
20161123.jpg" (a timber-fronted court under grey tiles), "Liu's manor - 收租院展览 20161123.jpg" (the Rent Collection
court, open, ringed by one-storey tiled ranges on timber columns) and "Liushizhuangyuan.jpg" (the brick museum gate,
whose position on the plan could not be fixed, so it is not drawn). No heights are published: eaves of 4 to 5 m and
ridges of 6.5 to 8.5 m are estimates from the photographs. Coordinates are metres east (e) and north (n) of the pin;
each range is given by the two ends of its ridge and its depth.
"""
import math

# (east, north) of the ridge ends, depth, eave, ridge
MAIN = [
    ((-34, -28), (34, -2), 8, 5.0, 8.5),     # long front range on the forecourt
    ((34, -5), (60, -13), 8, 4.5, 7.5),      # front range of the east court, splayed
    ((38.5, -13), (37.5, -33), 5, 4.0, 6.5), # east court, west side
    ((57, -15), (58, -33), 5, 4.0, 6.5),     # east court, east side
    ((36, -35), (60, -37), 5, 4.0, 6.5),     # east court, south side
    ((-1, -25), (12, -47), 6, 4.5, 7.5),     # middle court, west hall
    ((8, -25), (29, -20), 5, 4.0, 6.5),      # middle court, inner hall
    ((30, -12), (33, -31), 5, 4.0, 6.5),     # middle court, east side
    ((10, -37), (33, -31), 6, 4.5, 7.0),     # middle court, south hall
    ((32, -33), (34, -42), 5, 4.0, 6.5),     # link to the rear range
    ((9, -49), (34, -42), 6, 4.0, 6.5),      # rear range of the middle court
    ((-10, -29), (-3, -50), 9, 4.5, 8.0),    # west court, broad east hall
    ((-40, -37), (-10, -29), 5, 4.0, 6.5),   # west court, north side behind the front range
    ((-31, -37), (-28, -56), 9, 4.5, 7.5),   # west court, west hall
    ((-27, -57), (-4, -50), 5, 4.0, 6.5),    # west court, south side
    ((-35, -65), (-13, -65), 8, 4.0, 6.5),   # south-west court, north range
    ((-20, -67), (-20, -81), 8, 4.0, 6.5),   # south-west court, middle range
    ((-40, -89), (4, -89), 8, 4.0, 6.5),     # south-west court, long south range
]
RENT = [   # the Rent Collection Courtyard, outer square e 24.5..48, n -90..-112.5, court e 31..41, n -95..-107
    ((24.5, -92.5), (48, -92.5), 5, 4.0, 6.5),
    ((24.5, -110), (48, -110), 5, 4.0, 6.5),
    ((27.75, -95), (27.75, -107.5), 6.5, 4.0, 6.5),
    ((44.5, -95), (44.5, -107.5), 7, 4.0, 6.5),
    ((26, -118), (47, -118), 9, 4.0, 6.5),   # the hall behind it, to the south
]


def rect(p, q, w):
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = math.hypot(dx, dy)
    nx, ny = -dy / d * w / 2, dx / d * w / 2
    return [(p[0] + nx, p[1] + ny), (q[0] + nx, q[1] + ny), (q[0] - nx, q[1] - ny), (p[0] - nx, p[1] - ny)]


def draw(h):
    s = h.site(0)          # along = north, out = east

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    p = []
    for pq in MAIN + RENT:
        a, b, w, eave, top = pq
        r = ring(rect(a, b, w))
        p.append(h.part(r, 0, eave))
        p.append(h.part(r, eave, top, top - eave, 'gabled'))
    o = [ring([(-40, -24), (-35, -24), (33, 2), (36, -1), (61, -9), (60, -38), (34, -46), (9, -52), (-4, -54),
               (-27, -60), (-33, -58), (-40, -40)]),
         ring([(-39, -61), (-13, -61), (-16, -85), (4, -85), (4, -93), (-40, -93)]),
         ring([(24.5, -90), (48, -90), (48, -122.5), (26, -122.5), (24.5, -112.5)])]
    mark = ['....###....',
            '...#####...',
            '..#######..',
            '###########',
            '#.#######.#',
            '#.###.###.#',
            '#.##...##.#',
            '#.##...##.#',
            '###.....###']
    # The front range faces north-north-west onto the forecourt: the camera looks south-south-east at it.
    return {'o': o, 'p': p, 'v': 160, 'g': mark}
