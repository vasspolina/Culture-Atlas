"""Blackfriars Theatre and Arts Centre, Spain Lane, Boston (Lincolnshire): the surviving stone hall of the Dominican friary, a
long two-storey range with a steep tiled roof along the lane, with the theatre built behind it in the 1960s: a wide
auditorium roof running back from the hall's ridge, a taller stage, and the brick houses of Spain Court that belong to it.

Measured: plan and all roof levels, from the Environment Agency's open 1 m laser survey (first return), moved 1.5 m west and
1 m south to fit OpenStreetMap's buildings; the hall's street wall and east gable then fall on the mapped line (OpenStreetMap
relation 2538878, which takes the whole block round a court as one building). Heights are above Spain Lane (4.7 m above sea level).
Which rooms are the theatre's: from a picture with the parts marked, in lincsonline.co.uk's report on the theatre's
practice studio (the hall, and the Spain Court houses as far as the second chimney).
Estimated: the eaves of the hall and houses, read where the survey's roof slopes meet the walls.
Seen: the lane front from both ends and the east gable with Spain Court in photographs; the rest from the air only.
Left out: the brick house at the west end, the last house of Spain Court and the long range to the south (not the theatre's),
chimneys, dormers and the hanging sign.

`along` runs east beside Spain Lane (bearing 83), `out` runs south, away from the lane, metres from h.site's point.
"""


def draw(h):
    s = h.site(83, 52.976171, -0.022228)
    part, box, ring = h.part, s.box, s.ring
    def roof(r, base, top, rise, shape, falls): return [[r], base, top, rise, shape, falls, 0]
    p = [
        roof(box(-24.3, 3.1, -4.5, 4.5), 0, 9.9, 4.8, 'gabled', 173),           # friary hall
        roof(box(-24.3, -12.3, 0, 10.9), 0, 9.9, 1.3, 'skillion', 173),         # auditorium
        part(box(-12.3, -4.4, 3.6, 13.2), 0, 10.4),
        part(box(-13.4, -4.4, 13.2, 16.4), 0, 8.7),
        roof(box(-22, -13.4, 10.9, 19.4), 0, 13.1, .9, 'gabled', 83),           # stage
        part(box(-24.9, -22, 4.5, 19.4), 0, 7),
        roof(box(-5.5, 3.1, 4.5, 17.6), 0, 9.1, 3.5, 'gabled', 83),             # houses on Spain Court
    ]
    outline = ring([(-24.3, -4.5), (3.1, -4.5), (3.1, 17.6), (-5.5, 17.6), (-5.5, 16.4), (-13.4, 16.4), (-13.4, 19.4), (-24.9, 19.4), (-24.9, 4.5), (-24.3, 4.5)])
    # The long stone hall on the lane: steep roof, small upper windows, the timber doorway.
    mark = ['.#########.',
            '###########',
            '###########',
            '...........',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '######..###',
            '######..###']
    return {'o': [outline], 'p': p, 'v': 218, 'g': mark}
