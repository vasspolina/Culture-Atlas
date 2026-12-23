"""Craft Contemporary (formerly the Craft and Folk Art Museum), 5814 Wilshire Boulevard, Miracle Mile, Los Angeles.

A three-storey period revival commercial building of 1930 (described as neo-Georgian or French Provincial; attributed
to Gilbert Stanley Underwood), home of The Egg and the Eye gallery from 1965, which became the Craft and Folk Art
Museum in 1974. Seismic retrofit and renovation by Hodgetts + Fung, reopened 1995. The museum uses the whole building,
so the record has a building of its own.

Sources: OpenStreetMap way 427291836 "Craft Contemporary" (addr 5814 Wilshire Boulevard, building=retail,
height 15.1 m), whose outline is kept as `o`. The Esri World Imagery aerial at zoom 20 matches it to about 1 m and
shows three blocks: a front block about 7 m deep under a dark mansard roof with a flat top and three dormers facing
Wilshire; behind it a flat roof with plant, about 11 m deep; and a rear strip about 8 m deep with skylights. The lot
is a parallelogram: its side walls run about 20 degrees off square to Wilshire. LA Conservancy and the museum's history
give the dates and storeys. No street photograph could be fetched (Commons search refused the requests), so the view
from Wilshire is not checked against a photo.
Published: three storeys, OpenStreetMap's 15.1 m overall (from LiDAR). Estimated: mansard eaves at 10 m and top at
14.5 m, the flat middle block at 11 m, the rear strip at 7.5 m, the dormers, and the depths of each block (aerial).

Frame: h.site(90) at the pin: `along` runs east, `out` runs south; corners are written as (east, north) metres from
the pin and converted.
"""

SKEW = 0.36  # side walls move this many metres west per metre south


def draw(h):
    s = h.site(90)

    def P(e, n):           # (east, north) -> along/out
        return (e, -n)

    def front_n(e):        # the Wilshire face, n at east e (4.9 at the west corner, 3.8 at the east)
        return 4.9 + (e + 6.0) * (3.8 - 4.9) / 14.5

    def west(n):
        return -6.0 + (n - 4.9) * SKEW

    def east(n):
        return 8.5 + (n - 3.8) * SKEW

    def slab(n0, n1, inset=0.0):
        """The strip between depths n0 (front) and n1 (back), wall to wall; n0=None means the facade line."""
        if n0 is None:
            fw, fe = west(4.9) + inset, east(3.8) - inset
            pts = [(fw, front_n(fw)), (fe, front_n(fe))]
        else:
            pts = [(west(n0) + inset, n0), (east(n0) - inset, n0)]
        pts += [(east(n1) - inset, n1), (west(n1) + inset, n1)]
        return s.ring([P(e, n) for e, n in pts])

    parts = []
    # front block under the mansard: walls to 10 m, mansard to 14.5 m
    parts.append(h.part(slab(None, -2.6), 0, 14.5, 4.5, 'mansard'))
    # three dormers on the Wilshire slope
    for f in (0.21, 0.5, 0.79):
        e0 = west(4.9) + f * 14.5
        n0 = front_n(e0) - 0.3
        ring = s.ring([P(e0 - 0.9, n0), P(e0 + 0.9, n0), P(e0 + 0.9 + SKEW * -1.8, n0 - 1.8), P(e0 - 0.9 + SKEW * -1.8, n0 - 1.8)])
        parts.append(h.part(ring, 9.5, 13.3, 1.3, 'gabled'))
    # middle block: flat roof with plant
    parts.append(h.part(slab(-2.6, -13.5), 0, 11.0))
    parts.append(h.part(s.box(-8.6, -5.8, 4.0, 6.5), 11.0, 12.5))     # rooftop plant, west
    parts.append(h.part(s.box(-5.5, -2.5, 4.0, 6.0), 11.0, 12.3))     # rooftop plant, middle
    # rear strip with skylights
    parts.append(h.part(slab(-13.5, -20.9), 0, 7.5))

    o = [[[-118.3556027, 34.0623088], [-118.3555745, 34.0623081], [-118.3555619, 34.0623002], [-118.3555293, 34.0622996],
          [-118.3555127, 34.0623073], [-118.3554862, 34.0623062], [-118.3554629, 34.0622979], [-118.3554859, 34.0622429],
          [-118.3554846, 34.062237], [-118.3555231, 34.0621483], [-118.3555306, 34.0621485], [-118.3555596, 34.0620738],
          [-118.3557199, 34.0620782], [-118.3556203, 34.0623078], [-118.3556027, 34.0623088]]]

    g = ['...........',
         '..#######..',
         '.#.#.#.#.#.',
         '.#########.',
         '.#.#.#.#.#.',
         '.#########.',
         '.#.#.#.#.#.',
         '.#########.',
         '.#..#.#..#.',
         '.#..#.#..#.',
         '###########']
    return {'o': o, 'p': parts, 'v': 184, 'g': g}
