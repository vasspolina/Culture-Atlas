"""The S. H. Ervin Gallery, Observatory Hill, Sydney: the one-storey school building of 1856 behind the old Fort Street School.

A brick and sandstone block with a half-round bow in the middle of each long side, low walls ending in a cornice, and a shallow
hipped roof behind it with a second, smaller hipped roof raised on top for the skylights. Architect and date from the National
Trust of Australia's own pages and the gallery's site history: Henry Robertson, 1856.
Plan: OpenStreetMap's outline, whose west end was brought in 0.7 m to the roof on the aerial; the raised roof is measured on the
same aerial (Esri). Height: about 5.4 m to the top of the cornice, worked out from a photograph of the north side (bow and wall
prove equally high). Estimated: how far the two roofs rise. Only the north side was seen from the ground.
Left out: the National Trust Centre beside it, the cafe court between the two, and the small lean-to at the south-west corner.
`along` runs east-south-east (bearing 103.8) with the long sides, `out` runs south-south-west.
"""


def draw(h):
    s = h.site(103.8, -33.86136, 151.20433)
    north, south = (1.4, -6.9, 4.8), (1.1, 10.4, 4.5)
    p = [h.part(s.box(-12, 14.9, -7, 10.9), 0, 5.4),
         h.part(s.arc(*north[:2], 0.01, north[2], 180, 360), 0, 5.4),
         h.part(s.arc(*south[:2], 0.01, south[2], 0, 180), 0, 5.4),
         h.part(s.box(-11.2, 14.1, -6.2, 10.1), 5.4, 7, 1.6, 'hipped'),
         h.part(s.box(-7, 10.4, -1.6, 6.2), 5.4, 7.8, 1.1, 'hipped')]
    o = s.arc(*north[:2], 0.01, north[2], 180, 360)[:25]
    q = s.arc(*south[:2], 0.01, south[2], 0, 180)[:25]
    ring = [s.at(-12, -7)] + o + [s.at(14.9, -7), s.at(14.9, 10.9)] + q + [s.at(-12, 10.9)]
    mark = ['...........',
            '...#####...',
            '.#########.',
            '###########',
            '...#####...',
            '####...####',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '####...####',
            '###########']
    return {'o': [ring + [ring[0]]], 'p': p, 'v': 194, 'g': mark}
