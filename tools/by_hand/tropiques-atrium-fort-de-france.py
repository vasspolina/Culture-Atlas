"""Tropiques Atrium, Fort-de-France: the theatre complex of 1998 between the boulevard du Général de Gaulle and rue Jacques
Cazotte, a stone front to the boulevard, brick wings with arched tops round an entrance court, a cream fly tower between.

Plan: OpenStreetMap's outline (way 94922085, "Atrium Tropiques", from the French cadastre), about 62 by 83 m, which the Esri
aerial matches; the volumes inside it are read from the aerial. Photographs: the theatre's own site and TripAdvisor's page
for it (the stone boulevard front with the sign, the brick court with the sign over the door, the curved cream south wall).
No height is published. Read from the photographs: the arched brick wing four storeys over a tall ground floor, about 17 m;
the lower brick wing with the door about 14 m; the stone front about 17 m against the people sitting at its foot.
Estimated: the fly tower (24 m, a storey and a half above the brick wing in the court photograph), the inner cream block
(18 m), the hall roof, the north-west block, the east service strip and the south block.
Left out: the glass canopy over the door, the signs, the roof plant and the small white skylight.
`along` runs south-east (bearing 116.6) with the boulevard front, `out` runs south-west to rue Jacques Cazotte.
"""


def draw(h):
    s = h.site(116.6)
    p = [
        h.part(s.box(-9.5, 26.5, -35, -9), 0, 16),                   # the great hall
        h.part(s.box(-9.5, 26.5, -39.2, -35), 0, 17.5),              # its stone front on the boulevard
        h.part(s.box(-8.5, 21, -9, 8), 0, 24),                       # the fly tower
        h.part(s.box(21, 24.4, -9, 10), 0, 8),                       # the service strip on the east side
        h.part(s.box(-20.5, -9.5, -37.5, -20), 0, 12),               # the north-west block
        h.part(s.ring([(-33, -20), (-9.5, -20), (-9.5, 13), (-34.8, 12.3)]), 0, 14),   # the brick wing with the door
        h.part(s.box(-25, -9.5, -13, 4), 0, 18),                     # the cream block inside it
        h.part(s.box(-16.5, -7, 13, 41.2), 0, 17),                   # the arched brick wing on the court
        h.part(s.box(-18, -7, 36, 41.2), 0, 18.5),                   # its end tower
        h.part(s.ring([(-7, 8), (23.9, 8), (22.5, 41.5), (15.8, 41.1), (-7, 39.1)]), 0, 15),   # the south block
        h.part(s.arc(4.2, 31, 0, 13, 20, 160, 14), 0, 15.5),           # the curved cream wall to the south
    ]
    o = [(-7.6, -36.9), (-20.1, -37.5), (-21.0, -19.4), (-33.0, -20.0), (-34.8, 12.3), (-16.5, 13.3), (-18.0, 41.1),
         (-14.0, 41.3), (-13.9, 38.8), (-7.0, 39.1), (-7.2, 42.5), (15.6, 43.8), (15.8, 41.1), (22.5, 41.5), (23.9, 15.6),
         (22.7, 15.6), (23.0, 10.1), (24.4, 10.2), (27.0, -37.4), (-7.5, -39.3)]
    # The brick wing: arched tops over open galleries.
    mark = ['...........',
            '.####......',
            '.####......',
            '.####.###..',
            '.##########',
            '#####.#.#.#',
            '###########',
            '#.###.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [s.ring(o)], 'p': p, 'v': 70, 'g': mark}
