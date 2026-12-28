"""Arp Museum Bahnhof Rolandseck, Remagen: three buildings joined under the hillside by a tunnel and a lift shaft. By the Rhine the old
railway station, a long house between two gabled end blocks on a stone podium; behind the tracks a low white exhibition hall; on the hill
Richard Meier's white building with its tall wall, the louvred gallery, the bridge and the glass cone of the lift tower.

Measured: plans, eaves and ridges from Rhineland-Palatinate's open building model (LoD2), checked on the state's 20 cm aerial.
Seen: the river front and the podium, all sides of Meier's building, oblique aerials of the whole group (arpmuseum.org, press, aerial archives).
Estimated: storey levels of podium, balcony and glass canopy (scaled from the river front), the tall wall (22 m), Meier's east wing (16 m),
louvred gallery, terrace, bridge and garden walls, and the lean of the cone.
The hill is not drawn: the page's ground is flat, so each building stands on its own ground (station 62 m, hall 65 m, Meier's building
98 m above sea). The cone's lowest 6 m, on the slope, are therefore missing. Tunnel, tracks and the island platform are left out.

`along` runs north down the Rhine (bearing 356), `out` runs east to the river.
"""
import math


def draw(h):
    s = h.site(356, 50.6316, 7.2060)
    b, r, part = s.box, s.ring, h.part
    p = []

    def roof(ring, base, top, rise, d):
        q = part(ring, base, top, rise, 'gabled')
        q[5] = d
        p.append(q)

    # --- the station ---
    p.append(part(b(-46, 13, 67, 87.3), 0, 4.7))                         # stone podium
    p.append(part(b(-26, -11.2, 87.3, 90), 0, 4.7))                      # portal block, stairs down both sides
    for i in range(5):
        z = 4.7 * (5 - i) / 6
        p += [part(b(-11.2 + 1.2 * i, -10 + 1.2 * i, 87.3, 89.4), 0, z), part(b(-27.2 - 1.2 * i, -26 - 1.2 * i, 87.3, 89.4), 0, z)]
    roof(b(-30.2, -6.8, 72, 82.4), 4.7, 17.3, 1.4, 86)                  # the long middle
    roof(b(-39.8, -30.2, 71.4, 82.8), 4.7, 18.6, 1.4, 356)                # the two gabled end blocks
    roof(b(-6.8, 2.5, 71.4, 82.8), 4.7, 18.6, 1.4, 356)
    p += [part(b(-45, 12, 82.8, 87), 9.7, 10.2), part(b(-45, 12, 82.8, 87), 14.2, 14.5)]    # balcony and glass canopy
    p += [part(b(2.5, 12, 71.4, 82.8), 9.7, 10.2), part(b(2.5, 12, 71.4, 82.8), 14.2, 14.5)]
    p += [part(b(a - .15, a + .15, 86.5, 86.8), 4.7, 14.2) for a in (-44.8, -37.7, -30.6, -23.5, -16.4, -9.3, -2.2, 4.9, 11.8)]
    p.append(part(b(-45, 13, 66.7, 71.4), 8.6, 8.9))                     # canopy on the platform
    p += [part(b(a - .15, a + .15, 67.6, 67.9), 4.7, 8.6) for a in (-44, -30, -16, -2, 12)]
    p.append(part(b(-55.1, -46, 74.9, 82.5), 0, 13.1, 4.2, 'hipped'))     # slate house at the south end, its gable to the river
    roof(b(-51.7, -46, 78.7, 87.6), 0, 12.2, 3.2, 356)
    p += [part(b(16.7, 32.6, 75, 83.2), 0, 12.3), part(b(20.5, 32, 76.5, 82.6), 12.3, 13.1),   # dark annex and its glass bridge
          part(b(12, 16.7, 74.9, 78.2), 9.5, 13)]

    # --- the white hall behind the tracks ---
    p += [part(b(-21.6, 19.3, 32.7, 45.9), 0, 6.2),
          part(b(-21.6, 19.3, 45.4, 45.9), 6.2, 7.2), part(b(-21.6, -21.1, 32.7, 45.4), 6.2, 7.2), part(b(18.8, 19.3, 32.7, 45.4), 6.2, 7.2),
          part(b(-21.1, 18.8, 32.7, 38), 6.2, 7.2), part(b(-1.5, 15, 41, 42.8), 6.2, 7.3),
          part(b(13.7, 19.2, 13.4, 32.7), 0, 4.9)]                       # the arm that enters the hill

    # --- Meier's building ---
    p += [part(b(1.5, 46.7, -55.4, -42.3), 0, 19.6),                     # main body
          part(b(46.7, 53.7, -52.6, -42.5), 2.5, 19.6),                  # north block, hung in front of the terrace wall
          part(b(38.2, 49.5, -59.8, -55.4), 0, 19.6),                    # west bay
          part(b(-1.5, 52.7, -42.3, -41.3), 0, 22),                      # the tall wall
          part(b(5.7, 23.7, -41.3, -38.8), 0, 14.5),                     # glazed joint
          part(b(5.7, 23.7, -38.8, -31), 0, 11.5), part(b(14, 23.7, -38.8, -31), 11.5, 16),      # east wing, open at its south end
          part(b(5.7, 6.4, -38.8, -31), 11.5, 16), part(b(6.4, 14, -38.8, -38), 11.5, 16),
          part(b(4.5, 25, -31, -30.3), 0, 9), part(b(4.5, 6, -31, -30.3), 9, 14.5), part(b(9, 25, -31, -30.3), 9, 14.5),
          part(b(4.5, 25, -31, -30.3), 14.5, 16),
          part(b(23.7, 52.5, -41.3, -33.4), 0, 4.8),                     # terrace
          part(b(23.7, 46.7, -41.3, -39.2), 4.8, 8.8),                   # glass storey
          part(r([(23.7, -41.3), (46.7, -41.3), (46.7, -37.6), (23.7, -36.3)]), 8.8, 15.5),      # louvred gallery
          part(b(13.4, 14, -74, -55.4), 0, 6.5), part(b(22.9, 24.7, -74, -55.4), 0, 6.5),        # walls of the entrance court
          part(b(49.5, 71, -55.8, -55.4), 0, 4.0)]                       # wall into the meadow
    # the cone of the lift tower: its south side slopes, its north side stands nearly upright
    n = 9
    for i in range(n):
        t = (i + .5) / n
        p.append(part(s.circle(12 + 1.7 * t, -18.8, 4.9 - 1.3 * t, 28), round(12.8 * i / n, 2), round(12.8 * (i + 1) / n, 2)))
    p.append(part(s.circle(13.7, -18.8, 2.6, 28), 12.8, 14.2))
    p += [part(b(14.6, 17.8, -30.3, -14.6), 4.4, 4.9), part(b(14.9, 17.5, -30.3, -15.6), 4.9, 7.6),    # the bridge, past the cone to a balcony
          part(b(14.6, 17.8, -30.3, -15.4), 7.6, 8.0)]

    mark = ['.....#####.',
            '...#.#####.',
            '...#.#####.',
            '...........',
            '###.....###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###.#.#.###']
    o = [b(-55.1, 13, 67, 87.6), b(16.7, 32.6, 75, 83.2), b(-21.6, 19.3, 32.7, 45.9), b(13.7, 19.2, 13.4, 32.7),
         r([(1.5, -55.4), (38.2, -55.4), (38.2, -59.8), (49.5, -59.8), (49.5, -52.6), (53.7, -52.6), (53.7, -33.4), (23.7, -33.4),
            (23.7, -30.3), (5.7, -30.3), (5.7, -41.3), (1.5, -41.3)]), s.circle(12, -18.8, 4.9, 28)]
    # From the river, a little from the south: the station, the hall and Meier's building above them.
    return {'o': o, 'p': p, 'v': 290, 'g': mark}
