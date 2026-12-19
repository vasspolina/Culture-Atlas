"""Castillo de San Pedro de la Roca (El Morro), Santiago de Cuba (Giovanni Battista Antonelli; built 1638 to 1700,
repaired after the 1766 earthquake to plans by Agustín Crame; UNESCO World Heritage Site 1997).

The fortress climbs the headland on the east side of the mouth of Santiago Bay in terraces: a land front on the summit
(two bastions, a deep dry moat crossed by an arched bridge, a ravelin beyond), the citadel and its courts stepping down
the north and west faces, a pointed bastion terrace below them, a long battery down the slope and a battery at the
water's edge. Spanish Wikipedia describes the plan as a spearhead pointing to the sea.
Sources: Esri World Imagery at zoom 19 (every position below is read off it, in metres east and north of the pin);
OpenStreetMap relation 20345825, which outlines the castle only roughly and leaves out the land front and moat, so it is
not used; the English and Spanish Wikipedia articles (Antonelli, 1638 to 1700, four main levels); and Wikimedia Commons
photographs: the citadel above the rock from below ("Castillo de San Pedro de la Roca.jpg", "Santiago de Cuba - El
Moro - panoramio.jpg"), the land-front bastion and moat ("El Morro in Santiago de Cuba.jpg", "Castillo San Pedro
(UNESCO) - panoramio.jpg"), the land front seen across the glacis ("El Morro 1.jpg") and the fortress from the channel
in 1898 ("Santiago de Cuba - Morro Castle (1898).jpg").
No height is published. The real tiers stand on a rock some 60 m high, which the flat map cannot show, so the heights
here are estimates that keep the order the photographs show, each tier above the one below it: the sea battery 3 m,
the slope battery 5 m, the bastion terrace 8 m, the courts 7 to 11 m, the citadel 15 m, the land front 16 m (its
walls as seen from the moat floor), sentry boxes with small domes on the corners.
`along` runs east, `out` runs south; the frame stands at the record's pin, which lies on the scrub some 60 m south of
the walls (the castle's middle is about 19.9686, -75.8703).
"""


def draw(h):
    s = h.site(90)
    part = h.part

    def ring(pts):            # (east, north) in metres from the pin
        return s.ring([(e, -n) for e, n in pts])

    def turret(e, n, base):   # a garita: a small round box with a domed cap
        return part(s.circle(e, -n, 1.1, 16),base, base + 3.0, 0.9, 'dome')

    p = []
    # The land front on the summit: the north bastion, the curtain over the moat, the south bastion, and the rampart
    # walk along the curtain.
    land = [(-25.3, 86), (-4.6, 94.3), (12.5, 103), (9.6, 80), (2, 80), (2, 52), (10, 49.7),
            (12.8, 31.2), (1, 25), (-18.6, 35.5), (-13, 44), (-13, 80), (-25.3, 80)]
    p.append(part(ring(land), 0, 16.0))
    p.append(part(ring([(-3, 50), (2, 50), (2, 82), (-3, 82)]), 16.0, 17.5))
    # The arched bridge across the moat, from the gate to the ravelin, and the ravelin itself.
    p.append(part(ring([(2, 65.5), (13, 65.5), (13, 70), (2, 70)]), 0, 12.0))
    p.append(part(ring([(13, 79), (24, 66), (13, 54)]), 0, 5.0))
    # The citadel's courts below the land front to the west, and the lower terrace on their south side.
    p.append(part(ring([(-28, 80), (-13, 80), (-13, 50), (-17, 50), (-29, 66)]), 0, 11.0))
    p.append(part(ring([(-31, 60), (-21, 41), (-13, 44), (-13, 50), (-17, 50), (-29, 64)]), 0, 7.0))
    # The citadel over the north cliff, the tall crenellated block of the photographs, and its lower court to the south.
    p.append(part(ring([(-37, 94), (-27, 92), (-25.3, 86), (-25.3, 80), (-37, 80)]), 0, 15.0))
    p.append(part(ring([(-37, 80), (-28, 80), (-29, 61), (-37, 61)]), 0, 10.0))
    # The pointed bastion terrace below, aimed at the harbour mouth.
    p.append(part(ring([(-58, 79.5), (-40, 93.5), (-37, 92), (-37, 61), (-44, 57), (-50, 60), (-46, 69)]), 0, 8.0))
    # Down the slope: the long battery, and the battery at the water's edge.
    slope = [(-98, 82), (-77.6, 90), (-79, 74), (-58, 34), (-66, 35)]
    p.append(part(ring(slope), 0, 5.0))
    sea = [(-131, 78), (-121, 85), (-117, 78), (-103, 63), (-108, 59), (-122, 66), (-130, 70)]
    p.append(part(ring(sea), 0, 3.0))
    # Sentry boxes on the corners: the two land-front bastions, the citadel's north-west corner, the bastion's point.
    p.append(turret(10.8, 100.5, 16.0))
    p.append(turret(11.0, 32.5, 16.0))
    p.append(turret(-35.5, 92.5, 15.0))
    p.append(turret(-56.0, 79.8, 8.0))

    outline = [(-58, 79.5), (-40, 93.5), (-37, 94), (-27, 92), (-25.3, 86), (-4.6, 94.3), (12.5, 103),
               (9.6, 80), (13, 79), (24, 66), (13, 54), (10, 49.7), (12.8, 31.2), (1, 25), (-18.6, 35.5), (-21, 41),
               (-31, 60), (-44, 57), (-50, 60), (-46, 69)]
    # Its mark: the fortress seen from the channel, terraces climbing to the citadel, sentry boxes on the corners.
    mark = ['........#..',
            '....#..###.',
            '....#######',
            '..#.#######',
            '..#########',
            '.##########',
            '###########']
    # Seen from the harbour mouth, as in the photographs from the channel: the camera looks east-north-east.
    return {'o': [ring(outline), ring(slope), ring(sea)], 'p': p, 'v': 70, 'g': mark}
