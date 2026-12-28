"""Bechtler Museum of Modern Art, Charlotte: Mario Botta's terracotta block, its gallery floor carried out over the plaza on one swelling column.

Measured: the roof, 23.1 m above South Tryon Street, and its plan come from the open USGS laser survey of 2016
(NC_Phase4_Mecklenburg_2016), which agrees with OpenStreetMap to 1 to 2 m. Scaled from the architect's two square-on
photographs against those figures, good to about half a metre: the underside of the overhang at 14 m, the low block on the
plaza at 7.3 m, and the setbacks of the walls and the column under the overhang. The Knight Theater touches it at the rear and is left out.

`along` runs south-east to South Tryon Street, `out` south-west to the plaza on Levine Avenue; the zero is 35.2244, -80.8473.
"""


def draw(h):
    s = h.site(140, 35.2244, -80.8473)
    p = []
    add = lambda ring, base, top: p.append(h.part(ring, base, top))
    A0, A1, N, S = -40.6, -4.6, -19.7, 8.6
    # everything under the overhang, 14 m high
    add(s.ring([(A0, N), (-11.7, N), (-11.7, -9.8), (-22.3, -9.8), (-22.3, .6), (-30.8, .6), (-30.8, S), (A0, S)]), 0, 14)
    add(s.box(-30.8, -20.7, .6, S), 0, 7.3)
    # the column, thickest at the middle
    for r, a, b in ((.9, 0, 3), (1.2, 3, 11), (.9, 11, 14)):
        add(s.circle(-14.4, -.7, r, 16), a, b)
    add(s.box(A0, A1, N, S), 14, 23.1)
    return {'o': [s.box(A0, A1, N, S)], 'p': p, 'v': 8, 'g': [
        '###########',
        '###########',
        '###########',
        '###########',
        '####....#..',
        '####....#..',
        '#######.#..',
        '#######.#..',
        '#######.#..']}
