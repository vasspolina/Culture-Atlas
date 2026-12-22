"""Trapholt, Kolding (Boje Lundgaard and Bente Aude, competition 1982, opened 1988; round furniture wing 1996,
Lundgaard & Tranberg).

The museum is one long white wall, the "museum street" under a barrel vault, which follows the slope from the entry
court down towards Kolding Fjord. White galleries hang off its west side, square rooms turned 45 degrees and stepped
in height, so the side seen from the sculpture park is a zigzag of flat-topped white walls. At the north end, joined
by a short neck, stands the round 1996 wing with its spiral ramp and domed roof with an oculus. East of the street are
a low glazed pavilion with round rooflights and, to the south-east, the old brick house of the estate under brown
tiled roofs.

Sources: OpenStreetMap way 105973493 ("Trapholt Museet", start_date 1988), whose outline matches the published plan
and is kept here as `o`; Esri aerial imagery (the spine's dark roof strip, the rotunda's dome and oculus, the pavilion's
rooflights, the house's tiled roofs); photographs on archiweb.cz (Petr Smidek, 2012: park side, entry court, museum
street, rotunda interior, plan) and Wikimedia Commons (entrance arch, the museum street, the rotunda's ramps). No
heights are published: every height here is estimated from the photographs (gallery walls about 5 to 7 m, the street's
vault a little higher, the rotunda three ramp levels and a dome). The galleries, neck and pavilion are closed through
the street's footprint, which stands taller and hides the overlap. The plan follows the mapped outline; the street's
line and its 5 m width come from the aerial view.

Frame: bearing 0 at the pin, so `along` is metres north and `out` metres east of the pin; written below as (east,
north). The pin lies on the museum street.
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    o = ring([(-13.0, 48.2), (-11.2, 46.5), (-7.3, 50.9), (-7.6, 52.2), (-7.7, 54.2), (-7.2, 56.7), (-6.4, 58.1),
              (-5.0, 59.8), (-3.0, 61.2), (-1.0, 61.9), (1.1, 62.0), (3.7, 61.3), (5.8, 60.1), (7.2, 58.4),
              (8.2, 56.3), (8.5, 53.9), (8.3, 51.5), (7.4, 49.4), (6.1, 47.6), (4.7, 46.6), (2.6, 46.0), (0.9, 45.8),
              (-2.6, 46.0), (-6.4, 41.7), (-1.1, 36.6), (-0.4, 5.9), (3.4, 6.0), (3.0, 24.0), (14.0, 24.3),
              (14.9, -14.8), (3.8, -15.0), (3.7, -8.8), (-0.1, -8.9), (0.2, -23.2), (-7.4, -31.1), (-3.2, -34.8),
              (1.9, -37.2), (4.0, -31.8), (15.1, -36.3), (15.4, -35.5), (19.0, -37.0), (18.4, -38.4), (22.8, -40.2),
              (25.3, -33.8), (31.7, -36.4), (29.7, -41.6), (31.8, -42.5), (28.0, -51.9), (22.1, -49.5),
              (20.8, -52.7), (17.3, -51.2), (17.0, -51.9), (-0.9, -44.2), (0.4, -40.7), (-5.4, -38.3), (-7.9, -35.8),
              (-8.1, -35.7), (-10.2, -37.6), (-12.1, -35.8), (-17.9, -42.2), (-17.7, -52.0), (-13.2, -56.2),
              (-18.9, -62.2), (-26.9, -62.5), (-27.0, -61.0), (-31.0, -61.1), (-31.1, -52.3), (-36.5, -52.3),
              (-36.8, -45.5), (-34.2, -42.7), (-33.1, -43.9), (-31.7, -42.2), (-33.0, -40.9), (-26.2, -33.6),
              (-21.9, -37.7), (-18.3, -34.1), (-30.2, -22.5), (-18.3, -10.2), (-16.1, -12.2), (-14.6, -10.5),
              (-19.0, -6.6), (-13.8, -0.8), (-16.5, 1.8), (-17.5, 0.7), (-22.4, 5.0), (-16.8, 11.2), (-15.6, 10.1),
              (-14.1, 11.9), (-16.1, 13.7), (-11.0, 19.4), (-13.9, 21.8), (-17.6, 17.7), (-27.0, 26.2),
              (-25.9, 27.5), (-31.2, 32.7), (-24.7, 39.6), (-20.2, 35.6), (-18.3, 37.7), (-16.0, 35.7),
              (-14.1, 37.8), (-11.9, 35.7), (-10.3, 37.5), (-17.2, 44.3)])

    p = []
    # The museum street: 5 m wide, barrel-vaulted, from the rotunda's neck south, then south-west, then south again
    # to the fjord end. Centre line (east, north) and its two sides, mitred at the bends.
    c = -2.4
    street = [(c - 2.5, 37.5), (c + 2.5, 37.5), (c + 2.5, -23.5), (-17.9, -42.4), (-17.9, -62.4),
              (-22.9, -62.4), (-22.9, -44.4), (c - 2.5, -25.5)]
    p.append(part(ring(street[:3] + [(c - 2.5, -25.5)]), 0, 8.0, 1.8, 'round'))
    p.append(part(ring([(c + 2.5, -23.5), (-17.9, -42.4), (-22.9, -44.4), (c - 2.5, -25.5)]), 0, 8.0, 1.8, 'round'))
    p.append(part(ring([(-17.9, -42.4), (-17.9, -62.4), (-22.9, -62.4), (-22.9, -44.4)]), 0, 8.0, 1.8, 'round'))

    # The galleries off the street's west side, stepped in height from north to south.
    p.append(part(ring([(-11.0, 19.4), (-13.9, 21.8), (-17.6, 17.7), (-27.0, 26.2), (-25.9, 27.5), (-31.2, 32.7),
                        (-24.7, 39.6), (-20.2, 35.6), (-18.3, 37.7), (-16.0, 35.7), (-14.1, 37.8), (-11.9, 35.7),
                        (-10.3, 37.5), (c, 37.5), (c, 19.4)]), 0, 6.5))
    p.append(part(ring([(-13.8, -0.8), (-16.5, 1.8), (-17.5, 0.7), (-22.4, 5.0), (-16.8, 11.2), (-15.6, 10.1),
                        (-14.1, 11.9), (-16.1, 13.7), (-11.0, 19.4), (c, 19.4), (c, -0.8)]), 0, 5.5))
    p.append(part(ring([(-18.3, -10.2), (-16.1, -12.2), (-14.6, -10.5), (-19.0, -6.6), (-13.8, -0.8), (c, -0.8),
                        (c, -10.2)]), 0, 6.0))
    p.append(part(ring([(-18.3, -34.1), (-30.2, -22.5), (-18.3, -10.2), (c, -10.2), (c, -24.5),
                        (-12.0, -34.6)]), 0, 7.0))
    p.append(part(ring([(-26.9, -62.5), (-27.0, -61.0), (-31.0, -61.1), (-31.1, -52.3), (-36.5, -52.3),
                        (-36.8, -45.5), (-34.2, -42.7), (-33.1, -43.9), (-31.7, -42.2), (-33.0, -40.9), (-26.2, -33.6),
                        (-21.9, -37.7), (-16.4, -39.5), (-20.4, -43.6), (-20.4, -62.4)]), 0, 5.0))
    # The cafe block on the street's east side at the fjord end.
    p.append(part(ring([(-17.9, -42.2), (-17.7, -52.0), (-13.2, -56.2), (-18.9, -62.2), (-20.4, -62.2),
                        (-20.4, -43.0)]), 0, 6.0))

    # The neck to the rotunda, and the 1996 rotunda: a drum about 16 m across under a shallow dome with an oculus.
    p.append(part(ring([(-17.2, 44.3), (-13.0, 48.2), (-11.2, 46.5), (-7.3, 50.9), (-2.6, 46.0), (-6.4, 41.7),
                        (-1.1, 36.6), (c, 36.6), (-10.3, 37.5)]), 0, 6.0))
    p.append(part(s.circle(54.0, 0.4, 8.1), 0, 13.0, 2.5, 'dome'))
    p.append(part(s.circle(54.0, 0.4, 1.4, 16), 12.0, 13.6))

    # East of the street: the low glazed pavilion with round rooflights, and the strip between it and the street.
    p.append(part(ring([(3.0, 24.0), (14.0, 24.3), (14.9, -14.8), (3.8, -15.0), (3.7, -8.8), (-0.1, -8.9),
                        (-0.4, 5.9), (3.4, 6.0)]), 0, 4.5))
    p.append(part(ring([(-0.4, 5.9), (3.4, 6.0), (3.0, 24.0), (-1.0, 24.0)]), 0, 4.0))
    # The link from the street to the old house.
    p.append(part(ring([(-7.4, -31.1), (-3.2, -34.8), (1.9, -37.2), (0.4, -40.7), (-5.4, -38.3), (-7.9, -35.8),
                        (-8.1, -35.7), (-10.2, -37.6), (-12.1, -35.8)]), 0, 4.5))
    # The old house of the Trapholt estate: two bodies under hipped tiled roofs.
    p.append(part(ring([(-0.9, -44.2), (1.9, -37.2), (4.0, -31.8), (15.1, -36.3), (15.4, -35.5), (19.0, -37.0),
                        (18.4, -38.4), (17.3, -51.2), (17.0, -51.9)]), 0, 10.5, 4.0, 'hipped'))
    p.append(part(ring([(18.4, -38.4), (22.8, -40.2), (25.3, -33.8), (31.7, -36.4), (29.7, -41.6), (31.8, -42.5),
                        (28.0, -51.9), (22.1, -49.5), (20.8, -52.7), (17.3, -51.2)]), 0, 10.5, 4.0, 'hipped'))

    g = ['...........',
         '.......###.',
         '......#####',
         '.#....#####',
         '.##.#.#####',
         '###.#######',
         '###########',
         '###########']
    return {'o': [o], 'p': p, 'v': 70, 'g': g}
