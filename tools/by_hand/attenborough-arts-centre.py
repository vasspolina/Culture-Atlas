"""Attenborough Arts Centre, Lancaster Road, University of Leicester: the timber-clad building of 1997, with a tilted strip of
glass running the length of its roof, and the flat brick gallery wing to its west (GSS Architecture, opened January 2016).

Dates and the gallery architects: the centre's own site. The refit of November 2026 to spring 2027 is indoors.
Measured: walls and roofs, from the Environment Agency's open 1 m laser survey (first return), moved 0.4 m along and 0.6 m towards
the road to fit OpenStreetMap's front (way 38498846). Heights are above the forecourt at the front (72 m above sea level). The
gallery wing stands in a sunken court 3.5 m lower, so from the court it is twice as high as drawn.
OpenStreetMap's outline is not right behind the front: the gallery wing reaches 8 m further west and the back 2 m further south,
as the survey and the aerial picture both show; the plan here is the survey's.
Estimated: the slope of the glass, where the survey partly saw through it.
Seen: the front, the west end and the sunken court in photographs; the back only from the air and in the survey.
Left out: the front balcony, solar panels, and the neighbouring university buildings.

`along` runs along the front to the east-south-east (bearing 115.7), `out` runs away from the road, metres from h.site's point.
"""


def draw(h):
    s = h.site(115.7, 52.624503, -1.125592)
    part, box = h.part, s.box
    p = [
        part(box(-10.2, 12.6, -6.3, 5.7), 0, 7.3),                          # front range
        [[box(-8.6, 12.4, 1, 3.9)], 7.3, 11.6, 3.8, 'skillion', 25.7, 0],   # tilted glass, facing the road
        part(box(-8.6, 12.4, 3.9, 5.7), 7.3, 11.6),                         # its back
        part(box(-9.7, 12.4, 5.7, 17.2), 0, 6.4),                           # back range
        part(box(-4.2, 7.6, 5.7, 7.6), 6.4, 9),                             # raised roofs over the hall
        part(box(-4.5, 7.2, 7.6, 15.7), 6.4, 8),
        part(s.ring([(-34.7, -5.3), (-13.2, -5.3), (-13.2, 16.9), (-24.8, 16.9), (-24.8, 12.4), (-34.7, 12.4)]), 0, 3.5),   # galleries
    ]
    o1 = s.ring([(-10.2, -6.3), (12.6, -6.3), (12.6, 5.7), (12.4, 5.7), (12.4, 17.2), (-9.7, 17.2), (-9.7, 5.7), (-10.2, 5.7)])
    o2 = s.ring([(-34.7, -5.3), (-13.2, -5.3), (-13.2, 16.9), (-24.8, 16.9), (-24.8, 12.4), (-34.7, 12.4)])
    # The front: the strip of glass on the roof, the band of windows under the eaves, the glazed ground floor, the low wing.
    mark = ['.######....',
            '.#.#.##....',
            '########...',
            '#......#...',
            '########...',
            '########...',
            '#..##..####',
            '########.##',
            '#......####',
            '#......####']
    return {'o': [o1, o2], 'p': p, 'v': 175, 'g': mark}
