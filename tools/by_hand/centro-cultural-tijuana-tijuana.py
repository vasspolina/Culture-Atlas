"""Centro Cultural Tijuana (CECUT), Paseo de los Héroes, Tijuana: the Omnimax sphere, "La Bola", and the blocks that
adjoin it (Pedro Ramírez Vázquez and Manuel Rosen Morrison; centre opened 1982, the dome cinema in the later 1980s).

Of the centre's buildings this draws the sphere: the one the centre is known by, which stands on the plaza beside the
pin. The main block behind (museum, theatre) and El Cubo (2008) to the south-east are left to their mapped outlines.
Sources: Wikimedia Commons photographs "El_Cecut.jpg" (from the north-west), "CECUTPanorama.jpg" (from the south-west)
and "Vista_frontal_de_CECUT.jpg" (front, west); OpenStreetMap's way "Cine OMNIMAX" (32455876), a near circle 44 m
across, centred about 57 m east-north-east of the pin. No published dimension of the sphere was found: its diameter
(28 m) and its top (29 m) are estimated from the doors and stairs in the photographs; the brown tiled base walls
(about 6 m) and the curved beige shell behind the sphere (to about 20 m at its back, falling to 9 m at its ends) are
estimated the same way. The base ring's reach (21 m from the middle) is OpenStreetMap's circle.
`along` runs east from the sphere's middle, `out` runs south; the shell and the base walls wrap its east half, with
stairs up the base on its north and south sides; the open, sphere-only side faces the plaza to the west.
"""
import math


def draw(h):
    s = h.site(90, 32.530090, -117.023864)
    part = h.part
    p = []
    R, zc = 14.0, 15.0            # the sphere: radius, height of its middle; it rests on a 1 m pad
    p.append(part(s.circle(0, 0, 7.5, 36), 0, 1.0))
    # The lower half: drums each wider than the one below.
    z = 1.0
    while z < zc - 0.01:
        z1 = min(zc, z + 2.0)
        r = math.sqrt(max(0.0, R * R - (zc - (z + z1) / 2) ** 2))
        p.append(part(s.circle(0, 0, r, 36), z, z1))
        z = z1
    # The upper half: one dome.
    p.append(part(s.circle(0, 0, R, 36), zc, zc + R, R, 'dome'))
    # The base walls: brown tiled terraces round the east half, about 6 m, stepping down at the stairs.
    p.append(part(s.arc(0, 0, 12.0, 21.0, -105, 105, 28), 0, 6.0))
    p.append(part(s.arc(0, 0, 12.0, 21.0, -135, -105, 6), 0, 3.0))
    p.append(part(s.arc(0, 0, 12.0, 21.0, 105, 135, 6), 0, 3.0))
    # The stairs' foot, north and south, toward the plaza.
    p.append(part(s.arc(0, 0, 12.0, 20.0, -150, -135, 4), 0, 1.2))
    p.append(part(s.arc(0, 0, 12.0, 20.0, 135, 150, 4), 0, 1.2))
    # The shell: a curved beige wall standing just off the sphere's east side, highest at its back.
    for a0, a1, top in ((-80, -60, 9.0), (-60, -40, 13.0), (-40, -20, 17.0), (-20, 0, 20.0),
                        (0, 20, 20.0), (20, 40, 17.0), (40, 60, 13.0), (60, 80, 9.0)):
        p.append(part(s.arc(0, 0, 14.6, 17.0, a0, a1, 6), 6.0, top))
    o = [s.circle(0, 0, 21.5, 36)]
    g = ['...###....',
         '..#####...',
         '.#######..',
         '.#######.#',
         '#########.',
         '#########.',
         '.#######.#',
         '.#######..',
         '.#########',
         '##########']
    return {'o': o, 'p': p, 'v': 70, 'g': g}
