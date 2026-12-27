"""Nairobi Gallery (the old Provincial Commissioner's office), Kenyatta Avenue at Uhuru Highway, Nairobi: a one-storey
grey stone building of 1913 by C. Rand Ovary (so spelled on Wikipedia; the date is also carved over the door), with two
wings at a right angle and, on the street corner between them, a hollow entrance front with an arched porch.

Sources: photographs on Flickr of the entrance front (two), the porch, the domed hall inside, and the avenue front seen
from across the road; Esri from above; OpenStreetMap (way 434721209).
OpenStreetMap maps an L of the right size that leaves out the entrance corner and fills in the back. The plan here is
traced from the aerial view, about 1 m, and moved 3.5 m east and 1.5 m south to sit with OpenStreetMap's streets (the
shift comes from comparing the two on the outer walls). Estimated: all heights, from the avenue front's 18 m length in
the photograph (cornice about 4 m, parapet 5.3 m, attic over the porch 6.7 m). The west wing's front could not be seen
from the ground; it is drawn as the twin of the avenue front because both show the same strip from above. The inner dome
does not show outside: a low red roof stands over the hall. The dark roof behind, by Nyayo House, is left out.

`along` runs across the entrance front from the avenue side to the highway side, bearing 201, 0 at the door; `out` is the
way the porch faces (west-north-west). The wings run back at 45 degrees from the ends of the front (along -7.6 and 7.6).
"""
F, G = 0.69, 0.724


def draw(h):
    s = h.site(201, h.pin[0] + 4.1 / 111320, h.pin[1] - 11.7 / 111292)
    part = h.part
    p = []

    def wing(side, t0, t1, d0, d1, base, top, roof=0, shape=''):
        """A box in a wing: t along its street front from the entrance end, d in from that front."""
        pts = [(side * (7.6 + t * F - d * G), -t * G - d * F) for t, d in ((t0, d0), (t1, d0), (t1, d1), (t0, d1))]
        p.append(part(s.ring(pts), base, top, roof, shape))

    for side in (-1, 1):
        wing(side, 0, 18, 2.4, 10.4, 0, 4.0)                    # rooms
        wing(side, 0, 4.2, 0, 2.4, 0, 4.0)                      # the solid bays at both ends of the veranda
        wing(side, 13.8, 18, 0, 2.4, 0, 4.0)
        wing(side, 4.2, 13.8, 0.1, 2.4, 0, 0.5)                 # veranda floor
        for t in (4.6, 7.3, 7.9, 10.1, 10.7, 13.4):             # its columns, in pairs
            wing(side, t - 0.2, t + 0.2, 0.3, 0.7, 0.5, 3.6)
        wing(side, 4.2, 13.8, 0.1, 2.4, 3.6, 4.0)
        wing(side, -0.2, 18.3, -0.3, 10.6, 4.0, 4.3)            # cornice
        wing(side, 0, 18, 0, 0.4, 4.3, 5.3)                     # parapet
        wing(side, 17.6, 18, 0.4, 10.4, 4.3, 5.3)
        wing(side, 1.0, 17.4, 3.0, 10.2, 4.3, 5.2, 0.9, 'hipped')
    wing(1, 6, 18, 10.4, 13.5, 0, 3.8)                          # a lower strip along the back of the west wing
    p.append(part(s.box(-5.5, 3.7, -20.0, -7.0), 0, 4.3))       # rooms in the angle behind the hall
    # The entrance front: end bays, then hollow quarter circles back to the porch.
    half = [(-7.6, 0), (-4.7, 0)] + [(-4.6, -0.7), (-4.1, -1.3), (-3.4, -1.65), (-2.6, -1.7)]
    front = half + [(-a, o) for a, o in reversed(half)]
    p.append(part(s.ring(front + [(0, -8.0)]), 0, 4.0))
    p.append(part(s.ring([(a, o + 0.3) for a, o in front] + [(0, -8.0)]), 4.0, 4.3))
    p.append(part(s.ring(half + [(a, o - 0.4) for a, o in reversed(half)]), 4.3, 5.3))
    right = [(-a, o) for a, o in half]
    p.append(part(s.ring(right + [(a, o - 0.4) for a, o in reversed(right)]), 4.3, 5.3))
    # The porch: floor, clustered columns, their entablatures, the segmental arch over them and the scrolled attic.
    p.append(part(s.box(-2.8, 2.8, -1.7, 1.2), 0, 0.3))
    for side in (-1, 1):
        for a, o in ((1.75, 0.7), (2.4, 0.7), (2.4, -0.1)):
            p.append(part(s.circle(side * a, o, 0.23, 10), 0.3, 3.2))
        p.append(part(s.box(min(side * 1.4, side * 2.8), max(side * 1.4, side * 2.8), -1.7, 1.1), 3.2, 4.0))
    for w, z0, z1 in ((2.9, 4.0, 4.3), (2.4, 4.3, 4.65), (1.7, 4.65, 4.95), (0.9, 4.95, 5.15)):
        p.append(part(s.box(-w, w, -1.7, 1.3), z0, z1))
    p.append(part(s.box(-2.7, 2.7, -2.5, -1.7), 4.3, 5.7))
    p.append(part(s.box(-1.9, 1.9, -2.5, -1.7), 5.7, 6.7))
    # The low roof over the round hall.
    p.append(part(s.circle(0, -8.2, 4.4, 8), 4.3, 6.8, 1.6, 'pyramidal'))
    mark = ['...#####...',
            '...#####...',
            '#.#######.#',
            '####...####',
            '###.....###',
            '#.##...##.#',
            '#.##...##.#',
            '#.##...##.#',
            '###########']
    w = lambda side, t, d: (side * (7.6 + t * F - d * G), -t * G - d * F)
    o = [(-2.8, 1.2), (2.8, 1.2), (2.8, -1.7), (4.6, -0.7), (4.7, 0), (7.6, 0), w(1, 18, 0), w(1, 18, 13.5), w(1, 6, 13.5),
         (3.7, -20.0), (-5.5, -20.0), (-5.5, -12.6), w(-1, 18, 10.4), w(-1, 18, 0), (-7.6, 0), (-4.7, 0), (-4.6, -0.7), (-2.8, -1.7)]
    # From the street corner, looking at the porch.
    return {'o': [s.ring(o)], 'p': p, 'v': 111, 'g': mark}
