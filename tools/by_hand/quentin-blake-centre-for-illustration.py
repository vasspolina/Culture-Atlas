"""Quentin Blake Centre for Illustration, New River Head, Clerkenwell, London: the tall engine house of the New River
waterworks (1768, extended several times), the boiler house and coal stores of the 1840s beside it and the base of the
windmill of 1709, made into the centre by Tim Ronalds Architects and opened in June 2026 (dates: qbcentre.org.uk).

Measured: heights from the Environment Agency's open 1 m laser survey, above the yard south of the engine house
(29.2 m above sea level), and checked against the architects' section: engine house 17.4 in the middle and 14.6 at the
sides, its stair block 14.2, boiler house 7.9, coal stores 7.1, pump house 8.0, studio range 5.9, windmill 6.4.
The survey lies 2.2 m west of the map, corrected here. Plan: the architects' first-floor and roof plan,
laid on OpenStreetMap's outlines, which agree with it to about a metre.
Scaled from the section or photographs: the eaves, the flat roof of the new entrance (4.9) and the terrace (1.1).
Built after the survey, so its height is not measured: the entrance.

The low hipped block against the engine house's south side is still Thames Water's pump house: it is drawn because it
is walled onto the engine house and covers its foot. Left out: the ventilator and chimney stump on the engine house,
buttresses, rooflights, railings. The ground behind lies about 1.5 m higher than the yard.

`along` runs up the site from the windmill to the coal stores (bearing 57); `out` runs from the studio range at the back
towards the yard.
"""


def draw(h):
    s = h.site(57, 51.5287, -0.1090)
    part, box, ring = h.part, s.box, s.ring

    def slope(pts, eave, top, falls):                       # a slope of a roof and the bearing it falls towards
        return [[ring(pts)], eave, top, round(top - eave, 2), 'skillion', falls, 0]
    W, E, N, S = 237, 57, 327, 147
    p = []
    # Engine house: half-round north end, side walls at 14.6, roof sweeping up to a flat middle
    apse = [(-10.4, -9.5), (-9.9, -10.8), (-8.8, -12), (-7.4, -12.7), (-5.9, -12.9), (-.7, -12.9), (.8, -12.7),
            (2.2, -12), (3.3, -10.8), (3.8, -9.5)]
    p += [part(ring(apse + [(3.8, -1.2), (-10.4, -1.2)]), 0, 14.6),
          slope([q for q in apse if q[0] < -3.3] + [(-3.3, -12.9), (-3.3, -9.5)], 14.6, 16.3, W),
          slope([(-3.3, -9.5), (-3.3, -12.9)] + [q for q in apse if q[0] > -3.3], 14.6, 16.3, E),
          slope([(-10.4, -9.5), (-6.4, -9.5), (-6.4, -1.2), (-10.4, -1.2)], 14.6, 15.8, W),
          part(box(-6.4, -5.3, -9.5, -1.2), 14.6, 15.8), slope([(-6.4, -9.5), (-5.3, -9.5), (-5.3, -1.2), (-6.4, -1.2)], 15.8, 17.4, W),
          part(box(-5.3, -1.4, -9.5, -1.2), 14.6, 17.4),
          part(box(-1.4, -.3, -9.5, -1.2), 14.6, 15.8), slope([(-1.4, -9.5), (-.3, -9.5), (-.3, -1.2), (-1.4, -1.2)], 15.8, 17.4, E),
          slope([(-.3, -9.5), (3.8, -9.5), (3.8, -1.2), (-.3, -1.2)], 14.6, 15.8, E),
          part(box(-13.3, -10.4, -6.2, -1.2), 0, 14.2)]                     # stair block
    # Pump house: ridge along, hipped to the west, running into the boiler house to the east
    p += [part(ring([(-13.2, -1.2), (3.6, -1.2), (3.6, 2.9), (-.4, 6.8), (-13.2, 6.8)]), 0, 6.1),
          slope([(-9.1, 2.6), (3.6, 2.6), (3.6, 2.9), (-.4, 6.8), (-13.2, 6.8)], 6.1, 8, S),
          slope([(-13.2, -1.2), (3.6, -1.2), (3.6, 2.6), (-9.1, 2.6)], 6.1, 8, N),
          slope([(-13.2, -1.2), (-9.1, 2.6), (-13.2, 6.8)], 6.1, 8, W)]
    # Boiler house, coal stores and the lean-to at their end, terrace
    p += [part(box(3.4, 11.5, -12.2, 3.2), 0, 7.9, 1.5, 'hipped'),
          part(box(11.5, 33.4, -12, -3.6), 0, 7.1, 1.3, 'hipped'),
          part(box(33.4, 37.4, -11.9, -3.7), 0, 3.5),
          slope([(33.4, -11.9), (37.4, -11.9), (37.4, -3.7), (33.4, -3.7)], 3.5, 5, E),
          part(ring([(11.5, -3.6), (24.5, -3.6), (24.5, -.8), (11.5, 1.2)]), 0, 1.1)]
    # Entrance, and the studio range behind, which bends at along = 3.6
    p += [part(ring([(3.4, -19.5), (19, -16.7), (19, -12), (3.4, -12)]), 0, 4.9),
          part(ring([(-20.4, -24.7), (3.6, -24.4), (27.3, -20.4), (26.4, -15.3), (3.6, -19.5), (-20.4, -20)]), 0, 5),
          slope([(-20.4, -20), (-18, -22.35), (3.6, -21.95), (3.6, -19.5)], 5, 5.9, S),
          slope([(-20.4, -24.7), (3.6, -24.4), (3.6, -21.95), (-18, -22.35)], 5, 5.9, N),
          slope([(-20.4, -24.7), (-18, -22.35), (-20.4, -20)], 5, 5.9, W),
          slope([(3.6, -19.5), (3.6, -21.95), (26.85, -17.85), (26.4, -15.3)], 5, 5.9, 157),
          slope([(3.6, -24.4), (27.3, -20.4), (26.85, -17.85), (3.6, -21.95)], 5, 5.9, 337)]
    # Windmill base
    p += [part(s.circle(-33.6, 2.2, 4.7), 0, 6.4, 2.7, 'cone')]
    # The engine house from the yard: stair block on the left, swept gable, pump house in front.
    mark = ['....###....',
            '##..###....',
            '##.#####...',
            '##.#####...',
            '#########..',
            '#.#######..',
            '#.#######..',
            '###########',
            '###########',
            '##.#.######',
            '##.#.######']
    o = [ring([(-13.3, -6.2), (-10.4, -6.2)] + apse[:6] + [(3.4, -12.9), (3.4, -19.5), (-20.4, -20), (-20.4, -24.7), (3.6, -24.4),
               (27.3, -20.4), (26.4, -15.3), (19, -16.7), (19, -12), (37.4, -12), (37.4, -3.7), (24.5, -3.6), (24.5, -.8),
               (11.5, 1.2), (11.5, 3.2), (3.4, 3.2), (-.4, 6.8), (-13.3, 6.8)]), s.circle(-33.6, 2.2, 4.7)]
    return {'o': o, 'p': p, 'v': 15, 'g': mark}
