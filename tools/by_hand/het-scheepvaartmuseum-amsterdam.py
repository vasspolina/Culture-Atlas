"""Het Scheepvaartmuseum in 's Lands Zeemagazijn, Kattenburgerplein 1 (Daniel Stalpaert, 1655-1656; courtyard glass
roof Laurent Ney, 2011).

A square Dutch-classicist warehouse of four wings round a courtyard, standing in the water of the Oosterdok. Sources:
OpenStreetMap's footprint (relation 3604837, BAG outline: 57.6 by 64.5 m with a shallow risalit in the middle of each
side, and the courtyard 29 by 29 m), the Dutch Wikipedia article (the wing on the Kattenburgerplein is half as deep as
the other three), and photographs on Wikimedia Commons ("Amsterdam - Nederlands Scheepvaartmuseum 01.JPG" and "02.JPG",
"Admiraliteit Amsterdam.jpg", "Amsterdam (16032736306).jpg"): four storeys of windows under one cornice, a steep slate
roof with dormers round all four wings, and a pediment over each risalit whose roof runs back into the main roof.
Plan figures are from the footprint. Heights are estimated from the photographs, scaled by the 64.5 m water front:
cornice about 19.5 m above the quay, main roof to about 25.5 m, pediments to about 23.5 m; OpenStreetMap gives 17 m.
`along` runs from the north corner down the north-east side to the east corner (towards the Kattenburgerplein);
`out` runs from the north corner along the water front on the Oosterdok to the west corner.
"""


def draw(h):
    s = h.site(151.8, 52.3720726, 4.9150259)
    part = h.part
    eave, ridge, ped = 19.5, 25.5, 23.5
    p = []
    # The four wings: the water wing (along 0-18), the half-deep wing on the Kattenburgerplein (47.1-57.6),
    # and the two side wings (out 0-18 and 47-64.5), each under a steep, flat-topped slate roof.
    p.append(part(s.box(0, 18.1, 0, 64.5), 0, ridge, ridge - eave, 'mansard'))
    p.append(part(s.box(47.1, 57.6, 0, 64.5), 0, eave + 4.5, 4.5, 'mansard'))
    p.append(part(s.box(0, 57.6, 0, 18.0), 0, ridge, ridge - eave, 'mansard'))
    p.append(part(s.box(0, 57.6, 47.0, 64.5), 0, ridge, ridge - eave, 'mansard'))
    # The risalits, projecting about 3 m in the middle of each side, each with its pediment; the pediment's roof is set
    # long, square to the front, so that its gable faces out and its ridge runs back into the main roof.
    p.append(part(s.box(-3.1, 6, 24.8, 40.0), 0, eave))
    p.append(part(s.box(-3.1, 12, 24.8, 40.0), eave, ped, ped - eave, 'gabled'))
    p.append(part(s.box(51.5, 60.4, 24.1, 41.2), 0, eave))
    p.append(part(s.box(46.0, 60.4, 24.1, 41.2), eave, ped - 0.5, ped - 0.5 - eave, 'gabled'))
    p.append(part(s.box(22.7, 35.4, -2.5, 6), 0, eave))
    p.append(part(s.box(22.7, 35.4, -2.5, 12), eave, ped, ped - eave, 'gabled'))
    p.append(part(s.box(22.7, 35.4, 58.5, 67.4), 0, eave))
    p.append(part(s.box(22.7, 35.4, 52.5, 67.4), eave, ped, ped - eave, 'gabled'))
    # The glass roof over the courtyard, a shallow vault just above the cornice.
    p.append(part(s.box(18.1, 47.1, 18.0, 47.0), eave - 1.0, eave + 1.5, 2.0, 'round'))
    o = s.ring([(57.6, 0.0), (57.6, 24.1), (60.3, 24.1), (60.4, 32.1), (60.3, 41.2), (57.5, 41.2), (57.6, 64.5),
                (35.4, 64.5), (35.4, 67.4), (22.7, 67.4), (22.7, 64.6), (0.1, 64.7), (0.0, 40.0), (-3.1, 40.0),
                (-3.1, 32.0), (-3.1, 24.8), (0.0, 24.8), (0.0, 0.0), (22.7, 0.0), (22.7, -2.5), (28.6, -2.5),
                (35.3, -2.6), (35.3, 0.1)])
    mark = [
        '.....#.....',
        '....###....',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
    ]
    # Seen from the Oosterdok, the water front with the replica ship Amsterdam beside it: the camera looks south-east.
    return {'o': [o], 'p': p, 'v': 152, 'g': mark}
