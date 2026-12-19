"""V&A Dundee, 1 Riverside Esplanade (Kengo Kuma & Associates, 2015-2018, opened 15 September 2018).

Two volumes shaped like upside-down pyramids, separate on the ground, whose outward-leaning walls twist as they rise
and meet at the top floor, leaving a tunnel through the middle that frames the river from the city (V&A Dundee, "Our
building"). The plan is OpenStreetMap's, which maps it in layers (checked 2026): the whole roof (way 1528236184), and the
two volumes at ground level (layer 0) and at the first floor (layer 1); the ground rings stand about 10 m apart in the
tunnel, the first-floor rings almost touch, the roof closes over it, with a V-shaped recess at each mouth. The south
volume's point stands in the Tay on a cofferdam. Published: the tallest point, 18.4 m, the prow that juts into the
river (Building, V&A drone-footage release); the largest overhang 19.8 m (Arup); floor area about 8,000 m2. Estimated:
the main roof at 17 m (lower than the prow in the view along the river wall, Commons "V&A Dundee Scotland.jpg"), the
floor levels at 6 and 12 m (three storeys, OSM), and the lean of the walls, drawn as each layer's ring a little smaller
below and larger above. Photographs seen: from Discovery Quay ("V&A Dundee.jpg"), from the railway station, along the
river wall to the prow, and the waterfront promenade (geograph 5914238). Rings are [lon, lat]; the frame is north-up
(`along` north, `out` east) and only used to scale rings about their middles.
"""

OUTLINE = [   # way 473455999
    (-2.966924, 56.456603), (-2.967158, 56.456863), (-2.967472, 56.457161), (-2.967484, 56.457172),
    (-2.967505, 56.457198), (-2.967544, 56.457240), (-2.967504, 56.457247), (-2.967414, 56.457268),
    (-2.967264, 56.457304), (-2.967240, 56.457279), (-2.967158, 56.457304), (-2.967121, 56.457313),
    (-2.967081, 56.457324), (-2.966962, 56.457357), (-2.967242, 56.457441), (-2.967212, 56.457478),
    (-2.967202, 56.457491), (-2.967185, 56.457512), (-2.967260, 56.457594), (-2.967273, 56.457608),
    (-2.967325, 56.457666), (-2.967217, 56.457693), (-2.967132, 56.457714), (-2.966694, 56.457824),
    (-2.966664, 56.457832), (-2.966648, 56.457836), (-2.966438, 56.457596), (-2.966405, 56.457561),
    (-2.966355, 56.457558), (-2.966293, 56.457553), (-2.966349, 56.457492), (-2.966252, 56.457401),
    (-2.966247, 56.457397), (-2.966217, 56.457369), (-2.966186, 56.457340), (-2.966168, 56.457323),
    (-2.966238, 56.457302), (-2.966328, 56.457279), (-2.966610, 56.457205), (-2.966541, 56.457136),
    (-2.966459, 56.457052)]
TOP = [   # way 1528236184
    (-2.967504, 56.457247), (-2.967544, 56.457240), (-2.967484, 56.457172), (-2.967472, 56.457161),
    (-2.966922, 56.456600), (-2.966459, 56.457052), (-2.966610, 56.457205), (-2.966238, 56.457302),
    (-2.966168, 56.457323), (-2.966694, 56.457824), (-2.967325, 56.457666), (-2.967185, 56.457512),
    (-2.967202, 56.457491), (-2.967212, 56.457478), (-2.967242, 56.457441), (-2.966962, 56.457357),
    (-2.967240, 56.457279), (-2.967264, 56.457304), (-2.967414, 56.457268)]
N0 = [   # way 1528236185
    (-2.966293, 56.457553), (-2.966349, 56.457492), (-2.966363, 56.457454), (-2.966379, 56.457411),
    (-2.966434, 56.457333), (-2.966498, 56.457282), (-2.966580, 56.457262), (-2.966635, 56.457264),
    (-2.966728, 56.457281), (-2.966811, 56.457301), (-2.966962, 56.457357), (-2.967202, 56.457491),
    (-2.967185, 56.457512), (-2.967260, 56.457594), (-2.967132, 56.457714), (-2.966648, 56.457836),
    (-2.966438, 56.457596), (-2.966405, 56.457561), (-2.966355, 56.457558)]
