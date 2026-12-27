"""John Randle Centre for Yoruba Culture and History, Onikan, Lagos (Seun Oduwole, Studio Imagine Simply Architecture).

From air views from the south-west and from the west and the street view from Awolowo Road (published by Wallpaper* and
STIR), and Esri's imagery. The museum is one long band that rises out of the lawn as a grass roof, lets a passage
through under it, curls round a sunken terrace and ends in a flat-topped block; its lattice-clad walls lean out over a
lower recessed base. South-west of it the rebuilt Lagos public pool: a long bar on a recessed ground floor, a second bar
across, a third that leads to the plaza, and a deck of white tent roofs. The old white buildings south of the pool are
not part of it and are left out.
Plans are OpenStreetMap's outlines, checked against the imagery. Heights are estimates from storeys and doors in the
photographs (the ridge about 15 m, the pool bars about 7.5 m). `along` runs east, `out` runs south, from the pin.
"""
import math


def draw(h):
    s = h.site(90)
    part = h.part
    p = []

    def en(pts):
        return s.ring([(e, -n) for e, n in pts])

    # The band: pairs of points, outer (street) edge and inner (terrace) edge, with the roof's height at each.
    band = [((-18.9, 55.1), (-22.7, 53.9), 0.6), ((-4, 50), (-13.3, 42.4), 2.4), ((8, 45.8), (-4.6, 35.5), 4.8),
            ((19, 42), (6.3, 30), 7.5), ((30, 38.3), (18, 25.8), 10.0), ((42, 34.3), (32.3, 20.9), 12.3),
            ((53.1, 31.1), (38, 18.5), 13.7), ((60.5, 26), (42.5, 15.5), 14.5), ((65, 19), (44.3, 12), 14.9),
            ((66, 10), (44.6, 8), 15.0), ((63, 0), (43, 2), 14.8), ((54.5, -11.2), (38.5, -3.8), 14.3),
            ((43.2, -24.6), (31.2, -13.1), 14.3)]

    def inset(q, d):
        (ox, oy), (ix, iy) = q[0], q[1]
        ln = math.hypot(ix - ox, iy - oy)
        ux, uy = (ix - ox) / ln * d, (iy - oy) / ln * d
        return (ox + ux, oy + uy), (ix - ux, iy - uy)

    for k in range(len(band) - 1):
        a, b = band[k], band[k + 1]
        ring = en([a[0], b[0], b[1], a[1]])
        lo, hi = sorted((a[2], b[2]))
        # The passage under the roof is the third stretch; past it the walls stand on a narrower base.
        base = 0 if k < 2 else 3.3
        if k == 2:
            base = 3.2
        q = part(ring, base, hi, round(hi - lo, 2), 'skillion' if hi - lo > 0.05 else '')
        if hi - lo > 0.05:
            fr, to = (b, a) if b[2] > a[2] else (a, b)
            de = (to[0][0] + to[1][0]) - (fr[0][0] + fr[1][0])
            dn = (to[0][1] + to[1][1]) - (fr[0][1] + fr[1][1])
            q[5] = round(math.degrees(math.atan2(de, dn)) % 360)
        p.append(q)
        if k > 2:
            ia, ib = inset(a, 1.3), inset(b, 1.3)
            p.append(part(en([ia[0], ib[0], ib[1], ia[1]]), 0, 3.3))
    # The end block's plant, behind the parapet.
    p.append(part(en([(49, -11), (52.5, -14.8), (44.5, -21.5), (41, -17.5)]), 14.3, 15.3))
    p.append(part(en([(40, -8.5), (43.5, -11.6), (39.5, -15.6), (36.2, -12)]), 14.3, 15.0))
    # The planted sitting terrace in the curl.
    p.append(part(en([(24, 20.5), (33, 17.5), (39, 13), (40, 8), (38, 2), (30, -5), (20.5, 6)]), 0, 0.9))
    # The pool: the long bar, its upper floor over a recessed ground floor.
    p.append(part(en([(-66.9, 65.2), (-73.8, 58.1), (-43.1, 28.5), (-36.2, 35.6)]), 3.4, 7.6))
    p.append(part(en([(-65.6, 62.4), (-71.0, 56.9), (-43.1, 30.0), (-37.6, 35.5)]), 0, 3.4))
    # The bar across the south-east end of the pool, open below on columns.
    p.append(part(en([(-71.1, 6.9), (-49.0, 29.8), (-40.4, 21.5), (-58.3, 3.0)]), 3.6, 7.4))
    p.append(part(en([(-65.5, 7.0), (-46.0, 27.0), (-40.8, 21.7), (-58.8, 4.0)]), 0, 3.6))
    # The bar that leads on to the plaza, its end wall cut on the slant.
    p.append(part(en([(-43.3, 24.3), (-34.3, 33.5), (1.7, -1.4), (-16.2, -2.4)]), 0, 7.2))
    # The deck under the tents along the car park, and the tents.
    p.append(part(en([(-74.5, 52.6), (-79.9, 57.6), (-97.8, 38.8), (-92.5, 33.7)]), 0, 3.6))
    for t in (0.125, 0.375, 0.625, 0.875):
        for side, top in ((0.0, 9.0), (1.0, 8.2)):
            ce = -74.5 + t * (-92.5 + 74.5) + side * -5.4
            cn = 52.6 + t * (33.7 - 52.6) + side * 5.0
            r = 3.6
            p.append(part(en([(ce + r, cn), (ce, cn + r), (ce - r, cn), (ce, cn - r)]), 6.4, top, top - 6.5, 'pyramidal'))
    # The mast and sail between the small pools.
    p.append(part(s.circle(-63.5, -21.5, 0.3, 8), 0, 11.0))
    p.append(part(en([(-63.5, 27.5), (-57.5, 21), (-66, 16.5), (-69.5, 22.5)]), 5.6, 8.6, 2.9, 'pyramidal'))
    mark = ['......####.',
            '....#######',
            '...########',
            '..###.#.#.#',
            '.##########',
            '###..#.#.#.',
            '##...######',
            '#....######']
    o = [en([b[0] for b in band] + [b[1] for b in reversed(band)]),
         en([(-66.9, 65.2), (-73.8, 58.1), (-49.0, 34.2), (-71.1, 6.9), (-58.3, 3.0), (-40.4, 21.5), (-16.2, -2.4), (1.7, -1.4), (-36.2, 35.6)])]
    # From the south-west, as in the best-known air view: the grass roof rises from left to right.
    return {'o': o, 'p': p, 'v': 32, 'g': mark}
