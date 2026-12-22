"""Cafesjian Center for the Arts in the Yerevan Cascade (Jim Torosyan, Aslan Mkhitaryan, Sargis Gurzadyan, 1971-1991,
never finished; renovated 2002-2009 for the Cafesjian Center, opened 2009).

The Cascade is a stairway building laid on the slope from Tamanyan Street north up to the Monument district: a
reinforced-concrete frame clad in white travertine, with the museum's escalator halls and galleries inside under the
west side. From outside it reads as one long white stepped wedge, a central stair of terraces with fountains and
diamond-shaped gardens, flanked by rows of stepped flower beds, with level cross-walks between the stages.

Sources: OpenStreetMap way 83688503 (tourism=attraction "Cascade", Q2940844; no building tag), whose outline matches the
Esri World Imagery aerial to a few metres and gives the footprint here; the aerial (seen) for the foot plaza, the four
diamond terraces and the three cross-walks between them; English Wikipedia "Yerevan Cascade" for 572 steps, 302 m along
the slope, 50 m wide, an incline of about 15 degrees, and the unfinished upper section (not drawn: only the built
stairway from the foot to the top platform at the north edge of the mapped area is shown). The map has no terrain, so each tier is drawn at its height over its own local ground, what a person standing beside
it sees, not the rise from Tamanyan Street (SRTM puts the whole climb at about 60 m). Estimated from the aerial and
the stair counts: the foot plaza and entrance block of the escalator gallery about 2 to 4.5 m; each of the four
stages between cross-walks rises from about 4 m at its lower end to about 14 m at its upper end, where it meets the
next landing, so the model reads as a saw of stepped tiers along the slope.
`along` runs up the stairway, bearing 3 degrees, from the foot (along = 0, Tamanyan Street) to the top platform
(along = 284); `out` runs east, square to it, from the axis.
"""

import math

FOOT = (40.19019, 44.51550)
BEARING = 3.0
# The mapped outline (OSM way 83688503), [lon, lat].
RING = [[44.515777, 40.190182], [44.515327, 40.190193], [44.515214, 40.190196], [44.515386, 40.192761],
        [44.51597, 40.192729], [44.515777, 40.190182]]
# The level cross-walks between the stages, where the flower-bed rows break in the aerial (along of their middle).
LANDINGS = [90, 149, 210]
# Stages of the stairway, between the foot block, the landings and the top platform.
STAGES = [(22, 87), (93, 146), (152, 207), (213, 284)]
LOW, HIGH = 4.0, 14.0


def rise(a):
    """Height of the stair over its own local ground: low at each stage's foot, high at its upper end."""
    for a0, a1 in STAGES:
        if a0 - 0.01 <= a <= a1 + 0.01:
            return LOW + (HIGH - LOW) * (a - a0) / (a1 - a0)
    for a0, a1 in STAGES:
        if a1 < a < a1 + 6.01:
            return HIGH
    return LOW


def draw(h):
    s = h.site(BEARING, *FOOT)
    part = h.part
    pts = [s.of(p) for p in RING[:-1]]
    # Edges of the footprint as straight lines in along: west from the south-west to the north-west corner, east
    # from the south-east to the north-east corner.
    (ase, ose), (_, _), (asw, osw), (anw, onw), (ane, one) = pts

    def west(a):
        return osw + (onw - osw) * (a - asw) / (anw - asw)

    def east(a):
        return ose + (one - ose) * (a - ase) / (ane - ase)

    a_top = min(anw, ane)

    def slab(a0, a1, top):
        return part(s.ring([(a0, west(a0)), (a1, west(a1)), (a1, east(a1)), (a0, east(a0))]), 0, round(top, 1))

    p = []
    # The foot: the plaza steps and the low entrance block of the escalator gallery.
    p.append(slab(0, 11, 2.0))
    p.append(slab(11, 22, 4.5))
    # The stairway: slices about 10 m long, each as high as the slope at its upper end; a level landing at each
    # cross-walk, 6 m long.
    cuts = [22]
    a = 22
    while a < a_top - 1:
        nxt = min(a + 10, a_top)
        for lnd in LANDINGS:
            if a < lnd - 3 < nxt:
                nxt = lnd - 3
        cuts.append(nxt)
        if nxt in [lnd - 3 for lnd in LANDINGS]:
            cuts.append(nxt + 6)
            nxt += 6
        a = nxt
    for a0, a1 in zip(cuts, cuts[1:]):
        flat = any(abs(a0 - (lnd - 3)) < 0.01 for lnd in LANDINGS)
        top = HIGH if flat else rise(a1)
        p.append(slab(a0, a1, top))
    # The four diamond gardens with their fountains on the central terraces, standing a little proud of the stair,
    # and the parapet wall along the top platform.
    for c in (56, 112, 172, 233):
        p.append(part(s.ring([(c - 11, 2), (c, -9), (c + 11, 2), (c, 13)]), round(rise(c - 11), 1), round(rise(c + 11) + 0.8, 1)))
    p.append(part(s.ring([(a_top - 3, west(a_top - 3)), (a_top, west(a_top)), (a_top, east(a_top)),
                          (a_top - 3, east(a_top - 3))]), HIGH, HIGH + 1.2))

    g = ['....###....',
         '....#.#....',
         '...#####...',
         '...#...#...',
         '..#######..',
         '..#.....#..',
         '.#########.',
         '.#.......#.',
         '###########',
         '#.........#',
         '###########']
    return {'o': [RING], 'p': p, 'v': BEARING, 'g': g}
