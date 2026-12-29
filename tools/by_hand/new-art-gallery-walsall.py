"""The New Art Gallery Walsall, Gallery Square (Caruso St John, 1995 to 2000): a stone-clad block at the head of the canal with
a square tower on its north-east corner, a deep void cut under the tower for the entrance, a roof terrace stepped down along the
south side, and low wings to the west (the cafe, beside the canal basin) and south.

Published: 37 m high (the gallery's own page of questions). The architects' first-floor plan shows the wings.
Measured: walls and roofs, from the Environment Agency's open 1 m laser survey (first return), which gives the same 37 m for the
tower. Heights are above Gallery Square, on the north side (124.7 m above sea level); the ground to the south and east is about
1.5 m lower, and the drawing is level.
OpenStreetMap's outline (way 27760010) carries the main block 5 m too far south at full height: that strip is the low south
wing. The survey and the map agree on the other sides, so the survey was not moved.
Estimated: the height and depth of the entrance void and the height of the glazed bay beside it, from photographs; the length of
the south wing, from the aerial picture and the plan.

`along` runs east along the north front (bearing 90.6), `out` runs south, metres from h.site's point.
"""


def draw(h):
    s = h.site(90.6, 52.585667, -1.985908)
    part, box = h.part, s.box
    p = [
        # the block, standing round the entrance void under its north-east corner
        part(s.ring([(-11.2, -6.7), (4.5, -6.7), (4.5, -.7), (16.5, -.7), (16.5, 14.4), (-11.2, 14.4)]), 0, 5.4),
        part(box(-11.2, 16.5, -6.7, 11.2), 5.4, 28.7),
        part(box(-11.2, 16.5, 11.2, 14.4), 5.4, 28.1),
        part(box(7.7, 16.5, -6.7, 11.2), 28.7, 37),                         # tower
        part(box(-11.2, 16.5, 14.4, 20.5), 0, 23.6),                        # south side, with the roof terrace
        part(box(-11.2, 16.5, 19.8, 20.5), 23.6, 24.8),                     # terrace parapet
        part(box(-11.2, -10, 14.4, 18.2), 23.6, 26.9),                      # screen at the terrace's west end
        part(box(-23.7, -11.2, -7, 14.3), 0, 4.2),                          # west wing, by the canal
        part(box(-4.4, 11.6, 20.5, 25.3), 0, 7.5),                          # south wing
        part(box(16.5, 20, -.7, 6), 0, 5.2),                                # glazed bay by the entrance
    ]
    outline = s.ring([(-23.7, -7), (-11.2, -7), (-11.2, -6.7), (16.5, -6.7), (16.5, -.7), (20, -.7), (20, 6), (16.5, 6),
                      (16.5, 20.5), (11.6, 20.5), (11.6, 25.3), (-4.4, 25.3), (-4.4, 20.5), (-11.2, 20.5), (-11.2, 14.3), (-23.7, 14.3)])
    # The north front: tower on the left, the entrance void under the tower, the low west wing.
    mark = ['###........',
            '###........',
            '########...',
            '########...',
            '########...',
            '########...',
            '########...',
            '########...',
            '########...',
            '....#######',
            '....#######']
    return {'o': [outline], 'p': p, 'v': 160, 'g': mark}
