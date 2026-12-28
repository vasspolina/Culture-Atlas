"""International Cultural Centre (MCK), Rynek Glowny 25, Krakow: the Ravens House (Kamienica Pod Krukami), a town house on
the main square made in the nineteenth century out of two medieval ones, the centre's seat since 1991. The restaurant on
the ground floor gives way to the centre's own bookshop and cafe in the works of 2026, so the whole house is the museum's.

A broad front of four storeys and seven bays, a full-width balcony over the arcade, and behind it a deep house: a low roof
rising from the square to a steeper crown, a long slope down to the back, a glass-roofed middle block beside a small court,
and the annex with the glazed Panoramic Hall across the end of the plot.

Sources: OpenStreetMap way 39365397 for the side walls and the front (it agrees with the lidar; its small bumps along the
front, the arcade's half-columns, are left out); the Polish state surface model (0.5 m lidar, geoportal.gov.pl) for every
roof; the state aerial for the back part, which leans about 2 m to the south; photographs of the front (odtur.pl, MCK, the
press) and of the hall's glass roof.

Measured, above the pavement at the front (210.46 m above sea): front eaves 20.2 m (a frontal photograph scaled by the
width of the house gives the same), crown 24.9, back eaves 19.6, middle block 19.8, court roof 8.8, annex 21.9 to 23.3.
Estimated from photographs: the balcony (top 5.4 m, about 1.2 m deep). Left out: fire walls, chimneys and plant on the
roofs, and the balustrade. The open steel lattice over the annex's east bays is drawn as part of its roof. The front is to be
restored in the works, not altered.

`along` runs east-south-east (bearing 117.4) along the front; `out` runs from the square into the plot.
"""

B = 117.4


def draw(h):
    s = h.site(B, 50.06114, 19.93573)
    part = h.part

    def left(o):            # the side walls: the plot narrows and leans a little towards the back
        return -9.6 - 1.7 * (o + 6.7) / 38.4

    def right(o):
        return 11.5 - 1.7 * (o + 6.7) / 47.3

    def across(o0, o1):
        return s.ring([(left(o0), o0), (right(o0), o0), (right(o1), o1), (left(o1), o1)])

    def slope(o0, o1, base, z0, z1):
        """A strip across the plot whose roof goes from z0 at o0 to z1 at o1."""
        q = part(across(o0, o1), base, max(z0, z1), abs(z1 - z0), 'skillion')
        q[5] = (B + (90 if z1 < z0 else 270)) % 360      # the way it falls
        return q

    p = [
        # The front house: walls to the front eaves, the low front slope, the steeper crown, its back.
        part(across(-6.7, 9.6), 0, 20.2),
        slope(-7.0, 3.2, 20.2, 20.2, 22.7),
        slope(3.2, 6.4, 20.2, 22.7, 24.9),
        slope(6.4, 9.6, 20.2, 24.9, 23.4),
        # Its back slope, down to the court.
        slope(9.6, 18.7, 0, 22.6, 19.6),
        # The balcony over the arcade.
        part(s.box(-9.5, 11.4, -7.9, -6.7), 5.0, 5.4),
        # The middle block under glass, and the court beside it.
        part(s.ring([(-6.2, 18.7), (right(18.7), 18.7), (right(31.2), 31.2), (left(31.2), 31.2), (left(28.4), 28.4),
                     (-6.2, 28.4)]), 0, 19.8),
        part(s.ring([(left(18.7), 18.7), (-6.2, 18.7), (-6.2, 28.4), (left(28.4), 28.4)]), 0, 8.8),
        # The annex: the Panoramic Hall and the lower strip along its west side.
        slope(31.2, 41.0, 0, 21.0, 20.4),
    ]
    q = part(s.ring([(-9.6, 31.7), (right(31.7), 31.7), (right(41.0), 41.0), (-9.6, 41.0)]), 0, 23.3, 1.4, 'skillion')
    q[5] = (B + 90) % 360
    p.append(q)
    g = ['.#########.',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#']
    return {'o': [across(-6.7, 41.0)], 'p': p, 'v': 207, 'g': g}
