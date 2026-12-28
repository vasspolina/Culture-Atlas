"""Museum Ritter, Waldenbuch, beside the Ritter Sport chocolate factory: Max Dudler, built 2003 to 2005 (museum-ritter.de).

One flat-topped cube of limestone, 44 m square in plan, cut from side to side by a tall roofed passage that is wide toward the
meadow and narrow toward the road. A glass foyer closes the passage in its middle; the museum lies on one side of it, the
visitor centre with shop and cafe on the other.

Measured: the square (state aerial, 44 x 44 m), its place, and the height, 14.2 m (Baden-Wuerttemberg's open 1 m lidar). From
photographs square to both fronts: the width and place of the openings (15.5 m toward the meadow, 7.9 m toward the road) and
the height of the passage (11.5 m). Estimated: how deep the glass foyer reaches. Left out: windows, skylights, solar panels.

`along` runs north-north-east along the road front (bearing 34.2), `out` runs east-south-east to the road.
"""


def draw(h):
    s = h.site(34.2, 48.639134, 9.12182)
    r, part = s.ring, h.part
    H, C = 14.2, 11.5
    p = [part(r([(-22, -22), (-5.8, -22), (-1.4, 22), (-22, 22)]), 0, H),           # the museum
         part(r([(9.7, -22), (22, -22), (22, 22), (6.5, 22)]), 0, H),               # the visitor centre
         part(r([(-5.8, -22), (9.7, -22), (6.5, 22), (-1.4, 22)]), C, H),           # the roof over the passage
         part(r([(-4.6, -10), (8.8, -10), (8.3, -3), (-3.9, -3)]), 0, C)]           # the glass foyer
    # Its mark: the cube with the tall opening through it.
    mark = ['###########',
            '###########',
            '######..###',
            '######..###',
            '######..###',
            '######..###']
    return {'o': [s.box(-22, 22, -22, 22)], 'p': p, 'v': 322, 'g': mark}
