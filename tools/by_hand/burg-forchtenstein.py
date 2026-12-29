"""Burg Forchtenstein, the Esterhazy castle on its rock above Forchtenstein: the round keep, the white four-winged upper
castle with its clock tower round a small court, and the bastions stepping down on every side.

Plan and heights are measured from Austria's open lidar (BEV, surface and terrain models, 1 m cells, 15 Sept 2024) with
OpenStreetMap's outline; the shapes are checked against Esterhazy's own photographs from the west (the gate), from the
south-east and from a drone in the north-east. The rock falls away on all sides (445 to 511 m above the sea); the map is
flat, so everything stands on one level, 495 m, near the foot of the outer walls. From there: outer walls 8 to 12 m,
the terraces round the castle 20 to 24, roofs of the upper castle 41, keep eaves 59.5. The two spires (73 and 65 m) are
too thin for the lidar and are scaled from the photographs. Battlements and the slope of the walls are left out, and the
roofs over the south wing and the south bastion are simplified.
`along` runs east down the castle (bearing 89), `out` runs south, towards the valley.
"""


def draw(h):
    s = h.site(89, 47.70974, 16.33169)
    b, part, ring = s.box, h.part, s.ring

    def lean(r, base, top, roof, toward):
        q = part(r, base, top, roof, 'skillion')
        q[5] = toward
        return q

    p = [
        # The outer ring: bastions and the low courts inside the outer walls.
        part(ring([(52.0, -53.9), (81.0, -56.0), (73.5, -33.0), (62.0, -33.0), (56.0, 34.0), (40.0, 34.5), (2.5, 42.0), (-1.8, 29.2),
                   (-1.8, 20.0), (32.0, 20.0), (32.0, -26.0), (-23.4, -26.0), (-23.4, -34.0), (51.2, -35.0)]), 0, 9.5),
        part(ring([(52.0, -53.9), (81.0, -56.0), (74.5, -36.0), (51.2, -36.0)]), 9.5, 11.6),
        part(ring([(56.0, 34.0), (40.0, 34.5), (2.5, 42.0), (2.1, 40.8), (39.9, 33.2), (55.0, 32.8), (61.0, -33.0), (62.0, -33.0)]), 9.5, 11.0),
        part(b(-40.0, -23.4, -34.0, -14.0), 0, 14.5),
        part(b(-23.4, 5.0, -34.0, -26.0), 9.5, 12.0),
        part(ring([(-63.1, -35.9), (-63.7, -48.8), (-39.3, -50.0), (-39.3, -41.0), (-55.0, -41.0), (-55.4, -34.2)]), 0, 14.0),
        part(ring([(-55.2, -21.5), (-64.6, -20.2), (-73.0, 3.6), (-53.6, 15.7), (-49.3, 10.5), (-22.5, 32.0), (-20.0, 26.0), (-44.0, 0.0), (-55.2, -14.0)]), 0, 13.5),
        # The gate range on the west, its roof falling to the yard inside.
        part(b(-55.3, -41.0, -41.5, -13.5), 0, 25.5),
        lean(b(-55.3, -41.0, -41.5, -13.5), 25.5, 30.0, 4.5, 89),
        # The west bastion and the higher platform before the keep.
        part(ring([(-60.5, -13.5), (-23.4, -13.5), (-23.4, -4.0), (-40.0, -3.0), (-47.0, 1.0), (-55.5, 4.5), (-63.0, 2.0)]), 0, 23.4),
        part(ring([(-60.5, -13.5), (-63.0, 2.0), (-55.5, 4.5), (-55.0, 3.2), (-61.4, 1.0), (-59.2, -13.5)]), 23.4, 24.8),
        part(ring([(-46.0, 1.0), (-38.0, -5.0), (-23.0, -7.0), (-23.0, 13.0), (-30.0, 12.0)]), 0, 33.0),
        # The gallery along the south-west wall.
        part(ring([(-47.0, 1.0), (-44.5, -1.5), (-24.0, 17.5), (-26.5, 21.5)]), 0, 25.0),
        part(ring([(-49.0, 3.5), (-46.5, 1.0), (-26.5, 21.5), (-28.0, 24.0)]), 0, 20.0),
        # The south bastion, with its roofed pavilions and the lower platform at its tip.
        part(ring([(-22.0, 25.0), (-3.0, 25.0), (3.4, 46.1), (-16.0, 52.7), (-28.0, 36.5)]), 0, 15.0),
        part(ring([(-22.0, 25.0), (-2.5, 24.0), (1.4, 39.5), (-14.5, 49.5), (-20.0, 49.5), (-27.6, 36.5)]), 0, 21.0),
        part(ring([(-21.0, 29.0), (-10.8, 26.0), (-7.2, 40.0), (-19.5, 43.5), (-24.5, 36.5)]), 21.0, 28.6, 5.6, 'hipped'),
        part(ring([(-10.8, 25.0), (-2.4, 24.0), (0.8, 37.5), (-7.2, 40.5)]), 21.0, 29.0, 6.0, 'hipped'),
        # The terrace under the south wing.
        part(b(-20.0, 7.0, 17.0, 25.0), 0, 20.5),
        # The great terrace on the east, and the guardhouse and shed below it.
        part(ring([(30.0, -28.0), (50.0, -27.8), (49.0, -14.6), (45.8, -14.0), (45.4, 12.6), (47.9, 12.9), (48.6, 23.0), (37.8, 25.6), (36.2, 20.0), (30.0, 21.4)]), 0, 20.0),
        part(ring([(50.0, -27.8), (49.0, -14.6), (45.8, -14.0), (45.4, 12.6), (47.9, 12.9), (48.6, 23.0), (37.8, 25.6), (37.4, 24.2), (47.0, 21.8), (46.5, 14.0), (43.9, 13.7), (44.3, -15.5), (47.6, -16.0), (48.4, -26.4), (30.0, -26.6), (30.0, -28.0)]), 20.0, 22.0),
        part(b(45.8, 55.6, -14.2, -1.6), 9.5, 18.0, 5.0, 'hipped'),
        part(ring([(22.1, 23.4), (23.5, 29.6), (32.0, 27.6), (30.5, 21.4)]), 9.5, 14.5, 3.5, 'hipped'),
        part(b(53.0, 63.5, -52.5, -40.5), 11.6, 18.5, 5.5, 'pyramidal'),
        # The upper castle: the walls round the court.
        part(b(-23.4, 30.3, -25.8, -5.0), 0, 36.6),
        part(b(-23.4, -11.0, -5.0, 20.0), 0, 36.6),
        part(b(14.0, 30.3, -5.0, 6.0), 0, 36.6),
        part(ring([(-11.0, 5.5), (30.3, 5.5), (30.3, 20.6), (6.5, 24.2), (6.0, 17.5), (-3.5, 17.5), (-11.0, 20.0)]), 0, 36.6),
        part(ring([(-27.5, 12.5), (-14.0, 12.5), (-14.0, 20.0), (-21.0, 30.0), (-27.0, 25.5)]), 0, 36.0),
        part(b(-11.0, 14.0, -5.0, 5.5), 0, 21.5),
        # Its roofs: two ridges side by side over the north and the south wing, one each on the west and the east.
        part(b(-23.4, 30.3, -25.8, -17.0), 36.6, 40.8, 4.2, 'hipped'),
        part(b(-23.4, 30.3, -17.0, -5.0), 36.6, 41.4, 4.8, 'hipped'),
        part(b(-23.4, -14.0, -25.8, 14.0), 36.6, 41.2, 4.6, 'hipped'),
        part(b(23.0, 30.3, -25.8, 20.6), 36.6, 41.2, 4.6, 'hipped'),
        part(b(-14.0, 30.3, 5.0, 12.5), 36.6, 41.2, 4.6, 'hipped'),
        part(ring([(6.0, 13.5), (30.3, 12.5), (30.3, 20.6), (6.5, 24.2)]), 36.6, 41.2, 4.6, 'hipped'),
        part(ring([(-27.5, 11.5), (-16.5, 11.5), (-15.0, 19.5), (-21.0, 30.0), (-27.0, 25.5)]), 36.0, 41.3, 5.3, 'hipped'),
        part(b(-15.5, -5.0, 9.5, 19.5), 36.6, 47.5, 9.5, 'pyramidal'),
        # The keep, its cone, the open lantern and the spire.
        part(s.circle(-26.5, 3.0, 6.6, 16), 0, 59.5),
        part(s.circle(-26.5, 3.0, 6.9, 16), 59.5, 64.0, 4.5, 'cone'),
        part(s.circle(-26.5, 3.0, 2.0, 12), 62.5, 66.5),
        part(s.circle(-26.5, 3.0, 2.3, 12), 66.5, 73.0, 6.5, 'cone'),
        # The clock tower: square, a low roof, the big onion, its lantern and a smaller onion.
        part(b(20.0, 28.6, -8.2, 0.4), 0, 47.6),
        part(b(19.6, 29.0, -8.6, 0.8), 47.6, 50.0, 2.4, 'pyramidal'),
        part(s.circle(24.3, -3.9, 3.0, 16), 48.6, 50.6),
        part(s.circle(24.3, -3.9, 4.1, 20), 50.6, 57.0, 6.0, 'onion'),
        part(s.circle(24.3, -3.9, 1.4, 12), 55.5, 59.0),
        part(s.circle(24.3, -3.9, 2.0, 12), 59.0, 65.0, 5.8, 'onion'),
    ]
    # The covered walk on the long north wall, stepping down with the hill, its roof falling inwards.
    for a0, a1, t in ((-41.0, -26.0, 24.5), (-26.0, -11.0, 23.4), (-11.0, 4.0, 22.2), (4.0, 19.0, 20.8), (19.0, 36.5, 19.2)):
        p.append(part(b(a0, a1, -43.4, -33.8), 0, t - 4.5))
        p.append(lean(b(a0, a1, -42.4, -33.8), t - 4.5, t, 4.5, 179))
    p.append(part(b(36.5, 52.0, -43.6, -35.0), 0, 13.5))
    outline = ring([(-55.4, -34.2), (-63.1, -35.9), (-63.7, -48.8), (-39.3, -50.5), (-39.4, -44.3), (51.2, -44.3), (52.3, -53.9), (82.6, -56.7),
                    (74.2, -32.3), (62.0, -33.0), (56.0, 34.0), (40.0, 34.5), (3.0, 42.0), (3.4, 46.1), (-16.0, 52.7), (-28.6, 36.1), (-22.5, 32.0),
                    (-45.8, 16.9), (-49.3, 10.5), (-53.6, 15.7), (-73.0, 3.6), (-64.6, -20.2), (-55.1, -22.2)])
    # From the valley: the keep on the left, the onion of the clock tower on the right, the bastions below.
    mark = ['.#.........',
            '###.....#..',
            '###....###.',
            '###.....#..',
            '#########..',
            '##########.',
            '##.#.#.#.#.',
            '##########.',
            '###########',
            '###########']
    return {'o': [outline], 'p': p, 'v': 335, 'g': mark}
