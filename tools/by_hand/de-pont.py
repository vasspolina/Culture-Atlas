"""De Pont, museum of contemporary art, Wilhelminapark 1, Tilburg: the former wool-spinning mill of Thomas de Beer,
converted by Benthem Crouwel Architects (opened 12 September 1992), with a wing for film, photography and video and a
new entrance gate by the same architects (2016, 1,100 m2).

The building is one big mill hall under a sawtooth roof of north lights, with lower flat-roofed sheds and offices
round it: a strip along the street to the west, a lower front along Wilhelminapark to the south-east where the
entrance is, a flat-roofed block on the hall's north-east side and the 2016 wing to the north. OpenStreetMap maps the
whole complex as one outline from the Dutch register (BAG 0855100000281121) without heights; it matches the PDOK
aerial photograph (Actueel_orthoHR) closely and is kept as it is. The parts were read from that aerial photograph
(the hall's corners, the thirteen rows of north lights, the solar-panelled roof of the north wing) and from the
Benthem Crouwel elevation and section of the 2016 extension published on ArchDaily, which give, against their scale
bar, the existing hall at about 5.9 m to its wall head and 6.9 m to the tops of the sheds and the new wing at about
6 m. The front, the street strip and the other sheds at 4.5 m are estimated; nothing is published about them. The
hall measures about 67 by 58 m on the aerial photograph.

`along` runs north-north-east (bearing 20), with the hall's rows of north lights and the park front; `out` runs
east-south-east, towards Wilhelminapark. The origin is the pin, which stands on the hall's south-east edge, near the
entrance front; the park front is at out = 12 to 13 and the hall spans along -46 to 21.5, out -62 to -4.5.
"""

HALL = 5.9        # the mill hall's wall head
SHED = 1.0        # the north lights above it
LOW = 4.5         # the sheds, offices and front round it (estimated)
WING = 6.0        # the north-east block and the 2016 wing


def draw(h):
    s = h.site(20)
    part = h.part
    outline = s.ring([
        (18.7, 13.1), (16.8, 13.0), (-2.9, 12.1), (-30.2, 10.8), (-30.8, 12.5), (-30.0, 12.8), (-30.2, 13.3),
        (-56.7, 4.0), (-54.8, -38.9), (-77.0, -46.6), (-75.6, -55.3), (-8.2, -81.1), (-9.1, -63.8), (21.8, -62.0),
        (21.5, -45.0), (36.4, -44.3), (37.2, -61.4), (52.7, -60.7), (51.4, -65.4), (62.4, -68.2), (62.7, -62.5),
        (63.5, -46.7), (67.0, -46.0), (66.8, -29.9), (36.1, -30.2), (35.7, -22.1), (37.6, -22.0), (37.0, -10.0),
        (37.9, -10.0), (37.9, -9.2), (37.8, -7.2), (37.7, -6.7), (37.1, 13.6), (33.2, 13.4), (33.2, 13.7),
        (20.6, 13.1), (20.6, 15.0), (19.8, 17.2), (18.6, 16.8)])
    p = []
    # The lower sheds round the hall: the street strip, the south-west corner and the park front.
    p.append(part(s.ring([
        (-75.6, -55.3), (-8.2, -81.1), (-9.1, -63.8), (-46.0, -62.3), (-46.0, -4.5), (21.5, -4.5), (21.5, -12.0),
        (37.5, -12.0), (37.1, 13.6), (33.2, 13.4), (20.6, 13.1), (16.8, 13.0), (-2.9, 12.1), (-30.2, 10.8),
        (-30.0, 12.8), (-30.2, 13.3), (-56.7, 4.0), (-54.8, -38.9), (-77.0, -46.6)]), 0, LOW))
    # The block on the hall's north-east side and the 2016 wing beyond it.
    p.append(part(s.ring([
        (21.5, -44.8), (36.4, -44.3), (36.1, -30.2), (35.7, -22.1), (37.6, -22.0), (37.5, -12.0), (21.5, -12.0)]),
        0, WING))
    p.append(part(s.ring([
        (36.4, -44.3), (37.2, -61.4), (52.7, -60.7), (51.4, -65.4), (62.4, -68.2), (62.7, -62.5), (63.5, -46.7),
        (67.0, -46.0), (66.8, -29.9), (36.1, -30.2)]), 0, WING))
    # The mill hall, and its thirteen rows of north lights running with `along`.
    o0, o1 = -62.0, -4.5
    p.append(part(s.box(-46.0, 21.5, o0, o1), 0, HALL))
    n = 13
    w = (o1 - o0) / n
    for i in range(n):
        p.append(part(s.box(-46.0, 21.5, o0 + i * w, o0 + (i + 1) * w), HALL, HALL + SHED, SHED, 'gabled'))
    return {
        'o': [outline],
        'p': p,
        'v': 290,
        'g': [
            '...........',
            '...........',
            '#..#..#..#.',
            '##.##.##.##',
            '###########',
            '#.........#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########',
        ],
    }
