"""Lugar de la Memoria, la Tolerancia y la Inclusión Social (LUM), Bajada San Martín, Miraflores, Lima (Sandra Barclay
and Jean Pierre Crousse, Barclay & Crousse; competition 2010, built 2013-14, opened 2015).

Sources: the architects' drawings published on ArchDaily ("Place of Remembrance / BARCLAY&CROUSSE Architecture": the
site plan, the parking and first exhibition plans with a 50 m scale bar, the longitudinal and transverse sections),
the ArchDaily photographs by Cristobal Palma (the roof terrace with its stair head, the long north-west face along the
ramp, the cantilevered box at the sea end, and an aerial view from the north-west), two Wikimedia Commons photographs
(the upper gate, with the roof and its stair head seen from the cliff top; the cantilevered box at night), Esri World
Imagery and OpenStreetMap way 298015625 (tagged tourism=museum, no building tag).

The museum is one long concrete bar, faced on its long sides with board-marked concrete fins and walls of river
stones, set into the foot of the cliff beside the Bajada San Martín: the ground climbs the length of the bar, so its
sea (south-west) end stands about 21 m clear of the lower plaza, while at its north-east tip the roof meets the cliff
top, from which the visitor leaves towards Avenida del Ejército. The roof is one plane, a terrace with a stair head
and a strip of skylights. Because the map's ground is flat, the bar is drawn here at the height it shows above the
ground beside it, stepping down in four lengths as the ground rises: 21 m, 16 m, 11 m and 5 m. Published (scaled
off the drawings): about 21 m from the lower plaza to the roof at the sea end, the bar about 18 to 20 m wide, the
cantilevered box at the sea end about 9 m deep. Estimated: the lengths of the steps (from the long section, where the
ground meets the walls), the underside of the box (8 m), the stair head (4.5 by 5 m, 4 m high).

OpenStreetMap's outline matches the roof in the imagery and is used as it stands, for the outline and, cut across
into lengths, for the parts. The pin sits on the bar.

`along` runs north-east up the bar on a bearing of 40 degrees, from the sea end (along -38 to -30) to the tip at the
cliff top (along 66); `out` runs south-east across it, the north-west face along the ramp at out -5 to 3, the
south-east face against the cliff at out 14 to 20.
"""

OSM = [(-30.3, -0.9), (-37.9, 16.6), (-24.8, 14.8), (-3.7, 14.4), (36.6, 20.2), (41.6, 19.0), (65.8, 9.0),
       (64.7, 5.0), (52.3, 2.9), (50.1, 2.5), (-4.7, -5.6)]


def clip(poly, a0, a1):
    """The piece of a polygon (along, out) between along = a0 and along = a1."""
    def cut(pts, keep, edge):
        res = []
        for i, p in enumerate(pts):
            q = pts[i - 1]
            if keep(p):
                if not keep(q):
                    res.append(edge(q, p))
                res.append(p)
            elif keep(q):
                res.append(edge(q, p))
        return res
    def at(a):
        return lambda q, p: (a, q[1] + (p[1] - q[1]) * (a - q[0]) / (p[0] - q[0]))
    pts = cut(poly, lambda p: p[0] >= a0, at(a0))
    return cut(pts, lambda p: p[0] <= a1, at(a1))


def draw(h):
    s = h.site(40.0)
    part = h.part
    p = []
    # The bar, at the height it stands above the ground beside it, lower as the ground climbs to the cliff top.
    steps = [(-29.0, -2.0, 21.0), (-2.0, 22.0, 16.0), (22.0, 44.0, 11.0), (44.0, 70.0, 5.0)]
    for a0, a1, top in steps:
        p.append(part(s.ring(clip(OSM, a0, a1)), 0, top))
    # The sea end: the cantilevered box over a recessed ground floor, the slanted end of the outline.
    end = clip(OSM, -40.0, -29.0)
    p.append(part(s.ring(end), 8.0, 21.0))
    p.append(part(s.box(-30.0, -29.0, 3.0, 13.0), 0, 8.0))
    p.append(part(s.ring(clip([(a, o) for a, o in end], -33.0, -29.0)), 0, 3.0))
    # The roof: the stair head near the sea end and the parapet of the skylight strip.
    p.append(part(s.box(-24.0, -19.0, 0.5, 5.0), 21.0, 25.0))
    p.append(part(s.box(-2.0, 20.0, 4.0, 9.0), 16.0, 17.2))
    o = s.ring(OSM)
    # Its mark: the sea end, the tall bar with the box cantilevered over the recessed entrance.
    mark = ['...........',
            '.##########',
            '.##########',
            '.##########',
            '###########',
            '###########',
            '###########',
            '.....######',
            '.###.######',
            '.###.######',
            '.###.######']
    # From the north-west, over the ramp and the terraces: the long face and the sea end.
    return {'o': [o], 'p': p, 'v': 130, 'g': mark}
