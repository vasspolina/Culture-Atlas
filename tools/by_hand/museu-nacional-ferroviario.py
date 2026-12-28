"""Museu Nacional Ferroviario, Entroncamento: the buildings of the old railway yard that hold the national railway museum.

Drawn: the locomotive roundhouse, a fan of twelve bays between concrete fins with a glazed canopy towards the turntable; the four brick
and iron halls of the steam workshops; and the former provisions store on the street, where visitors enter and where the pin stands
(OpenStreetMap names Cottinelli Telmo as its architect).
Plan: OpenStreetMap's outlines, with the fins, ridges and the roofs OpenStreetMap leaves out taken off the aerial (Esri). Heights of the
roundhouse (fins 8.6 m) and the halls (big hall 12.1 m) are estimated from photographs (Centro de Portugal, Visit Lisboa) against the
locomotives, a carriage and the widths on the map. A guess: the heights of the store, 6.5 m at the eaves and 9 m at the ridge, by its
shadow; no photograph of its outside was found. Left out: the turntable, rolling stock, water towers, sidings and the small house by the halls.
Three frames: the store (`along` north-east with the street, bearing 54.8), the roundhouse (`along` east) and the halls (`along`
north-east, bearing 38); `out` runs to the right of each.
"""
import math

HALLS_SE = 128      # the way the lean-to beside the big hall falls


def draw(h):
    p = []
    # The provisions store: a gabled range on the street, two wings behind it at a slant, a third between them
    s = h.site(54.8, 39.46413235, -8.47424775)
    gable = lambda pts, eave, top: p.append(h.part(s.ring(pts), 0, top, round(top - eave, 2), 'gabled'))
    p.append(h.part(s.box(-22, 21, -16.5, -3.5), 0, 9, 2.5, 'hipped'))
    gable([(-21.2, -8), (-11, -8), (-3.9, 19.4), (-12.9, 22.3)], 6.5, 8.8)
    gable([(12.5, -8), (21, -8), (22.5, 5.3), (15.6, 7.3)], 6.5, 8.8)
    gable([(.2, 8.7), (7.4, 6.5), (12.6, 21.2), (4.6, 23.7)], 5.5, 7.5)
    gable([(16.3, 7), (22.5, 5.3), (27.6, 17.4), (20.3, 19.6)], 5.5, 7.5)
    p.append(h.part(s.ring([(-10.5, -3.5), (13, -3.5), (20.3, 18.8), (12.6, 21), (7.4, 6.5), (.2, 8.7), (2.4, 17.7), (-3.9, 19.4)]), 0, 4))
    p.append(h.part(s.box(-5, 6.4, -20.8, -16.5), 0, 4))
    o1 = s.ring([(-22, -16.5), (-5, -16.5), (-5, -20.8), (6.4, -20.8), (6.4, -16.5), (21, -16.5), (21, -8), (22.5, 5.3), (27.6, 17.4), (4.6, 23.7), (2.4, 17.7), (-12.9, 22.3), (-21.2, -3.9), (-22, -4.2)])

    # The roundhouse, about the middle of its turntable
    r = h.site(90, 39.463089, -8.473525)
    ca, co = 11.5, 8
    fins = [-59 - 12.2 * i for i in range(13)]
    def outer(i):
        return 44.6 if i < 8 else 40
    for i in range(12):
        d1, d0 = fins[i], fins[i + 1]
        p.append(h.part(r.arc(ca, co, 24, outer(i) - .4, d0, d1, 3), 6.8, 7.6))          # roof
        p.append(h.part(r.arc(ca, co, outer(i) - 1, outer(i) - .4, d0, d1, 3), 0, 6.8))  # back wall
    p.append(h.part(r.arc(ca, co, 17.6, 24, fins[-1], fins[0], 24), 6.1, 6.4))           # canopy
    for i, d in enumerate(fins):
        t = math.radians(d)
        def bar(r0, r1, w):
            u, v = (math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t))
            return r.ring([(ca + u[0] * q + v[0] * z, co + u[1] * q + v[1] * z) for q, z in ((r0, -w), (r1, -w), (r1, w), (r0, w))])
        R1 = outer(min(i, 11))
        p += [h.part(bar(22.6, 25.2, .3), 0, 8.6), h.part(bar(25.2, R1, .2), 7.6, 8.3)]
        if i in (0, 12):
            p.append(h.part(bar(25.2, R1, .2), 0, 7.6))
    p.append(h.part(r.arc(ca, co, 22.7, 44, 137, fins[-1] + 360, 3), 0, 6.5))            # the closed bay at the south end
    o2 = r.arc(ca, co, 17.6, 44.6, 137, 301, 30)

    # The steam workshops, side by side
    w = h.site(38, 39.4625, -8.4747)
    def hall(a0, a1, q0, q1, eave, top, lift):
        """A gabled hall with the narrow raised roof along its ridge."""
        m, k = (q0 + q1) / 2, (q1 - q0) * .11
        p.append(h.part(w.box(a0, a1, q0, q1), 0, top, round(top - eave, 2), 'gabled'))
        p.append(h.part(w.box(a0, a1, m - k, m + k), eave, round(top + lift, 1), round(k * .5, 2), 'gabled'))
    hall(-49, 49.5, -36.5, -20.5, 6.5, 10, .6)
    hall(-49, 49.5, -20.5, 2.5, 7, 11.3, .8)
    hall(-7, 68, 3, 9.7, 5.3, 6.8, .4)
    hall(9.5, 68, 9.7, 20.5, 5, 7.6, .5)
    q = h.part(w.box(-49, -7, 2.5, 10), 0, 6.5, 1.8, 'skillion')
    q[5] = HALLS_SE
    p.append(q)
    o3 = w.ring([(-49, -36.5), (49.5, -36.5), (49.5, 3), (68, 3), (68, 20.5), (9.5, 20.5), (9.5, 10), (-49, 10)])
    # The roundhouse bays between their fins, under the canopy.
    mark = ['#.........#',
            '#.#.....#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [o1, o2, o3], 'p': p, 'v': 320, 'g': mark}
