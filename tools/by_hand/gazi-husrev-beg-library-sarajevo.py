"""Gazi Husrev-beg Library, Gazi Husrev-begova 46, Sarajevo: the new building opened on 15 January 2014 with money from
Qatar, beside the Kursumlija medresa. An eight-sided reading room under a low copper dome stands on the flat roof of the
main block; the stone portal is at the south-west corner, at the head of a flight of steps; a wing with a rounded copper
roof runs up the lane to a corner tower with a pointed copper roof, and a long low-pitched roof follows Mula Mustafe
Baseskije street on the north.

No survey heights are open for Bosnia. The heights here were solved from five photographs taken together (one from
straight above, one from the hill to the south-west, one from the clock tower, two from the pavement at the portal),
with the plan's scale and place from Esri's aerial of 7 May 2023: main roof 9.2 m, reading room eaves 13.2 m, dome
17.9 m, wing eaves 12.7 m, north roof 15.6 m, tower 22.9 m, each to about half a metre, above the pavement at the portal.
OpenStreetMap's outline (way 191280553) lies up to 4 m west of the walls seen from above and is not used.
Estimated: the glazed bay and the open porch on the east side, the roof over the passage, the slight pitch of the north
roof, the height of the newer grey roof beside it (from its shadow). The orange-roofed shops south of the passage are
another building.

`along` runs east, `out` runs south, from the record's pin of December 2026 (absolute coordinates).
"""


def draw(h):
    s = h.site(90, 43.8596971, 18.4283896)
    b, ring, part = s.box, s.ring, h.part
    octagon = [(-9.6, -5.3), (-9.6, 3.8), (-3.5, 10.7), (6.4, 10.7), (13.3, 3.8), (13.3, -5.3), (6.4, -12.1), (-3.5, -12.1)]
    cx, cy = 1.85, -.7

    def oct_(k):
        return ring([(cx + (a - cx) * k, cy + (o - cy) * k) for a, o in octagon])

    p = [
        # The podium and the main block, its west side stepping in to the portal; an open porch at the south-east corner.
        part(ring([(-11.2, -8), (-11.2, 11.5), (-8.6, 14.3), (-3.9, 14.3), (-3.9, 21.6), (16.5, 21.6), (19.9, 16.7), (19.9, -9.5), (24.6, -14), (24.6, -20), (-11.2, -20)]), 0, 1.4),
        part(ring([(-11.2, -10), (-11.2, 11.5), (-8.6, 14.3), (-3.9, 14.3), (-3.9, 16.7), (7, 16.7), (7, 13), (18.9, 10), (18.9, -9.5), (23.9, -14), (23.9, -20), (-3, -20), (-3, -10)]), 1.4, 8),
        part(ring([(-11.2, -10), (-11.2, 11.5), (-8.6, 14.3), (-3.9, 14.3), (-3.9, 16.7), (19.9, 16.7), (19.9, -9.5), (24.6, -14), (24.6, -20), (-3, -20), (-3, -10)]), 8, 9.2),
        # Columns of the porch.
        part(s.circle(18.6, 15.4, .45, 12), 1.4, 8), part(s.circle(13.2, 15.4, .45, 12), 1.4, 8), part(s.circle(7.8, 15.4, .45, 12), 1.4, 8),
        # The portal wall and its steps.
        part(b(-3.9, -2.9, 14.3, 16.7), 0, 8.9), part(b(-3.9, -2.9, 19.5, 21.7), 0, 8.9), part(b(-3.9, -2.9, 16.7, 19.5), 5.9, 8.9),
        part(b(-5, -3.9, 15.6, 20.7), 0, 1.4), part(b(-5.8, -5, 15.6, 20.7), 0, 1), part(b(-6.6, -5.8, 15.6, 20.7), 0, .6), part(b(-7.4, -6.6, 15.6, 20.7), 0, .25),
        # The glazed roof over the passage behind the portal, and the glazed wall on its south side.
        part(b(-2.9, 14.5, 16.7, 21.6), 7.8, 9.6, 1.6, 'gabled'),
        part(b(-2.9, 14.5, 21.2, 21.6), 1.4, 7.8),
        # The reading room and its dome.
        part(oct_(.985), 9.2, 12.9),
        part(oct_(1), 12.9, 13.3),
        part(oct_(.9), 13.3, 13.65), part(oct_(.78), 13.65, 14),
        part(s.circle(cx - .3, cy, 7.9, 40), 14, 17.9, 3.9, 'dome'),
        # The upper storey between the reading room and the north range.
        part(ring([(-9.2, -30), (-9.2, -19), (-3, -19), (-3, -12.1), (6.4, -12.1), (13.3, -5.3), (18.4, -10.2), (20, -10.2), (20, -18.2), (24.7, -18.2), (24.7, -30)]), 0, 13.1),
        # The stair head, and the newer grey-roofed storey.
        part(b(-2.8, .5, -19.3, -15.1), 13.1, 15.9, .5, 'hipped'),
        part(b(3.6, 15.4, -28, -16.9), 13.1, 15.1),
        # The north range along the street.
        part(b(-9.5, 25.5, -34.4, -26), 0, 15.4),
        part(b(-9.5, 25.9, -34.8, -25.6), 15.4, 16.2, .7, 'gabled'),
        part(b(15.4, 20.4, -26, -22.2), 13.1, 15.7),
        part(b(-9.5, -5, -26, -18), 13.1, 15.6),
        # The west wing: a lower storey standing forward at the south end, and the rounded copper roof.
        part(b(-16.8, -10.2, -12, -9.8), 0, 9.3),
        part(b(-16.1, -9.2, -34.4, -12), 0, 12.7),
        part(b(-16.4, -9, -34.4, -11.7), 12.7, 13.6), part(b(-16, -9, -34.4, -12.1), 13.6, 14.4),
        part(b(-15.2, -9, -34.4, -12.9), 14.4, 15.1), part(b(-13.8, -9, -34.4, -14.2), 15.1, 15.7),
        # The corner tower.
        part(s.circle(-12.9, -31.2, 3.7, 8), 0, 16.8),
        part(s.circle(-12.9, -31.2, 4.3, 8), 16.8, 22.9, 6.1, 'pyramidal'),
    ]
    # The glazed bay leaning out on the east side, and the tiled lean-to along the lane.
    bay = part(b(18.9, 23.2, -9, 4.5), 0, 6.3, 2.8, 'skillion')
    bay[5] = 90
    lean = part(b(-14, -11.2, -7.8, 10.2), 0, 4.6, 1.9, 'skillion')
    lean[5] = 270
    p += [bay, lean]
    return {
        'o': [ring([(-16.4, -34.8), (-16.4, -9.8), (-14, -9.8), (-14, 10.2), (-11.2, 11.5), (-8.6, 14.3), (-7.4, 15.6), (-7.4, 20.7), (-3.9, 21.7), (16.5, 21.6), (19.9, 16.7), (23.2, 4.5), (23.2, -9), (25.5, -14), (25.9, -34.8)])],
        'p': p,
        'v': 35,
        'g': ['.#.........',
              '.#.........',
              '###........',
              '###..###...',
              '###.#####..',
              '##########.',
              '##.#######.',
              '##.#.#.#.#.',
              '###########',
              '######..###',
              '######..###'],
    }
