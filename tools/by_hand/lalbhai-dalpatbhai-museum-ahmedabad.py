"""Lalbhai Dalpatbhai Museum, Ahmedabad (Balkrishna Doshi, opened 1984).

A U of exposed concrete round a paved deck: blank panelled upper walls overhang a recessed ground floor, and a narrower
roof with a continuous strip of windows under it stands on top. A footbridge crosses the deck to the older Institute of
Indology, the pillared building to the north. That is a separate building of the same campus and is not drawn.

The plan is read from three dated Esri satellite pictures; OpenStreetMap has the same U about 4 m too far west.
Photographs seen: the west entrance front, the court side from the footbridge, and the court from the lower garden. No published
height was found: the levels (floor 0.8 m, overhang 3.4 m, wall top 7.0 m, upper roof 8.7 m) are estimated from the entrance
steps and storeys in the photographs. The sloping slabs along the south foot of the building, seen only from above, are
left out.
`along` runs east (81.5 degrees), `out` south, away from the court.
"""


def draw(h):
    s = h.site(81.5, 23.03325, 72.55008)
    part, box = h.part, s.box

    def u(a0, a1, a2, a3, o0, o1, o2):
        """A U open to the north: outer sides a0 and a3, inner sides a1 and a2, ends at o0, court wall o1, back o2."""
        return s.ring([(a0, o0), (a1, o0), (a1, o1), (a2, o1), (a2, o0), (a3, o0), (a3, o2), (a0, o2)])

    p = [part(box(-10.0, 21.0, -7.5, 3.2), 0, 0.8),                             # the paved deck of the court
         part(u(-23.0, -10.0, 20.5, 34.5, -9.0, 3.2, 17.0), 0, 0.8),            # the floor it stands on
         part(u(-20.5, -12.5, 23.0, 33.5, -6.0, 5.4, 16.4), 0.8, 3.4),          # the ground floor, set back
         part(u(-23.0, -10.0, 20.5, 34.5, -9.0, 3.2, 17.0), 3.4, 7.0),          # the overhanging walls
         part(u(-19.0, -12.2, 25.0, 32.0, -7.0, 6.2, 12.4), 7.0, 8.1),          # the strip of windows
         part(u(-19.6, -11.6, 24.4, 32.6, -7.5, 5.6, 13.0), 8.1, 8.7),          # the upper roof
         part(box(-25.2, -23.0, -4.0, 5.0), 0, 6.6),                            # the stepped-out wall beside the entrance
         part(box(-23.0, -20.5, 5.0, 16.0), 0.8, 3.4),
         part(box(-25.0, -23.0, 9.0, 11.6), 0, 3.0),
         part(s.circle(-11.0, -3.0, 2.2, 20), 3.4, 7.0),                        # the rounded bays on the court's corners
         part(s.circle(21.5, -3.0, 2.2, 20), 3.4, 7.0)]
    for i in range(5):                                                          # the entrance steps
        p.append(part(box(-26.6 + i * 0.4, -23.0, -9.0, -4.6), i * 0.16, (i + 1) * 0.16))
    # Posts along the strip of windows on the court side.
    for i in range(7):
        a = -11.8 + i * 6.05
        p.append(part(box(a - 0.25, a + 0.25, 4.6, 6.2), 7.0, 8.1))
    p.append(part(box(5.3, 7.7, -18.5, -7.5), 0.1, 0.8))                         # the footbridge
    mark = ['.#########.',
            '.#.#.#.#.#.',
            '###########',
            '###########',
            '####...####',
            '###########',
            '.#########.',
            '...........',
            '###########']
    outline = [s.ring([(-23, -9), (-10, -9), (-10, -7.5), (20.5, -7.5), (20.5, -9), (34.5, -9), (34.5, 17), (-23, 17), (-23, 11.6),
                       (-25.2, 11.6), (-25.2, -4), (-23, -4)])]
    return {'o': outline, 'p': p, 'v': 150, 'g': mark}
