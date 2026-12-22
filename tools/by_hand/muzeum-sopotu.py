"""Muzeum Sopotu, the Claaszen villa (Willa Claaszena), ul. Ksiecia Jozefa Poniatowskiego 8, Sopot (Walter Schulz for
the Gdansk merchant Ernst August Claaszen, built September 1903 to 1904; altered 1934 and 1937, restored 2001-2006
for the museum, opened 2001).

A romantic villa a few steps from the beach: a three-storey rendered house on a red-brick base under a red tiled
hipped roof with a small octagonal lantern on the ridge; at its west end a half-timbered gabled wing whose corner
carries an octagonal oriel turret with an onion cap and spire; a one-storey glazed bay with a balustraded terrace on
the garden front (south-south-east); on the street side (Poniatowskiego, north-north-west) a stepped curved gable over
the stair hall, with the entrance stair and porch beside it.

Sources: OpenStreetMap way 123890836 (housename "Willa Claaszena", from the cadastre, EGiB; 3 levels, no heights),
whose outline is kept as it is; Polish Wikipedia "Willa Claaszena w Sopocie" (architect, dates); the museum's board in
the garden. Photographs seen on Wikimedia Commons: "Museum of Sopot, Poland" and "Sopot, Muzeum Sopotu" (the garden
front with gable wing, turret, lantern and glazed bay), "Sopot, Poniatowskiego 8 - Muzeum Sopotu (01)", "Muzeum Sopotu,
Sopot 4" and "Muzeum Sopotu, Sopot 2" (street side, curved gable and entrance stair); and the Esri World Imagery aerial
(hipped main roof, gabled west wing, white terrace at the east corner, a dark flat roof on the low block south-west).
Published: nothing in metres. Estimated from the photographs, scaled by the one-storey glazed bay (about 4.5 m above
the terrace floor): terrace and brick base 2.9 m, main eaves 11 m, ridge 16 m, gable wing eaves 12.5 m and apex 15 m,
turret oriel 10 to 14 m with its spire to 19 m, ridge lantern to 19.5 m. Where the wings divide inside the outline is
read from the photographs and the aerial, not mapped. The low flat block on the cadastre outline in front of the west
wing (south-west corner) is drawn one storey high, as its dark flat roof on the aerial suggests; no photograph shows it.

Frame: h.site(66, 54.44, 18.576): `along` runs east-north-east with the long walls (towards the promenade, al. Wojska
Polskiego), `out` runs south-south-east, towards the garden; the street is on the -out side. In metres.
"""

import math

LAT, LON, BEARING = 54.44, 18.576, 66


def draw(h):
    s = h.site(BEARING, LAT, LON)
    part = h.part

    # The cadastre outline in this frame (OpenStreetMap way 123890836), the east terrace's curve as an arc.
    curve = [(15.0 + 2.1 + 2.1 * math.cos(math.radians(a)), -1.2 + 2.1 * math.sin(math.radians(a))) for a in range(90, -91, -15)]
    outline = s.ring([(-3.4, -4.2), (-3.4, -1.0), (-5.0, -1.0), (-5.0, 2.0), (-3.4, 2.0), (-3.4, 4.7), (-5.6, 4.8),
                      (-5.6, 12.6), (3.0, 12.8), (2.9, 7.4), (4.1, 7.4), (4.0, 6.4), (6.7, 6.4), (7.3, 6.4), (8.0, 7.4),
                      (9.4, 7.5), (10.3, 6.4), (10.7, 6.5), (10.7, 0.9), (15.0, 0.9)] + curve[1:-1] +
                     [(15.0, -3.3), (15.0, -6.4), (12.3, -6.3), (12.3, -4.4), (7.4, -4.4), (7.4, -7.4), (2.5, -7.4),
                      (2.5, -5.1), (0.0, -5.0), (-0.1, -4.4), (-3.4, -4.5)])

    p = []
    # Main house: hipped roof, eaves 11 m, ridge 16 m.
    p.append(part(s.box(-1.0, 10.7, -4.4, 6.4), 0, 16.0, 5.0, 'hipped'))
    # West wing, half-timbered gable to the garden: ridge runs out (south-south-east), eaves 12.5 m, apex 15 m.
    p.append(part(s.box(-3.4, 3.4, -4.5, 7.4), 0, 15.0, 2.5, 'gabled'))
    # Little two-storey bay on the west end.
    p.append(part(s.box(-5.0, -3.4, -1.0, 2.0), 0, 7.0, 1.0, 'hipped'))
    # Octagonal oriel turret at the wing's garden corner: corbelled out from about 10 m, onion cap and spire.
    tur = s.circle(3.5, 6.6, 1.2, 8)
    p.append(part(tur, 10.0, 14.0))
    p.append(part(s.circle(3.5, 6.6, 1.1, 8), 14.0, 17.0, 3.0, 'onion'))
    p.append(part(s.circle(3.5, 6.6, 0.25, 8), 17.0, 19.0, 2.0, 'cone'))
    # Octagonal lantern on the main roof's ridge, onion cap.
    p.append(part(s.circle(5.0, 1.0, 0.9, 8), 14.0, 16.8))
    p.append(part(s.circle(5.0, 1.0, 0.85, 8), 16.8, 19.5, 2.7, 'onion'))
    # Chimney.
    p.append(part(s.box(1.0, 1.9, -1.6, -0.7), 13.0, 17.5))
    # Garden front: one-storey glazed bay on the brick base, flat roof at 7.4 m (terrace floor 2.9 m).
    p.append(part(s.ring([(6.7, 6.4), (7.3, 6.4), (8.0, 7.4), (9.4, 7.5), (10.3, 6.4)]), 0, 7.4))
    # Street side: stair hall under the stepped curved gable, projecting to the street; gable top about 15.5 m.
    p.append(part(s.box(2.5, 7.4, -7.4, -4.4), 0, 12.5))
    p.append(part(s.box(3.0, 6.9, -7.4, -4.4), 12.5, 14.5))
    p.append(part(s.box(4.0, 5.9, -7.4, -4.4), 14.5, 15.5))
    p.append(part(s.box(2.5, 7.4, -6.4, -4.4), 12.5, 15.0, 2.5, 'gabled'))
    # East end: terrace on a brick base with its curved front, and the small porch block at the street corner.
    p.append(part(s.ring([(10.7, -4.4), (10.7, 0.9), (15.0, 0.9)] + curve[1:-1] + [(15.0, -3.3), (12.3, -3.3), (12.3, -4.4)]), 0, 2.9))
    p.append(part(s.box(12.3, 15.0, -6.4, -3.3), 0, 6.0, 1.5, 'hipped'))
    # Low flat block at the south-west corner (cadastre outline; dark flat roof on the aerial).
    p.append(part(s.box(-5.6, 3.0, 4.7, 12.7), 0, 3.5))

    g = ['......#....',
         '..#...#....',
         '..#..###...',
         '.###.###...',
         '.#.#######.',
         '#####.....#',
         '#.#.#.##.##',
         '#####.##.##',
         '#.#.######.',
         '###########',
         '###########']
    return {'o': [outline], 'p': p, 'v': (BEARING - 90) % 360, 'g': g}
