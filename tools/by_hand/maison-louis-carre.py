"""Maison Louis Carré, Bazoches-sur-Guyonne (Alvar and Elissa Aalto, designed 1956 to
1959, built 1957 to 1959 for the art dealer Louis Carré; listed monument PA00125460; open to visitors since 2007).

A white-rendered house on the brow of a slope that falls to the south and south-west. One great slate roof, the
client's one demand, falls from the high block over the entrance hall in the east down over the hall and the
living room to the west, following the hill; the entrance is on the north, under a low canopy facing the drive.
On the garden (south) side three low flat-roofed boxes stand out: in the south-west a covered terrace and the
bedroom end, in the middle a box below the living room, and in the south-east a short wall. Below them the lawn
steps down as a grass amphitheatre to the pool, which with the garage and plant room (north-east) is not drawn.

Sources: OpenStreetMap (way 893085721, the cadastre outline tagged PA00125460 / Q3278852, about 29 by 30 m, and way
173318676, the museum grounds); the IGN orthophoto (HR.ORTHOIMAGERY.ORTHOPHOTOS) for the plan, which shows the roofs
some 2 m west of the cadastre ring and the covered terrace to the south-west that the cadastre leaves out; photographs
on Wikimedia Commons ("Maison louis carré sud est.jpg", from the pool; "LouisCarre8.JPG" and "LouisCarre10.JPG",
the living room and its window); Wikipedia (en) and ArchDaily for the sloping roof and the room sequence.

Published: the sloping slate roof following the site, and the room sequence. No dimensions or heights are published
in the sources I could read: the plan (about 30 by 32 m overall) is traced from the orthophoto, and all heights are
estimated from the south-east photograph, scaled by a door at 2.2 m: the east block 10 m, the great roof falling
from 9.6 m at the hall to 4.8 m at the west wall, the south-west box 4.3 m, the middle box 5 m, the south-east wall
3.3 m, the entrance canopy 3 m.

`along` runs east (bearing 84) with the north entrance front; `out` runs south (bearing 174) towards the garden. The
origin is the house's north-west corner; the north front is at out = 0, the garden front at out = 15 to 16.
"""

DOWN = 264   # the great roof falls toward the west


def draw(h):
    s = h.site(84, 48.769995, 1.85402)
    part = h.part
    great = s.ring([(0, 0), (24.0, 0.6), (24.0, 15.3), (11.4, 15.3), (0, 16.5)])
    east = s.box(24.0, 29.6, -2.6, 15.2)
    canopy = s.box(13.5, 24.0, -6.8, 0.6)
    sw = s.box(5.8, 10.1, 15.4, 25.2)
    mid = s.box(17.6, 21.2, 15.3, 21.5)
    se = s.box(26.2, 28.0, 15.2, 19.1)
    outline = s.ring([(0, 0), (13.5, 0.3), (13.5, -6.8), (24.0, -6.8), (24.0, -2.6), (29.6, -2.6), (29.6, 15.2),
                      (28.0, 15.2), (28.0, 19.1), (26.2, 19.1), (26.2, 15.2), (21.2, 15.3), (21.2, 21.5),
                      (17.6, 21.5), (17.6, 15.3), (10.1, 15.4), (10.1, 25.2), (5.8, 25.2), (5.8, 16.0), (0, 16.5)])
    p = [
        # The great roof over the hall and the living room, falling west with the hill.
        [[great], 0, 9.6, 4.8, 'skillion', DOWN, 0],
        # The high east block, where the roof starts.
        part(east, 0, 10.0),
        # The low entrance canopy on the north, facing the drive.
        part(canopy, 0, 3.0),
        # The garden boxes: south-west (covered terrace and bedroom end), middle, south-east wall.
        part(sw, 0, 4.3),
        part(mid, 0, 5.0),
        part(se, 0, 3.3),
    ]
    return {
        'o': [outline],
        'p': p,
        'v': 320,
        'g': [
            '.........##',
            '........###',
            '.......####',
            '.....######',
            '...########',
            '.#.########',
            '###########',
            '###########',
        ],
    }
