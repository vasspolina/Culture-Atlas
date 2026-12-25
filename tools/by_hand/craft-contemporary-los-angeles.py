"""Craft Contemporary (formerly the Craft and Folk Art Museum), 5814 Wilshire Boulevard, Miracle Mile, Los Angeles.

A three-storey period revival commercial building of 1930 (described as neo-Georgian or French Provincial; attributed
to Gilbert Stanley Underwood), home of The Egg and the Eye gallery from 1965, which became the Craft and Folk Art
Museum in 1974. Seismic retrofit and renovation by Hodgetts + Fung, reopened 1995. The museum uses the whole building,
so the record has a building of its own.

Sources: OpenStreetMap way 427291836 "Craft Contemporary" (addr 5814 Wilshire Boulevard, building=retail,
height 15.1 m), whose outline is kept as `o`. LA Conservancy and the museum's history give the dates and storeys.
Checked against four photographs from Wilshire (LA Conservancy, from the north-east; Wikimedia Commons "CAFAM01",
"CAFAM 2014", "CAFAM Exterior") and the Esri aerial at zoom 20. They show a two-storey front with two low shop bays, a
steep mansard with three small dormers holding the third storey, a tall chimney at each side wall, a flat-roofed brick
block behind, and on the east (courtyard) side the 1995 addition: a white wing and a glass stair tower, which lie
outside the mapped outline. The aerial shows the plan of all of these; its roofs lean about 2 m west and are set back
by that much. The lot is a parallelogram: its side walls run about 20 degrees off square to Wilshire.
Published: three storeys, OpenStreetMap's 15.1 m overall, which the photographs show to be the chimneys.
Measured by eye from the photographs against that height: eaves 9.5 m, mansard top 14.1 m, dormers, shop bays 4.1 m,
middle block and stair tower 12 m, white wing 10.5 m; good to about 1 m. Estimated: the rear strip at 7.5 m (no
photograph from the alley was found) and the plant boxes. The page's mansard is steeper in front than the real one.

Frame: h.site(90) at the pin: `along` runs east, `out` runs south; corners are written as (east, north) metres from
the pin and converted.
"""

SKEW = 0.36  # side walls move this many metres west per metre south


def draw(h):
    s = h.site(90)

    def P(e, n):           # (east, north) -> along/out
        return (e, -n)

    def front_n(e):        # the Wilshire face, n at east e (the shop bays stand 0.9 m in front of it)
        return 4.0 + (e + 6.3) * (3.8 - 4.0) / 14.8

    def west(n):
        return -6.0 + (n - 4.9) * SKEW

    def east(n):
        return 8.5 + (n - 3.8) * SKEW

    def slab(n0, n1, inset=0.0):
        """The strip between depths n0 (front) and n1 (back), wall to wall; n0=None means the facade line."""
        if n0 is None:
            fw, fe = west(4.0) + inset, east(3.8) - inset
            pts = [(fw, front_n(fw)), (fe, front_n(fe))]
        else:
            pts = [(west(n0) + inset, n0), (east(n0) - inset, n0)]
        pts += [(east(n1) - inset, n1), (west(n1) + inset, n1)]
        return s.ring([P(e, n) for e, n in pts])

    parts = []
    # front block under the mansard: walls to 9.5 m, mansard to 14.1 m
    parts.append(h.part(slab(None, -2.6), 0, 14.1, 4.6, 'mansard'))
    # the two low shop bays
    parts.append(h.part(s.ring([P(-5.6, 4.0), P(-4.4, 4.9), P(-1.8, 4.9), P(-0.6, 4.0)]), 0, 4.1))
    parts.append(h.part(s.ring([P(2.4, 3.9), P(3.9, 4.8), P(6.3, 4.7), P(7.6, 3.8)]), 0, 4.1))
    # a chimney at each side wall
    parts.append(h.part(s.box(-7.7, -6.3, -1.0, 1.0), 0, 15.1))
    parts.append(h.part(s.box(5.7, 7.1, -1.0, 1.0), 0, 15.1))
    # three dormers on the Wilshire slope
    for f in (0.21, 0.5, 0.79):
        e0 = west(4.0) + f * 14.8
        n0 = front_n(e0) - 0.05
        ring = s.ring([P(e0 - 0.7, n0), P(e0 + 0.7, n0), P(e0 + 0.7, n0 - 1.8), P(e0 - 0.7, n0 - 1.8)])
        parts.append(h.part(ring, 9.7, 12.1, 0.6, 'gabled'))
    # middle block: flat roof with plant
    parts.append(h.part(slab(-2.6, -13.5), 0, 12.0))
    parts.append(h.part(s.box(-8.5, -6.0, 2.8, 5.3), 12.0, 13.5))     # rooftop plant, west
    parts.append(h.part(s.box(-5.0, -2.3, 2.8, 5.0), 12.0, 13.3))     # rooftop plant, middle
    # the 1995 addition in the courtyard: white wing, glass stair tower
    parts.append(h.part(s.ring([P(6.1, -3.0), P(6.6, -3.4), P(8.1, -11.8), P(2.9, -11.8)]), 0, 10.5))
    parts.append(h.part(s.ring([P(2.9, -11.8), P(8.1, -11.8), P(7.2, -16.3), P(1.3, -16.3)]), 0, 12.0))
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
