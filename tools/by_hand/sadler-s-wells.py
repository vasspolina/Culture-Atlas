"""Sadler's Wells, Rosebery Avenue, Clerkenwell (RHWL Architects with Nicholas Hare Architects, opened October 1998,
on the frame of the 1931 theatre).

From photographs on Wikimedia Commons ("Sadler's Wells Theatre (September 2015).jpg", "Sadler's Wells theatre, London,
July 2025.jpg", "Sadlers Wells front 2005.jpg", geograph 397013, 3369653 and 3189359), Esri aerial imagery, and
OpenStreetMap's outline (way 98992534, "Sadler's Wells", 5 levels), which is kept as the ground. The building is seen
from Rosebery Avenue: at the south corner, where Arlington Way meets the avenue, a brick corner block whose tall slotted
brick fin stands at the street; then the four-storey glass foyer; then a long brick range with tall windows, all three
under a glazed lean-to roof; behind them the auditorium, and the fly tower, clad in grey metal panels, set back near
the north end; the Lilian Baylis Studio wing runs north behind the Rosebery Avenue terrace. No heights are published:
all are estimates from the photographs, counting storeys (the brick range about 16.5 m, the fin about 24 m, the fly
tower about 27 m). The fly tower's place and size (about 19 by 25 m, turned some 8 degrees from the avenue, like the
old theatre's frame) are read from the aerial view and the step OpenStreetMap's outline makes round it.
`along` runs up Rosebery Avenue to the north-east from the pin; `out` runs from the back (Arlington Way) toward the
avenue; the street front is at out = 12.7 to 15.6, the corner on Arlington Way at along = -51.3.
"""


def draw(h):
    s = h.site(33)
    part = h.part
    p = []
    # The ground, as OpenStreetMap maps it, in along/out of the pin.
    outline = [(15.2, 15.6), (3.0, 12.6), (-32.1, 12.8), (-41.1, 10.6), (-51.3, 7.9), (-33.0, -14.1), (-22.5, -16.7),
               (-1.8, -11.8), (0.5, -21.0), (-0.1, -22.7), (34.5, -33.7), (39.0, -20.6), (40.1, -16.8), (49.7, -20.4),
               (51.5, -14.7), (53.2, -9.7), (49.8, -8.6), (50.9, -6.2), (52.3, -6.1), (52.2, -3.9), (23.6, -8.7),
               (23.2, -1.7), (22.2, 7.0), (17.6, 6.4)]
    o = s.ring(outline)
    # The corner block on Arlington Way: five storeys, its roof falling away from the avenue, in steps.
    p.append(part(s.ring([(-51.3, 7.9), (-41.1, 10.6), (-40.0, 2.0), (-44.5, 0.4)]), 0, 20.0))
    p.append(part(s.ring([(-44.5, 0.4), (-40.0, 2.0), (-38.5, -7.5), (-36.5, -10.0), (-41.0, -4.5)]), 0, 17.5))
    p.append(part(s.ring([(-41.0, -4.5), (-36.5, -10.0), (-33.0, -14.1), (-37.5, -8.9)]), 0, 15.0))
    # The fin at the street corner, taller than everything near it, its top falling toward the back.
    p.append(part(s.box(-41.6, -39.4, 7.5, 11.0), 0, 24.0))
    p.append(part(s.box(-41.2, -39.4, 3.5, 7.5), 0, 22.0))
    # The glass foyer: four storeys to a dark band, then the glazed lean-to rising back to the auditorium.
    p.append(part(s.ring([(-39.4, 11.0), (-32.1, 12.8), (-22.0, 12.8), (-22.0, 4.5), (-39.4, 3.5)]), 0, 16.5))
    p.append(part(s.box(-39.4, -22.0, 1.0, 7.5), 16.5, 18.5))
    # The brick range on the avenue, with the same lean-to along its top.
    p.append(part(s.ring([(-22.0, 12.8), (3.0, 12.6), (15.2, 15.6), (17.6, 6.4), (-22.0, 5.0)]), 0, 16.5))
    p.append(part(s.ring([(-22.0, 9.0), (16.5, 10.6), (17.4, 7.0), (-22.0, 5.0)]), 16.5, 18.5))
    # Behind them the auditorium, and the dressing rooms and stores along Arlington Way.
    p.append(part(s.ring([(-38.5, 5.0), (8.0, 5.0), (8.0, -12.5), (-1.8, -11.8), (-22.5, -16.7), (-33.0, -14.1),
                          (-38.5, -7.5)]), 0, 15.0))
    p.append(part(s.ring([(-32.0, 4.5), (6.0, 4.5), (6.0, -11.0), (-22.0, -13.5), (-30.0, -10.5)]), 15.0, 20.0))
    # The fly tower, a little turned from the avenue, set back behind the brick range.
    t = h.site(41, *reversed(s.at(14.5, -3.5)))
    p.append(part(t.box(-9.5, 9.5, -12.5, 12.5), 0, 27.0))
    # The Lilian Baylis Studio wing to the north, behind the terrace on the avenue.
    p.append(part(s.ring([(-1.8, -11.8), (0.5, -21.0), (-0.1, -22.7), (34.5, -33.7), (39.0, -20.6), (40.1, -16.8),
                          (49.7, -20.4), (51.5, -14.7), (53.2, -9.7), (52.2, -3.9), (23.6, -8.7), (8.0, -12.5)]), 0, 13.0))
    # Its mark: the fin, the glass foyer, the brick range, and the fly tower behind.
    mark = ['.......####',
            '.......####',
            '.#.....####',
            '.#.....####',
            '.##########',
            '.#.....#..#',
            '.#.....#..#',
            '.#.....####',
            '.#.....#..#',
            '.#.....####',
            '###########']
    # Seen from Rosebery Avenue near the corner, as in the photographs: the camera looks north-west at the front.
    return {'o': [o], 'p': p, 'v': 320, 'g': mark}