N1 = [   # way 1528236188
    (-2.966355, 56.457558), (-2.966348, 56.457428), (-2.966349, 56.457364), (-2.966327, 56.457317),
    (-2.966572, 56.457225), (-2.966834, 56.457268), (-2.967041, 56.457310), (-2.967081, 56.457324),
    (-2.966962, 56.457357), (-2.967135, 56.457426), (-2.967212, 56.457478), (-2.967202, 56.457491),
    (-2.967185, 56.457512), (-2.967273, 56.457608), (-2.967217, 56.457693), (-2.966664, 56.457832),
    (-2.966405, 56.457561)]
S0 = [   # way 1528236186
    (-2.967240, 56.457279), (-2.967264, 56.457304), (-2.967414, 56.457268), (-2.967504, 56.457247),
    (-2.967494, 56.457234), (-2.967490, 56.457219), (-2.967488, 56.457208), (-2.967483, 56.457183),
    (-2.967484, 56.457172), (-2.967375, 56.457099), (-2.967306, 56.457043), (-2.967219, 56.456963),
    (-2.967107, 56.456855), (-2.967025, 56.456784), (-2.966905, 56.456718), (-2.966707, 56.456886),
    (-2.966590, 56.456978), (-2.966496, 56.457059), (-2.966541, 56.457136), (-2.966587, 56.457167),
    (-2.966804, 56.457197), (-2.967037, 56.457250)]
S1 = [   # way 1528236187
    (-2.967158, 56.457304), (-2.966963, 56.457265), (-2.966817, 56.457225), (-2.966587, 56.457167),
    (-2.966541, 56.457136), (-2.966480, 56.457057), (-2.966632, 56.456907), (-2.966797, 56.456770),
    (-2.966917, 56.456679), (-2.967055, 56.456784), (-2.967375, 56.457099), (-2.967520, 56.457234),
    (-2.967414, 56.457268), (-2.967264, 56.457304), (-2.967240, 56.457279)]


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts, f=1.0):
        m = [s.of(p) for p in pts]
        ca, co = sum(a for a, _ in m) / len(m), sum(o for _, o in m) / len(m)
        return s.ring([(ca + (a - ca) * f, co + (o - co) * f) for a, o in m])

    p = []
    # Each volume: its ground ring, then its first-floor ring, each drawn smaller below and larger above, so the walls
    # lean outward as they climb. Between the two the tunnel stays open to the first floor.
    for ground, first in ((N0, N1), (S0, S1)):
        p.append(part(ring(ground, 0.97), 0, 3.0))
        p.append(part(ring(ground, 1.0), 3.0, 6.0))
        p.append(part(ring(first, 0.99), 6.0, 9.0))
        p.append(part(ring(first, 1.01), 9.0, 12.0))
    # The top floor, where the two meet over the tunnel, still widening to the roof.
    p.append(part(ring(TOP, 0.985), 12.0, 14.5))
    p.append(part(ring(TOP, 1.0), 14.5, 17.0))
    # The prow over the river: the south point's parapet sweeps up to 18.4 m.
    tip = s.of(TOP[4])                              # the south point, in the Tay
    west, east = s.of(TOP[3]), s.of(TOP[5])         # the roof's corners either side of it
    def toward(q, t):
        return (tip[0] + (q[0] - tip[0]) * t, tip[1] + (q[1] - tip[1]) * t)
    p.append(part(s.ring([tip, toward(east, 0.42), toward(west, 0.30)]), 17.0, 17.8))
    p.append(part(s.ring([tip, toward(east, 0.20), toward(west, 0.14)]), 17.8, 18.4))
    o = [list(q) for q in OUTLINE]
    # Its mark: the city front as from the station, the two leaning volumes joined over the tunnel, the prow rising right.
    mark = ['..........#',
            '.........##',
            '##########.',
            '##########.',
            '.####.####.',
            '.###...###.',
            '..##...##..',
            '..#.....#..']
    # Seen from the city side, by the station: the camera looks south-east through the tunnel to the river.
    return {'o': [o + [o[0]]], 'p': p, 'v': 125, 'g': mark}
