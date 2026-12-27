"""National Museum of Taiwan History, Annan, Tainan: the exhibition building and its wall of solar panels.

A great hall under one curved roof that climbs from west to east, faced in red brick; beside it a second brick hall held up
in the air on slanting steel legs; bare concrete towers at the corners; a long box of glass block on piers along the
south front. Lower halls with curved roofs stand to the east. Across the forecourt the "cloud wall", a leaning plane of
solar panels, runs beside a raised footbridge at the edge of the lake.

The plan is read from an Esri satellite picture in the frame of OpenStreetMap's outline (which is one flat block).
Photographs seen: the south front from the south-east, the west hall from the west, the solar wall from the lake and
from the bridge; the east halls and the north side only from above.
No height is published. The towers (23 m) and the west hall (18 to 19.4 m) come from the length of their shadows, with the
sun's height worked out for a January morning, and agree with the photographs to about a metre; the great hall (24 m at
its east edge) and the glass box (5.2 to 12.3 m) are scaled from the front photograph. The solar wall (4.5 to 17 m), the
east halls (9.5 m), the north side and the low blocks at the towers' feet are estimates.
`along` runs east-south-east (114 degrees) with the front, `out` south-south-west to the lake.
"""


def draw(h):
    s = h.site(114, 23.05828, 120.2351)
    part, box = h.part, s.box
    p = []
    # The great hall: its roof climbs in a curve from the west to the brick corner on the east.
    for a0, a1, o0, top in ((-46.5, -40.0, -49, 18.4), (-40.0, -33.0, -49, 20.0), (-33.0, -26.0, -49, 21.3), (-26.0, -21.5, -49, 22.1),
                            (-21.5, -15.0, -58, 22.6), (-15.0, -6.0, -58, 23.2), (-6.0, 4.0, -58, 23.7), (4.0, 15.6, -58, 24.0)):
        p.append(part(box(a0, a1, o0, 28), 0, top))
    p += [part(box(-48.0, -22.0, -58.5, -49.0), 0, 13.0), part(box(-22.0, -2.5, -70.0, -58.0), 0, 21.5),
          part(box(15.6, 19.0, -41.0, -31.0), 0, 24.6), part(box(15.6, 18.6, -2.0, 9.0), 0, 24.6)]
    # The west hall, in the air on slanting legs, with what stands under it set back.
    p += [part(box(-71.0, -63.0, -33.0, 28.0), 11.7, 18.0), part(box(-63.0, -55.0, -33.0, 28.0), 11.7, 18.8),
          part(box(-55.0, -46.5, -33.0, 28.0), 11.7, 19.4), part(box(-60.0, -46.5, -24.0, 28.0), 0, 11.7)]
    p += [part(box(-70.0, -68.8, o - 0.6, o + 0.6), 0, 11.7) for o in (-27.0, -10.0, 7.0, 21.0)]
    # The concrete towers and the terrace blocks at their feet.
    p += [part(box(-68.4, -59.6, 28.0, 38.6), 0, 23.0), part(box(-36.4, -27.0, 27.0, 40.0), 0, 23.0),
          part(box(-59.6, -36.4, 28.0, 41.0), 0, 7.0), part(box(-59.6, -36.4, 28.0, 34.0), 11.7, 17.0),
          part(box(-36.4, -20.0, 40.0, 46.0), 0, 5.0)]
    # The box of glass block on piers.
    p += [part(box(-27.0, 28.0, 28.0, 37.0), 5.2, 12.3), part(box(-27.0, 14.0, 28.0, 31.0), 0, 5.2)]
    p += [part(box(a - 0.7, a + 0.7, 34.8, 36.2), 0, 5.2) for a in (-19.0, -8.0, 3.0, 14.0, 25.0)]
    # The lower halls to the east and the glazed passage that joins them.
    p += [part(box(20.5, 38.8, 0.8, 24.6), 0, 7.5), part(box(28.0, 82.0, 25.4, 30.0), 0, 6.0),
          part(box(45.0, 65.6, -24.0, 25.4), 0, 9.5, 2.2, 'round'), part(box(79.0, 98.6, -24.0, 25.4), 0, 9.5, 2.2, 'round'),
          part(box(44.4, 98.6, -46.6, -28.0), 0, 9.5, 2.2, 'round'), part(box(65.6, 79.0, -28.0, 25.4), 0, 6.0),
          part(box(64.6, 72.0, 9.0, 19.4), 0, 13.0), part(box(54.6, 83.6, 30.0, 40.0), 0, 6.0)]
    # The solar wall leans in from the lake over the footbridge.
    for k in range(6):
        p.append(part(box(-98.0 + 1.4 * k, 52.0 - 1.4 * k, 68.8 - 1.5 * k, 70.6 - 1.5 * k), 4.5 + 12.5 * k / 6, 4.5 + 12.5 * (k + 1) / 6))
    p += [part(box(-98.0, 66.0, 57.4, 61.8), 5.0, 5.9)]
    p += [part(box(a - 1.0, a + 1.0, 58.0, 69.0), 0, 5.0) for a in (-92.0, -62.0, -32.0, -2.0, 28.0, 50.0)]
    p += [part(box(66.0 + 5 * k, 71.0 + 5 * k, 58.4, 61.8), 0, 4.8 - 1.2 * k) for k in range(4)]
    mark = ['......####.',
            '...#######.',
            '##.#######.',
            '##########.',
            '###########',
            '##.########',
            '##.########',
            '##.#..#..#.',
            '###########']
    outline = [s.ring([(-71, -33), (-48, -33), (-48, -58.5), (-22, -58.5), (-22, -70), (-2.5, -70), (-2.5, -58), (15.6, -58), (19, -41),
                       (19, 0.8), (38.8, 0.8), (38.8, 25.4), (45, 25.4), (44.4, -46.6), (98.6, -46.6), (98.6, 25.4), (83.6, 25.4),
                       (83.6, 40), (54.6, 40), (54.6, 30), (28, 30), (28, 37), (-20, 37), (-20, 46), (-36.4, 46), (-36.4, 41),
                       (-59.6, 41), (-68.4, 38.6), (-71, 28)]),
               s.box(-98.0, 66.0, 57.4, 70.6)]
    return {'o': outline, 'p': p, 'v': 330, 'g': mark}
