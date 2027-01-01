"""Ogunquit Museum of American Art, 543 Shore Road, Ogunquit, Maine.

A low white museum of one storey above Narrow Cove, opened in 1953 (Charles Worley Jr. for the painter Henry Strater):
three flat blocks under roofs that barely slope. The block toward the lawn and the pond carries the museum's name on a
blank white wall under a roof edge that climbs from one end to the other; the main gallery block behind it ends in a
window wall toward the sea; a lower block fills the north corner.
Sources: the 2020 laser survey of the south coast of Maine (USGS 3DEP, ME_SouthCoastal_2_2020): every height and wall
line, above the lawn by the lettered wall (10 m above sea; the ground on the north side lies about 1 m lower).
OpenStreetMap way 690174501 (named), which agrees with it; Esri aerial. Photographs of the lettered wall and of the
entrance drive (the museum's own site, iStock, Getty, Alamy, Southern Maine on the Cheap).
Measured: lettered block 3.1 rising to 4.3; gallery block 4.1 at the eaves and 4.9 along its ridge, its sea bay 4.5; north
block 1.7 rising to 2.9.
Left out: roof machinery, the sculpture garden, lettering.

`along` runs north-east (bearing 44.3), from the lawn toward the sea; `out` runs south-east.
"""


def draw(h):
    B = 44.3
    s = h.site(B, 43.2338, -70.5889)
    p = []

    def box(a0, a1, o0, o1, top):
        p.append(h.part(s.box(a0, a1, o0, o1), 0, top))

    # lettered block: its roof climbs toward the south-east
    box(-19, -5, -21.4, -3.5, 3.1)
    p.append(s.slope(((-19, -21.4), (-5, -21.4)), ((-19, -3.5), (-5, -3.5)), 3.1, 4.3))
    # north block
    box(-5, 5.8, -21.4, -3.5, 1.7)
    p.append(s.slope(((-5, -21.4), (5.8, -21.4)), ((-5, -3.5), (5.8, -3.5)), 1.7, 2.9))
    # gallery block and its bay toward the sea
    q = h.part(s.box(-15.7, 7, -3.5, 14.3), 0, 4.9, .8, 'gabled')
    q[5] = (B + 90) % 360
    p.append(q)
    box(7, 8.2, 2.3, 9.6, 4.5)
    o = [(-19, -21.4), (5.8, -21.4), (5.8, -3.5), (7, -3.5), (7, 2.3), (8.2, 2.3), (8.2, 9.6), (7, 9.6), (7, 14.3), (-15.7, 14.3),
         (-15.7, -3.5), (-19, -3.5)]
    return {'o': [s.ring(o)], 'p': p, 'v': 44, 'g': [
        '........###',
        '.....######',
        '..#########',
        '###########',
        '###########',
        '###########']}
