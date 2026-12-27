"""National Charkha Museum, in the garden over Palika parking, Connaught Place, New Delhi (opened May 2017).

One low white hall with a deep cornice and a row of round columns under its north-west edge, and in front of it the
stainless-steel spinning wheel (charkha) on its granite plinth.

The plan is read from Esri's satellite picture turned square to the hall: roof 22 x 8.7 m, a row of narrow openings
along the south-east half of the roof, the paved ring and the plinth of the wheel to the west. OpenStreetMap has only the
outline of the garden, under the museum's name. Photographs seen: the hall's north corner with the columns, and the wheel
with the hall behind it. Published: the wheel is 12 feet tall and 25 feet long (press, 2017). Estimated: the hall's
height (4.3 m, from the people in front of it), the number of columns, the depth of the porch and the wheel's exact turn.
The wheel in the garden is not a building and is left out.
`along` runs north-east (47.5 degrees), `out` south-east.
"""
import math


def draw(h):
    s = h.site(47.5, 28.631330, 77.217378)
    part, box = h.part, s.box
    p = [part(box(-11.1, 11.1, -4.4, 4.4), 0, 0.3),
         part(box(-10.6, 10.4, -1.4, 4.0), 0.3, 3.2),             # the hall behind the porch
         part(box(-10.6, -5.0, -4.0, -1.4), 0.3, 3.2),            # its south-west end stands forward to the columns
         part(box(-10.9, 10.9, -4.2, 4.2), 3.2, 3.8),             # the entablature and the cornice
         part(box(-11.2, 11.2, -4.5, 4.5), 3.8, 4.3)]
    for i in range(6):
        p.append(part(s.circle(-2.6 + 2.6 * i, -3.7, 0.33, 10), 0.3, 3.2))
    for i in range(14):                                          # the openings in the roof
        a = -8.8 + 1.33 * i
        p.append(part(box(a, a + 0.5, 0.5, 3.1), 4.3, 4.5))
    # The white hall: a flat roof on a row of columns.
    mark = ['###########',
            '###########',
            '#..#..#..##',
            '#..#..#..##',
            '#..#..#..##',
            '#..#..#..##',
            '###########']
    return {'o': [box(-11.2, 11.2, -4.5, 4.5)], 'p': p, 'v': 120, 'g': mark}
