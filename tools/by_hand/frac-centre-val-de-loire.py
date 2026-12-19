"""Frac Centre-Val de Loire, Les Turbulences, 88 rue du Colombier, Orleans (Jakob + MacFarlane, competition 2006,
opened 2013, in the former Subsistances militaires, the army supply stores on the boulevard Rocheplatte).

Three old wings frame a court that opens north-west onto the boulevard: a north wing, a taller east wing at the back,
and a south wing along the rue du Colombier. Out of the court rise the Turbulences, three faceted metal forms on one
skin: a tall leaning tower with an open crown nearest the boulevard, a low bulging form with an open top towards the
back of the court over the reception, and a short trumpet whose mouth points south-west at the street corner, with
the glazed entrance in the saddle between tower and low form.

Sources: the architects' drawings published by ArchDaily (ground floor plan, elevations 01 and 02, with levels),
the competition model photograph, Nicolas Borel's photographs, two Wikimedia Commons photographs ("Frac Centre-Val de
Loire building designed by Jakob + MacFarlane.png", "Fonds regional d'art contemporain du Centre.jpg"), Esri aerial
imagery, and OpenStreetMap (way 728836643, the Turbulences' ground footprint; way 113998269, the old wings).

Published, from the drawings' level marks above the court: the tower's crown 16.76 m; the low form 10.37 m; the
trumpet 6.39 m; the east wing's ridge 17.15 m and eave about 12.9 m; the north wing's ridge 13.89 m; the terrace
along the south wing 4.53 m. Read off the drawings at their level scale (estimates): the north wing's eave 10 m, the
south wing's eave 7.6 m and ridge 11.6 m, the saddle over the entrance 7.4 m, the tower about 9 m across, leaning
about 3.5 m towards the boulevard. Plan positions: the old wings from OpenStreetMap (its outline matches the ground
floor plan; the long building north-east of the site, which OpenStreetMap joins to the same way, is left out), the
Turbulences inside OpenStreetMap's footprint, placed by the plan and by the openings seen from the air.

Positions are given in metres east and north of the pin (helper E); the pin stands on the Turbulences, by the
entrance.
"""
import math


def draw(h):
    s = h.site(90)          # along = east, out = south
    part = h.part

    def E(pts):
        return s.ring([(x, -y) for x, y in pts])

    def poly(cx, cy, r, n=10, rot=0.0):
        return E([(cx + r * math.cos(rot + 2 * math.pi * i / n), cy + r * math.sin(rot + 2 * math.pi * i / n))
                  for i in range(n)])

    p = []
    # The old wings, hipped roofs.
    north = [(-11.5, 26.2), (43.0, 6.5), (39.1, -3.4), (-15.4, 16.4)]
    east = [(25.1, 1.7), (38.3, -3.0), (31.8, -21.2), (18.0, -19.2)]
    south = [(-26.6, -25.3), (30.0, -34.6), (31.9, -21.2), (-21.3, -13.7), (-24.1, -15.8)]
    p.append(part(E(north), 0, 13.89, 3.9, 'hipped'))
    p.append(part(E(east), 0, 17.15, 4.25, 'hipped'))
    p.append(part(E(south), 0, 11.6, 4.0, 'hipped'))

    # The Turbulences' skin where it meets the court, on OpenStreetMap's footprint.
    turb = [(18.7, -16.2), (13.9, -14.9), (11.3, -14.5), (7.8, -14.0), (3.6, -12.1), (1.4, -13.2), (4.5, -9.6),
            (4.1, -7.5), (2.8, -4.2), (0.9, -2.2), (-6.4, -2.8), (-19.0, -2.7), (-28.4, 2.2), (-32.1, 0.8),
            (-34.4, -3.6), (-32.2, -8.2), (-29.4, -11.1), (-30.0, -11.6), (-35.0, -11.0), (-36.8, -13.9),
            (-37.2, -16.9), (-36.0, -20.6), (-31.9, -21.7), (-28.5, -21.5), (-27.4, -20.9), (-25.4, -20.9),
            (-24.1, -15.8), (-21.3, -13.7), (11.0, -18.4), (16.9, -20.6)]
    p.append(part(E(turb), 0, 2.0))
    # The terrace along the south wing, towards the east wing.
    p.append(part(E([(3.6, -12.1), (7.8, -14.0), (11.3, -14.5), (13.9, -14.9), (18.7, -16.2), (17.4, -19.0),
                     (2.0, -16.8)]), 0, 4.53))
    # The saddle over the glazed entrance, between the tower and the low form.
    p.append(part(E([(-22.0, -2.8), (-6.4, -2.8), (-5.0, -14.0), (-21.0, -13.2)]), 0, 7.4))

    # The tower: a faceted stack, flaring at the foot and at the crown, leaning north-west towards the boulevard.
    bx, by = -25.5, -5.8
    lx, ly = 3.5 * math.sin(math.radians(305)), 3.5 * math.cos(math.radians(305))
    for z0, z1, r, t in ((0, 1.5, 6.2, 0.0), (1.5, 4.5, 5.3, 0.1), (4.5, 8.0, 4.6, 0.35), (8.0, 11.5, 4.4, 0.6),
                         (11.5, 14.5, 4.6, 0.82), (14.5, 16.76, 4.9, 1.0)):
        p.append(part(poly(bx + lx * t, by + ly * t, r, 10, 0.2), z0, z1))

    # The low form over the reception: pinched at the foot over the glazing, bulging, an open rim at the top.
    dx, dy = -2.0, -8.2
    for z0, z1, r, t in ((0, 2.5, 5.0, 0.0), (2.5, 6.0, 6.2, 0.2), (6.0, 8.6, 6.0, 0.5), (8.6, 10.37, 5.2, 0.8)):
        p.append(part(poly(dx - 0.6 * t, dy + 0.5 * t, r, 9, 0.3), z0, z1))

    # The trumpet: rising out of the tower's foot towards the street corner, its mouth widening and lifted.
    for cx, cy, r, z0, z1 in ((-29.3, -12.6, 3.0, 0, 4.6), (-31.4, -14.9, 2.9, 0, 5.4), (-33.6, -17.2, 2.4, 0, 1.4),
                              (-33.6, -17.2, 3.3, 1.4, 6.39)):
        p.append(part(poly(cx, cy, r, 8, 0.4), z0, z1))

    # The ground covered: the old wings (OpenStreetMap, without the building north-east of the site) and the Turbulences.
    old = [(-15.4, 16.4), (-0.1, 10.8), (25.1, 1.7), (18.7, -16.2), (16.9, -20.6), (11.0, -18.4), (-21.3, -13.7),
           (-24.1, -15.8), (-25.4, -20.9), (-26.6, -25.3), (-18.9, -27.3), (-13.6, -28.4), (8.0, -31.3),
           (30.0, -34.6), (35.3, -19.8), (33.8, -19.1), (43.0, 6.5), (36.3, 9.0), (33.9, 9.7), (24.1, 13.4),
           (-6.2, 24.3), (-11.5, 26.2)]
    # Its mark: from the boulevard, the leaning tower, the low form on the left and the trumpet's mouth on the right.
    mark = ['..####.....',
            '..#####....',
            '...####....',
            '...####....',
            '....####...',
            '....####...',
            '##..#####.#',
            '###########',
            '###########',
            '.#########.']
    # Seen from the boulevard Rocheplatte, looking south-east into the court.
    return {'o': [E(old), E(turb)], 'p': p, 'v': 130, 'g': mark}
