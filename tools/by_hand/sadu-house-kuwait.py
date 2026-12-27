"""Sadu House (Beit Al Sadu), Arabian Gulf Street, Kuwait City: the courtyard house of Yousef Al Marzouq, 1936,
restored 2006 (dates from the house's own website; another listing gives 1929).

A low white house of one tall storey over a stone-faced plinth, closed to the street, its rooms ranged about courts; two
of the courts are roofed with glass. The sea front has a cusped porch and a brick portal, each under a small round
balcony, a white pierced balustrade along the roof and stubby square roof towers behind it.

OpenStreetMap maps the whole block as one building. The south and west of it are Bait Al-Bader and its yards, another
house, and are left out: the boundary drawn here is the change of roof on the satellite view, and the area it encloses
agrees with a published floor area of about 1,060 square metres.

Measured: the plan, courts and glass roofs, from satellite imagery (Esri). Estimated from photographs, by the height of a
person on the steps: roof 7.2 m, balustrade 8 m, towers 9.6 m. The places of the porch, portal and front towers are scaled
from a straight-on photograph; the farther ones are less sure. Seen: the sea front, the north corner, from above.

`along` runs north-east with the sea front (bearing 48), `out` runs inland; 0, 0 is the north corner, on the street.
"""


def draw(h):
    s = h.site(48.2, 29.374831, 47.967284)
    part, box = h.part, s.box
    p = []
    outline = [(-42.8, 0), (0, 0), (-3.5, 35.9), (-22, 31.3), (-35.3, 30.4), (-43.6, 22.2)]
    # The ranges about the courts.
    H = 7.2
    for ring in ([(-42.8, 0), (0, 0), (-.5, 5.3), (-42.9, 5.3)],                  # the sea front
                 [(-6, 5.3), (-.5, 5.3), (-3.5, 35.9), (-7.5, 34.9)],              # the north-east side
                 [(-19, 12), (-6, 12), (-6.5, 18), (-19, 18)],
                 [(-20, 5.3), (-15.5, 5.3), (-15.5, 12), (-19, 12), (-19, 18.5), (-20, 18.5)],
                 [(-20.5, 18), (-19.2, 18), (-19.2, 27), (-7.5, 27), (-7.5, 34.9), (-22, 31.3), (-22.5, 24)],
                 [(-42.9, 5.3), (-33.3, 5.3), (-33.3, 15.8), (-43.3, 15.8)],
                 [(-33.3, 13.5), (-20, 13.5), (-20, 18.5), (-33.3, 18.5)],
                 [(-35, 15.8), (-30, 15.8), (-30, 23.5), (-35, 23.5)],
                 [(-43.6, 22), (-33, 22), (-33, 30.5), (-35.3, 30.4), (-43.6, 22.2)]):
        p.append(part(s.ring(ring), 0, H))
    p.append(part(box(-33.2, -22.3, 23, 30.7), 0, 7.6))
    # The two courts under glass, and the wall that closes the small south-west court.
    p.append(part(box(-33.3, -20, 5.3, 13.5), 0, 6.4))
    p.append(part(box(-32.8, -20.6, 7.8, 13.2), 6.4, 7.8))
    p.append(part(box(-19.2, -7.5, 18, 27), 0, 6.6))
    p.append(part(box(-18.8, -7.9, 18.4, 26.6), 6.6, 8.1))
    p.append(part(box(-43.6, -43, 15.8, 22), 0, H))
    # The balustrade on the street, and the blank parapet round the corner.
    p.append(part(box(-42.8, -.4, 0, .35), H, 8))
    p.append(part(s.ring([(-.4, 0), (0, 0), (-3.5, 35.9), (-3.9, 35.9)]), H, 8.1))
    # The porch and the portal: steps, columns, the round balcony over each.
    for a, r in ((-10.5, 2.2), (-26.5, 1.9)):
        p.append(part(box(a - r, a + r, -1.5, 0), 0, 1.5))
        p.append(part(s.ring([(a - r, 0), (a - r * .75, -1.2), (a + r * .75, -1.2), (a + r, 0)]), 6.6, 8.2))
        for d in (-1, 1):
            p.append(part(s.circle(a + d * (r - .3), -.4, .35, 10), 0, 6.6))
    # The roof towers, each with a slab on top.
    for a in (-5, -16.3, -22, -31.5):
        p.append(part(box(a - 1, a + 1, 1.6, 3.4), H, 9.3))
        p.append(part(box(a - 1.2, a + 1.2, 1.4, 3.6), 9.3, 9.6))
    # The sea front: balustrade and towers over the porch.
    mark = ['.##.....##.',
            '.##.###.##.',
            '###########',
            '###########',
            '####...####',
            '#.#.....#.#',
            '#.#.....#.#',
            '###.....###',
            '###########']
    return {'o': [s.ring(outline)], 'p': p, 'v': 165, 'g': mark}
