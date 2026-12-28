"""Ashley Gibson Barnett Museum of Art (once the Polk Museum of Art), Lakeland, Florida: brick blocks with a vaulted canopy, and the
white wing with a glass hall opened in January 2025.

Measured: the brick building, from the open USGS laser survey of 2018 (FL_Peninsular_FDEM_Polk_2018), read in this frame: galleries
13.0 m, front rooms with the round bay 8.5 m, canopy 7.2 m.
Worked out from photographs: the white wing and the glass hall are newer than the survey. Their front corners and heights come from
three photographs solved together with the measured brick corners: white wing 14.7 m (within about 0.3 m), glass hall 12.7 m, front
corners within about a metre.
Estimated: how far back the white wing and the glass hall reach. They are drawn up to the wall of the brick galleries, which agrees
with the published 14,000 square feet on two floors. The canopy's columns and the height where its vault springs come from photographs.
The plan was not compared with OpenStreetMap or an aerial picture, so it may sit about a metre off the map.

`along` runs east, `out` runs south; the zero is 28.0374, -81.9481, at the back of the building. Heights are above the drive in front
of the canopy; at the white wing the ground lies 0.9 m lower.
"""


def draw(h):
    s = h.site(90, 28.0374, -81.9481)
    p = []
    add = lambda pts, base, top: p.append(h.part(s.ring(pts), base, top))
    galleries = [(-36.7, -10.4), (-23.6, -10.4), (-23.6, -25), (-25.2, -26), (-25.2, -41.8), (-23.6, -44.4), (-23.6, -47.9), (-2.8, -47.9),
                 (-2.8, -43), (1.5, -43), (1.5, -5), (-11.3, -5), (-11.3, -3.2), (-18.9, -3.2), (-18.9, 3.9), (-36.7, 3.9)]
    add(galleries, 0, 13)
    add([(-36.7, 3.9), (-38.6, 5), (-39.8, 6.7), (-40.2, 8.5), (-39.8, 10.4), (-38.6, 11.9), (-37, 12.3), (-31.7, 12.3), (-31.7, 21.6),
         (-35.3, 21.6), (-35.4, 31.2), (-26.5, 31.2), (-26.4, 28), (-23.6, 24.9), (1.6, 24.9), (1.6, -5), (-11.3, -5), (-11.3, -3.2),
         (-18.9, -3.2), (-18.9, 3.9)], 0, 8.5)
    # the canopy: a half-round vault on two brick columns
    p.append(h.part(s.box(-45.4, -31.7, 13.7, 19.3), 4.8, 7.25, 2.4, 'round'))
    for a in (-42.3, -36):
        p.append(h.part(s.circle(a, 16.5, .7, 12), 0, 4.8))
    # the wing of 2025
    white = [(-42.7, -21.1), (-43.8, -53), (-23.6, -53), (-23.6, -44.4), (-25.2, -41.8), (-25.2, -26), (-23.6, -25), (-23.6, -21.1)]
    add(white, 0, 14.7)
    add([(-39, -21.1), (-23.6, -21.1), (-23.6, -10.4), (-31, -10.4), (-31, -15.3), (-39, -15.3)], 0, 12.7)
    o = s.ring([white[0], white[1], white[2], (-23.6, -47.9), (-2.8, -47.9), (-2.8, -43), (1.5, -43), (1.6, 24.9), (-23.6, 24.9), (-26.4, 28),
                (-26.5, 31.2), (-35.4, 31.2), (-35.3, 19.3), (-45.4, 19.3), (-45.4, 13.7), (-37, 13.7), (-37, 12.3), (-38.6, 11.9),
                (-40.2, 8.5), (-38.6, 5), (-36.7, 3.9), (-36.7, -10.4), (-31, -10.4), (-31, -15.3), (-39, -15.3), (-39, -21.1)])
    return {'o': [o], 'p': p, 'v': 75, 'g': [
        '####.......',
        '####.###...',
        '####.###...',
        '########...',
        '########.##',
        '###########',
        '###########',
        '###########']}
