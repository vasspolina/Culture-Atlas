"""Iñupiat Heritage Center, 5421 North Star Street, Utqiaġvik, Alaska (North Slope Borough; dedicated February 1999).

A long, low wood-sided building on piles over the permafrost, with a taller block in the middle that holds the entrance:
its front faces North Star Street and the parking lot to the north-north-west, and its roof is one slope falling
from the street front to the back. To either side are wings with low-pitched gabled roofs, their ridges running with
the street.

Sources: the OpenStreetMap outline (way 192437369, building=civic, the address 5421 North Star Street; the museum node
3681554525 lies inside it), kept as it is; the Wikimedia Commons photograph "Iñupiat Heritage Center.jpg" (2011, from
the north-west: the tall block with its falling roof, the whale-bone arch at the door, the lettered wing beside it);
Esri World Imagery at zoom 18, which shows the middle block running the full depth with one sunlit slope, the two wings
with a ridge along their length (dark north half, light south half), and the long shadow the high street end throws.
The imagery sits about 8 m south-east of the OpenStreetMap outline; the outline was kept.

No dimensions are published. Estimated: the high front of the middle block 13.5 m (door height in the photograph and
the shadow, about 30 m long against about 7 to 9 m for the wings), falling to 7.5 m at the back; the wings 5.5 to 6 m
at the eaves and 7.5 to 9 m at the ridge. Plan widths are from the outline: the west wing about 37 by 32 m, the middle
block about 16 m wide, the east wing about 29 m long.

Frame: `along` runs east-north-east (bearing 64) with North Star Street, from the pin; `out` runs to its right, to the
south-south-east, away from the street (the street front is at out = -20.5).
"""

OUTLINE = [(-156.7547567, 71.2978544), (-156.755143, 71.2981132), (-156.754683, 71.2981838), (-156.75477, 71.298242),
           (-156.7542949, 71.2983149), (-156.7543808, 71.2983724), (-156.7541918, 71.2984014), (-156.753249, 71.2985461),
           (-156.7531018, 71.2984475), (-156.7530009, 71.2983799), (-156.753193, 71.2983504), (-156.7530366, 71.2982456),
           (-156.7535599, 71.2981653), (-156.7535791, 71.2981782), (-156.7536084, 71.2981737), (-156.7535269, 71.2981191),
           (-156.7536854, 71.2980948), (-156.75377, 71.2981515), (-156.7539818, 71.298119), (-156.7538352, 71.2980207),
           (-156.7542993, 71.2979495), (-156.7542691, 71.2979293), (-156.7547567, 71.2978544)]

DOWN_STREET, DOWN_BACK = 334, 154   # bearings a roof falls toward: to the street, away from it


def gable(h, s, a0, a1, o0, o1, eave, ridge):
    """A gabled roof with its ridge running along, as two slopes, over walls to the eaves."""
    mid = (o0 + o1) / 2
    return [h.part(s.box(a0, a1, o0, o1), 0, eave),
            [[s.box(a0, a1, o0, mid)], eave, ridge, round(ridge - eave, 2), 'skillion', DOWN_STREET, 0],
            [[s.box(a0, a1, mid, o1)], eave, ridge, round(ridge - eave, 2), 'skillion', DOWN_BACK, 0]]


def draw(h):
    s = h.site(64)
    p = []

    # West wing: the largest volume, gabled along, with a low step on its street side.
    p += gable(h, s, -45.4, -26.2, -6.4, 25.4, 6.0, 9.0)
    p += gable(h, s, -26.2, -8.3, -6.4, 23.1, 6.0, 9.0)
    p.append(h.part(s.box(-27.0, -8.3, -13.5, -6.4), 0, 5.0))

    # The middle block: a flat-topped front bay at the street, then one slope falling to the back.
    p.append(h.part(s.box(-8.3, 7.5, -20.5, -16.5), 0, 13.5))
    p.append(h.part(s.box(-8.3, 7.5, -16.5, 11.1), 0, 7.5))
    p.append([[s.box(-8.3, 7.5, -16.5, 11.1)], 7.5, 13.5, 6.0, 'skillion', DOWN_BACK, 0])
    # The low entrance vestibule on the back.
    p.append(h.part(s.box(0.6, 6.9, 11.1, 18.2), 0, 4.0))

    # East wing: gabled along, with a set-back block at its north-east end.
    p += gable(h, s, 7.5, 28.8, -20.3, 13.1, 5.5, 7.5)
    p += gable(h, s, 28.8, 36.5, -20.3, 0.3, 5.5, 7.5)

    return {
        'o': [[[round(x, 7), round(y, 7)] for x, y in OUTLINE]],
        'p': p,
        'v': 150,
        'g': [
            "..#........",
            "..###......",
            "..#####....",
            "..#######..",
            "..########.",
            "###########",
            "###########",
            "###########",
        ],
    }
