"""Museum of Neon Art, Glendale: two older shops on South Brand Boulevard made into one museum by Shimoda Design Group (Interior Design,
2016), known by the glazed upper box that hangs over the corner of the new passage to the park.

Plan and heights: measured on the open USGS laser survey of Los Angeles County (2023), moved about 1 m to sit on OpenStreetMap's outline
(way 471957376), which it otherwise matches. Metres above the pavement in front: roof of the hall 4.9 falling to 4.4, its parapet 5.2,
upper box 8.0, bay at the north end 6.7.
Estimated from photographs (neonmona.org, labibfunk.com, cumming-group.com): the underside of the upper box, 4.5, and the line of the ground-floor
wall below it. Left out: the neon diver on the roof, signs, roof machinery, the yard at the back.

`along` runs east, away from Brand Boulevard; `out` runs south, to the passage; 0, 0 is 34.143807, -118.254609.
"""


def draw(h):
    s = h.site(88.5, 34.143807, -118.254609)
    P = h.part
    roof = P(s.box(-7.2, 22, 0, 15.9), 0, 4.95, 0.55, 'skillion')
    roof[5] = 88.5
    box = [(-17, 3.6), (-7, 3.6), (-7, 16.7), (-14.6, 18.9), (-15.9, 19.1), (-16.9, 18.9), (-17.5, 18.1), (-17.6, 16.8), (-17.4, 4.1)]
    p = [roof,
         P(s.box(-7.2, 22, 15.5, 15.9), 4.3, 5.2), P(s.box(-7.2, 22, 0, 0.4), 4.3, 5.2), P(s.box(21.6, 22, 0.4, 15.5), 4.3, 5.2),
         # The ground floor under the upper box, and the box, which overhangs the passage.
         P(s.box(-17, -7.2, 3.6, 15.9), 0, 4.5),
         P(s.ring(box), 4.5, 8.0),
         # The north end: a tall bay at the street between two lower fronts, the raised roof behind, the low back room.
         P(s.box(-16.6, -12, 0, 3.6), 0, 4.55),
         P(s.box(-16.9, -9, -5.4, 0), 0, 6.7),
         P(s.box(-16.6, -12, -8.2, -5.4), 0, 4.6),
         P(s.box(-12, -8.6, -8, -5.4), 0, 6.5), P(s.box(-12, -9, 0, 3.6), 0, 6.5), P(s.box(-9, -7.2, 0, 3.6), 0, 4.95),
         P(s.box(-9, -0.4, -8, 0), 0, 3.6)]
    o = [(-16.6, -8.2), (-0.4, -8.2), (-0.4, 0), (22, 0), (22, 15.9), (-7, 15.9)] + box[2:] + [(-17, 3.6), (-16.9, -5.4), (-16.6, -5.4)]
    return {'o': [s.ring(o)], 'p': p, 'v': 40,
            'g': ['######.....',
                  '#.#.#......',
                  '#.#.#......',
                  '######.....',
                  '.##########',
                  '.#.#.#....#',
                  '.#.#.#....#',
                  '.##########']}
