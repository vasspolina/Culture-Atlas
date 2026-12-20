"""Villa Kokkonen, Tuulimyllyntie 5, Järvenpää (Alvar Aalto, designed 1967 to 1969 for the composer Joonas Kokkonen,
who moved in in 1969; restored by the City of Järvenpää and reopened as a house museum in 2024).

A single-storey log house clad in dark-stained boards, in three zones of different heights (Finnish Architecture
Navigator): the music studio, built round Kokkonen's grand piano, rises above the rest; the living and dining zone is
lower; the kitchen and bedroom wing is lowest. The entrance faces east, toward the drive and the road, in a recess
between the bedroom wing (north) and the studio (south-east), under a white wavy canopy that runs off the studio's
front wall. The studio's east wall ends in a wavy parapet that rises toward the south, and its south wall holds the
tall vertical windows. The living room looks west over the garden, where a pergola leads to the sauna. The garage by
the drive (now the museum shop) and the sauna are drawn as low boxes.

Sources: OpenStreetMap way 232940238 (Tuulimyllyntie 5, wikidata Q11901505, 17 corners, no heights), which matches
the roof on the Esri World Imagery aerial to a metre or two; its outline is used as the ground and split into the
three zones. Garage: way 1208457375; sauna: way 1556233706 (both untagged beyond building). The aerial shows the
bedroom wing's shadow, about 7 m long, on the drive to the north. Photographs seen: Wikimedia Commons "Villa Kokkonen
01", "Villa Kokkonen" (the entrance front from the east), the two panoramio views of the entrance from the drive, and
the four views in Arcomai's essay "Villa Kokkonen, an interior topography" (2026): the north side of the bedroom wing
from the drive, the canopy, the living-room window and pergola to the west, and a blank wall with a strip window.
Published: nothing in metres. Estimated, from the photographs (window heads, boards, the plinth): bedroom wing 3.6 m,
living and entrance zone 4.0 m, studio 4.6 m at its north end stepping up to 5.7 m at its south end, the chimney
about 5.8 m, the canopy at 2.7 to 3.1 m, garage 3.0 m, sauna 2.8 m. The plot slopes down to the west; the model
stands on one level.

The record's pin is the "Villa Kokkonen" bus stop on Tuulimyllyntie, about 40 m north-east of the house; the house's
middle is near 60.45742, 25.05709 (Wikipedia gives 60.45745, 25.05704).

Frame: h.site(90) at the pin: `along` runs east, `out` runs south, in metres. The table below is written as
(east, north) from the pin.
"""

NORTH_WING = [(-37.5, -22.2), (-14.4, -19.0), (-13.0, -25.2), (-19.1, -26.0), (-25.0, -26.9), (-29.9, -26.4),
              (-36.6, -27.4)]
MIDDLE = [(-19.1, -26.0), (-18.5, -29.0), (-20.0, -29.3), (-19.8, -31.9), (-21.7, -33.4), (-28.7, -34.9),
          (-31.5, -28.6), (-29.5, -27.7), (-29.9, -26.4), (-25.0, -26.9)]
# The studio, turned to the fan: A north-east (beside the entrance), B south-east, C south-west, D north-west.
A, B, C, D = (-19.8, -31.9), (-14.9, -37.7), (-25.0, -43.0), (-28.5, -37.3)
GARAGE = [(-23.8, -8.3), (-14.5, -6.7), (-14.0, -10.9), (-23.2, -12.5)]
SAUNA = [(-53.5, -20.7), (-47.2, -19.5), (-45.3, -29.0), (-51.6, -30.2)]
OUTLINE = [(-37.5, -22.2), (-14.4, -19.0), (-13.0, -25.2), (-19.1, -26.0), (-18.5, -29.0), (-20.0, -29.3),
           (-19.8, -31.9), (-14.9, -37.7), (-25.0, -43.0), (-28.5, -37.3), (-21.7, -33.4), (-28.7, -34.9),
           (-31.5, -28.6), (-29.5, -27.7), (-29.9, -26.4), (-36.6, -27.4)]


def mix(p, q, t):
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


def draw(h):
    s = h.site(90)
    part = h.part

    def ring(pts):
        return s.ring([(e, -n) for e, n in pts])

    p = [part(ring(NORTH_WING), 0, 3.6),
         part(ring(MIDDLE), 0, 4.0)]
    # The studio in three strips across its length, low by the entrance, high on the south: the wavy parapet.
    steps = [(0.0, 0.45, 5.7), (0.45, 0.6, 5.1), (0.6, 1.0, 4.6)]
    for t0, t1, top in steps:
        p.append(part(ring([mix(B, A, t0), mix(C, D, t0), mix(C, D, t1), mix(B, A, t1)]), 0, top))
    # Chimney where the studio meets the living zone, behind the canopy.
    p.append(part(ring([(-22.6, -31.0), (-21.4, -31.0), (-21.4, -32.2), (-22.6, -32.2)]), 0, 5.8))
    # The white wavy canopy over the entrance recess.
    p.append(part(ring([(-19.6, -26.3), (-14.6, -26.3), (-15.6, -32.6), (-19.6, -32.0)]), 2.7, 3.1))
    p.append(part(ring(GARAGE), 0, 3.0))
    p.append(part(ring(SAUNA), 0, 2.8))
    o = [ring(OUTLINE), ring(GARAGE), ring(SAUNA)]
    # Its mark: the entrance front, the tall studio with its wavy top on the left, the low bedroom wing on the right.
    mark = ['###........',
            '####.......',
            '#####......',
            '######.....',
            '######.####',
            '###########',
            '###########',
            '###########']
    # Seen from the drive to the east, looking west at the entrance front.
    return {'o': o, 'p': p, 'v': 260, 'g': mark}
