"""Hohenhof, Stirnband 10, Hagen-Eppenhausen (Henry van de Velde, 1906-1908, for Karl Ernst Osthaus); the villa that
the Osthaus Museum keeps as its second site, not the museum building in the town centre.

Sources: OpenStreetMap's detailed mapping of the villa (way 133957593, name Hohenhof, architect Henry van de Velde, and
its building:parts 1084447820-1084447825, 133957570, the terrace 133957574 and the small service building 133957584),
whose outlines are kept here as they are; the photographs on Wikimedia Commons "Hagen - Hohenhof ex 30 ies.jpg" (the
entrance front from the forecourt), "Hagen - Hohenhof - 1.JPG" (the service wing and gatehouse from Stirnband),
"ex 05", "ex 07" and "ex 12" (the slate upper storey and eyebrow dormers), and the axonometric on the site's own
information board ("ex 04": an L-shaped house round a garden court with a terrace, a long low wing to the gate, a
small pavilion by the oval forecourt).
The house: a stone ground storey on a raised basement, a slate-hung upper storey, a tall slate mansard with eyebrow
dormers; the service wing and gatehouse: a stone ground storey and one storey in the roof, the gatehouse ending in a
round bay. No heights are published: all are estimated from the photographs (steps, doors, storeys): the house's stone
storey to 5.5 m, its eaves at 9 m, its roof to 14 m; the wing's eaves at 3.8 m, its ridge at 9 m; the gatehouse to 10 m;
the tall chimney shaft on the street side of the gatehouse to 12.5 m; the terrace 1.5 m; the pavilion 6.5 m.
Positions are metres east (e) and north (n) of the pin; `along` (chimneys only) runs east-north-east with the entrance
front, `out` runs square to it, toward the garden.
"""


