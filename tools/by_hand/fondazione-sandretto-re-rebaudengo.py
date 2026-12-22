"""Fondazione Sandretto Re Rebaudengo, Via Modane 16, Turin (Claudio Silvestrin, opened 2002).

A single long, flat-roofed box on the former Fergat industrial site in San Paolo, its long south-west face to the
public garden that runs to Via Modane. Published by the foundation: 133 m long, 21 m wide, 9 m tall, about 3,500 m2.
OpenStreetMap's outline (way 665912757) fits those figures closely (132.6 m by 20.8 m) and is used as it stands,
with the lower wing it maps at the south-east end. Sources: the foundation's figures, the Commons photograph
"Fondazione Sandretto Re Rebaudengo.jpg" (the plain pale south-west wall from the garden, logo and doors at ground)
and Esri aerial imagery (three long rooflight strips over the south-east galleries, a thinner strip and plant at the
north-west end, plant beside the rooflights, a lower roof south of the south-east end). The rooflight and plant
positions and heights, and the wing's 4.5 m, are estimates from the aerial view.
`along` runs from the bar's west corner south-east along the garden face (0 to 132.6); `out` runs square to it,
to the south-west: the bar lies from out = -20.8 (the car park side) to 0 (the garden face).
"""


def draw(h):
    s = h.site(119.5, 45.0575221, 7.6516643)
    part = h.part
    p = []
    # The galleries: one 133 by 21 m box, 9 m tall, flat roof.
    p.append(part(s.box(0, 132.6, -20.8, 0), 0, 9.0))
    # The lower wing at the south-east end, as OpenStreetMap maps it.
    p.append(part(s.ring([(117.0, 0), (134.0, 0), (134.4, 25.7), (117.6, 27.2)]), 0, 4.5))
    # Rooflights: three long strips over the south-east galleries, a thin one at the north-west end.
    for o0 in (-14.5, -10.8, -7.1):
        p.append(part(s.box(63, 112, o0, o0 + 2.6), 9.0, 9.9, 0.9, 'gabled'))
    p.append(part(s.box(18, 60, -4.5, -2.5), 9.0, 9.7))
    # Plant on the roof.
    p.append(part(s.box(112, 118, -16, -7), 9.0, 11.2))
    p.append(part(s.box(22, 40, -15, -8), 9.0, 10.6))
    p.append(part(s.box(44, 52, -14, -9), 9.0, 10.4))
    o = s.ring([(0, 0), (0, -20.8), (132.6, -20.8), (134.4, 25.7), (117.6, 27.2), (117.0, 0)])
    # Its mark: the long blank wall seen from the garden, the doors at its foot.
    mark = ['...........',
            '...........',
            '...........',
            '...........',
            '...........',
            '###########',
            '###########',
            '###########',
            '#.###.###.#',
            '#.###.###.#',
            '###########']
    # Seen from the garden, as in the photograph: the camera looks north-east at the south-west face.
    return {'o': [o], 'p': p, 'v': 30, 'g': mark}
