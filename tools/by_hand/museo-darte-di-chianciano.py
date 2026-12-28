"""Museo d'Arte di Chianciano, Viale della Liberta 280, Chianciano Terme: a former hotel (en.wikipedia) of four storeys, its front of five windows
turned to the avenue under a hipped roof, with a raised room over the middle; a flat-roofed link and a rear block with sloping roofs behind.

Measured, from Tuscany's open data: the plan (building survey of 2010, one unit for front, link and rear block; its front line laid on the 2019 aerial)
and the roofs (2021 1 m surface model: front eaves 14.1, ridge 16.7, middle room 17.0 to 17.3, link 14.3, rear eaves 14.3 to ridge 16.4 above 459.34 m). Heights here count from
the terrace before the door, 0.4 m higher. The avenue lies about 2 m below that terrace, which is not drawn, nor are the steps up to it.
The building was told apart from its neighbours by its number: OpenStreetMap gives 286 and 288 to the two hotels just south, and no other building fits
the front in the photographs (five windows, middle room, terrace with steps).
Photographs seen: the front by night (biennalechianciano.org) and from below by day (artnewsreport.com, tripadvisor). No open view of the sides or the back.
Estimated: the width of the middle room (4.7 m, from the night photograph) and the roof planes of the rear block, whose north edge steps along the road.

Frame: h.site(24.7, 43.0502, 11.81985): `along` runs north-east with the front, `out` south-east to the avenue; the front faces `out`.
"""


def draw(h):
    s = h.site(24.7, 43.0502, 11.81985)

    def lean(ring, high, low, falls):
        q = h.part(s.ring(ring), 0, high, high - low, 'skillion')
        q[5] = falls
        return q
    return {
        'o': [s.ring([(-6.9, 11.4), (13, 11.4), (13, -.4), (14.4, -.9), (14.4, -8.5), (9.3, -8.5), (9.3, -13.8), (7.9, -13.8), (7.9, -17.5), (5.5, -17.5), (2.3, -23),
                      (2.4, -25), (-6.9, -25), (-6.9, -5.3), (-5.1, -5.3), (-5.1, .5), (-6.9, .5)])],
        'p': [
            h.part(s.box(-6.9, 13, -.4, 11.4), 0, 16.3, 2.6, 'hipped'),                  # front block
            h.part(s.box(.7, 5.4, 5.5, 11.5), 0, 16.9, .9, 'hipped'),                    # raised room over the door
            h.part(s.box(.9, 8.3, -.6, 4.6), 0, 16),                                     # flat roof behind it
            h.part(s.box(-5.1, 8.4, -7.9, -.4), 0, 13.9),                                # link
            h.part(s.box(8.4, 14.4, -8.5, -.9), 0, 3.9),                                 # one-storey terrace room on the road
            lean([(-6.9, -21), (.2, -20), (1.2, -13.8), (1.5, -7.9), (-6.9, -7.9)], 16, 13.9, 204.7),    # rear block: south slope
            lean([(-6.9, -25), (2.4, -25), (2.3, -23), (.2, -20), (-6.9, -21)], 15.8, 13.9, 294.7),      # west end
            lean([(2.3, -23), (5.5, -17.5), (1.2, -13.8), (.2, -20)], 15.9, 13.9, 354.5),                # slanting side
            lean([(5.5, -17.5), (7.9, -17.5), (7.9, -13.8), (9.3, -13.8), (9.3, -7.9), (1.5, -7.9), (1.2, -13.8)], 16, 14.1, 24.7),
        ],
        'v': 270,
        'g': ['....###....',
              '...#####...',
              '###########',
              '.##.#.#.##.',
              '.#########.',
              '.##.#.#.##.',
              '.#########.',
              '.##.#.#.##.',
              '.#########.',
              '.##.#.#.##.',
              '.####.####.'],
    }