def draw(h):
    s = h.site(80)
    part = h.part

    def ring(pts):
        r = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in pts]
        return r + [r[0]]

    def stack(e, n, w, d, base, top):
        a, o = s.of(ring([(e, n)])[0])
        return part(s.box(a - w / 2, a + w / 2, o - d / 2, o + d / 2), base, top)

    house = [(0.3, -11.6), (-1.0, -10.4), (-8.6, -11.7), (-8.4, -13.1), (-16.2, -14.5), (-18.1, -13.6), (-19.4, -5.8),
             (-19.3, -5.1), (-18.8, -4.6), (-17.9, -4.2), (-15.3, -3.6), (-12.4, -3.1), (-2.7, -1.3), (-2.3, -1.3),
             (-2.6, 0.2), (-0.2, 0.7), (2.3, 1.1), (2.6, -0.4), (7.8, 0.5), (8.5, -3.9), (10.1, -3.6), (12.2, -15.1),
             (10.7, -15.3), (11.0, -17.5), (11.4, -19.8), (9.7, -20.0), (10.0, -21.5), (2.5, -22.8), (2.2, -21.2),
             (1.9, -19.8)]
    west_arm = [(-8.4, -13.1), (-16.2, -14.5), (-18.1, -13.6), (-19.4, -5.8), (-19.3, -5.1), (-18.8, -4.6),
                (-17.9, -4.2), (-15.3, -3.6), (-12.4, -3.1), (-2.7, -1.3), (-1.0, -10.4), (-8.6, -11.7)]
    east_arm = [(11.0, -17.5), (10.8, -18.2), (10.3, -19.0), (9.6, -19.7), (8.8, -20.0), (2.2, -21.2), (1.9, -19.8),
                (0.3, -11.6), (-1.0, -10.4), (-2.7, -1.3), (-2.3, -1.3), (-2.6, 0.2), (-0.2, 0.7), (2.3, 1.1),
                (2.6, -0.4), (7.8, 0.5), (8.5, -3.9), (10.7, -15.3)]
    wing_ground = [(-13.1, -0.2), (-15.9, 16.0), (-14.3, 16.2), (-14.8, 18.8), (-15.6, 19.7), (-16.6, 19.9),
                   (-16.9, 22.0), (-17.2, 23.3), (-18.5, 24.0), (-20.8, 23.6), (-23.6, 23.2), (-24.4, 22.3),
                   (-23.3, 16.6), (-21.6, 16.8), (-21.3, 15.2), (-18.5, -1.1)]
    wing_roof = [(-13.1, -0.2), (-12.4, -3.1), (-11.7, -6.7), (-15.4, -7.4), (-17.2, -7.7), (-17.9, -4.2),
                 (-18.5, -1.1), (-21.3, 15.2), (-21.9, 18.4), (-16.4, 19.2), (-15.9, 16.0)]
    gatehouse = [(-15.9, 16.0), (-14.3, 16.2), (-14.8, 18.8), (-15.4, 22.3), (-16.9, 22.0), (-17.3, 24.1),
                 (-18.5, 24.0), (-20.8, 23.6), (-23.6, 23.2), (-24.5, 23.0), (-24.4, 22.3), (-23.3, 16.6),
                 (-23.0, 15.0), (-21.3, 15.2)]
    round_bay = [(-23.6, 23.2), (-23.4, 23.7), (-23.0, 24.2), (-22.1, 24.7), (-20.8, 24.9), (-20.2, 24.9),
                 (-19.4, 24.6), (-18.5, 24.0), (-18.6, 23.5), (-19.1, 23.0), (-19.9, 22.6), (-20.6, 22.5),
                 (-21.5, 22.4), (-22.7, 22.5)]
    terrace = [(-18.1, -13.6), (-19.8, -13.8), (-21.2, -15.4), (-18.0, -35.6), (-13.4, -34.9), (-13.7, -33.2),
               (-14.9, -32.4), (-16.8, -18.3), (-15.6, -16.7), (-4.4, -14.9), (-2.8, -15.8), (-1.8, -20.5),
               (1.9, -19.8), (0.3, -11.6), (-1.0, -10.4), (-8.6, -11.7), (-8.4, -13.1), (-16.2, -14.5)]
    pavilion = [(14.9, 28.2), (15.5, 24.7), (14.8, 23.6), (13.8, 23.5), (14.3, 20.7), (10.4, 19.9), (9.0, 27.2),
                (10.1, 28.8), (13.4, 29.4)]

    p = []
    # The house: the stone storey over the whole L, then the slate upper storey and mansard over each arm.
    p.append(part(ring(house), 0, 5.5))
    p.append(part(ring(west_arm), 5.5, 14.0, 5.0, 'mansard'))
    p.append(part(ring(east_arm), 5.5, 14.0, 5.0, 'mansard'))
    # Chimneys on the house's ridge.
    p.append(stack(-7.0, -7.5, 1.2, 0.9, 12.0, 15.6))
    p.append(stack(-14.0, -9.0, 1.2, 0.9, 12.0, 15.6))
    p.append(stack(5.0, -12.0, 1.2, 0.9, 12.0, 15.2))
    # The service wing toward the gate: a stone ground storey and a roof storey.
    p.append(part(ring(wing_ground), 0, 3.8))
    p.append(part(ring(wing_roof), 3.8, 9.0, 4.2, 'gabled'))
    # The gatehouse with its mansard, the round bay at its north end, and the tall shaft on its street side.
    p.append(part(ring(gatehouse), 3.8, 10.0, 4.5, 'mansard'))
    p.append(part(ring(round_bay), 3.8, 9.0, 2.0, 'pyramidal'))
    p.append(stack(-23.8, 15.6, 1.4, 1.0, 0, 12.5))
    # The terrace round the garden court, half a storey high.
    p.append(part(ring(terrace), 0, 1.5))
    # The small pavilion by the forecourt.
    p.append(part(ring(pavilion), 0, 6.5, 3.0, 'hipped'))

    # The ground covered: OpenStreetMap's outline of house and wing (way 133957593), the terrace and the pavilion.
    whole = [(8.5, -3.9), (10.1, -3.6), (12.2, -15.1), (10.7, -15.3), (11.0, -17.5), (11.4, -19.8), (9.7, -20.0),
             (10.0, -21.5), (2.5, -22.8), (2.2, -21.2), (1.9, -19.8), (0.3, -11.6), (-1.0, -10.4), (-8.6, -11.7),
             (-8.4, -13.1), (-16.2, -14.5), (-18.1, -13.6), (-19.4, -5.8), (-19.3, -5.1), (-18.8, -4.6), (-17.9, -4.2),
             (-18.5, -1.1), (-21.3, 15.2), (-21.6, 16.8), (-23.3, 16.6), (-24.4, 22.3), (-23.6, 23.2), (-20.8, 23.6),
             (-18.5, 24.0), (-17.2, 23.3), (-16.9, 22.0), (-16.6, 19.9), (-15.6, 19.7), (-14.8, 18.8), (-14.3, 16.2),
             (-15.9, 16.0), (-13.1, -0.2), (-12.4, -3.1), (-2.7, -1.3), (-2.3, -1.3), (-2.6, 0.2), (-0.2, 0.7),
             (2.3, 1.1), (2.6, -0.4), (7.8, 0.5)]
    o = [ring(whole), ring(terrace), ring(pavilion)]
    # Its mark: the entrance front, the mansard with its eyebrow dormers over the two storeys, the low wing to the right.
    mark = ['......#....',
            '..######...',
            '.#.##.##...',
            '#########..',
            '#########..',
            '#########.#',
            '###########',
            '###########',
            '##.####.###']
    # Seen from the forecourt to the north, as in the photographs: the camera looks south-south-east at the entrance front.
    return {'o': o, 'p': p, 'v': 165, 'g': mark}
