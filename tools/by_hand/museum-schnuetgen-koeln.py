"""Museum Schnütgen, Cologne: the Romanesque church of St. Cäcilien, the low wing of 1956 on its north side by Karl Band, and
the glass-clad extension by Schneider + Sendelbach that has joined it to the shared foyer since 2010 (names and dates as
reported by KuLaDig and the museum's site in search results). The tall Rautenstrauch-Joest-Museum to the north, whose foyer
the two museums share, is not drawn, nor is the church of St. Peter to the south.

Measured: North Rhine-Westphalia's open surface model (0.5 m), terrain model, 20 cm aerial and LoD2 building model
(DENW37AL1000qmwO, qudU, qo2K). Heights are above the paving round the church, 53.3 m above the sea: nave ridge 19.4 m and eaves
15.2, choir 17.5 and 14.2, aisles 6.9 to 9.1, sacristies 10.8, wing 5.6 and 6.6, extension 6.3. The garden lies about 1 m lower.
Photographs seen: from the north-east, the garden, the west front and the plaza (Bing image search thumbnails).
Estimated: the small apse at the end of the south aisle, which trees hide from the aircraft, and the main apse's roof line.
Left out: the west door, dormers, the garden wall.

Frame: h.site(268.2, 50.93471389, 6.95143889), the record's pin: `along` runs west with the nave, `out` north to the garden.
"""


def draw(h):
    s = h.site(268.2, 50.93471389, 6.95143889)
    N, S = 358.2, 178.2

    def lean(pts, base, top, fall, bearing):
        q = h.part(pts, base, top, fall, 'skillion')
        q[5] = bearing
        return q

    P = [
        h.part(s.box(-29.3, 7.2, -9.2, 2.7), 0, 19.4, 4.2, 'gabled'),       # nave
        h.part(s.box(-38.9, -29.3, -8.3, 2.2), 0, 17.5, 3.3, 'gabled'),     # choir
        h.part(s.circle(-38.9, -3.05, 4.6), 0, 14.8, 4, 'cone'),            # apse (the inner half is inside the choir)
        lean(s.box(-29.2, 7.2, -13.8, -9.2), 0, 8.8, 1.7, S),               # south aisle
        lean(s.box(-29.3, 7.2, 2.7, 8.4), 0, 9.1, 2.2, N),                  # north aisle
        h.part(s.circle(-29.1, -11.3, 2.5, 24), 0, 8, 2.2, 'cone'),         # small apse
        h.part(s.box(-39, -34.2, -.5, 8.9), 0, 10.8, 3.3, 'hipped'),        # sacristies
        h.part(s.box(-34.2, -29.4, -.5, 8.9), 0, 10.8, 3.3, 'hipped'),
        h.part(s.box(-17.8, -16.6, 8.4, 11.6), 0, 3),                       # old porch wall in the garden
        h.part(s.box(-7.4, -1.2, 8.4, 27.1), 0, 5.6),                       # wing of 1956
        h.part(s.box(-1.2, 5.3, 8.4, 27.8), 0, 6.6),
        h.part(s.box(5.3, 7.1, 8.4, 27.1), 0, 5.6),
        h.part(s.box(7.1, 8.6, 10.8, 25.9), 0, 6.3),                        # glazed joint
        h.part(s.ring([(8.6, 8), (34.6, 8.4), (34.5, 15.8), (21.4, 15.7), (21.2, 32.3), (8.4, 32.2)]), 0, 6.3),   # extension
    ]
    o = s.ring([(-29.2, -13.8), (7.2, -13.8), (7.2, 8.4), (34.6, 8.4), (34.5, 15.8), (21.4, 15.7), (21.2, 32.3), (8.4, 32.2),
                (8.5, 25.9), (6.9, 27.1), (-7.4, 27.1), (-7.4, 8.4), (-29.4, 8.9), (-39, 8.9), (-39, 1.5), (-41.9, .4), (-43.5, -3.1),
                (-41.9, -6.6), (-38.9, -8.3), (-29.3, -8.3), (-31.6, -11.3)])
    return {
        'o': [o],
        'p': P,
        'v': 235,
        'g': ['...##......',
              '..#########',
              '.##########',
              '.#.#.#.#.##',
              '.##########',
              '###########',
              '###########',
              '#.##.#.#.##',
              '###########'],
    }
