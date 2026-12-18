"""Teatro del Maggio Musicale Fiorentino (Opera di Firenze), Piazzale Vittorio Gui 1, Florence (ABDR Architetti
Associati, Paolo Desideri; built 2008 to 2014, the Sala Zubin Mehta auditorium finished in 2021).

OpenStreetMap outlines the whole complex as one building (relation 3609352, 'Teatro del Maggio Musicale Fiorentino',
wikidata Q18224215) with no heights. The volumes here come from Esri satellite imagery of the roofs, ABDR's photographs
of the building (the view from the north-east over the old railway works; the night view of the stage tower from the
roof terraces), and Wikimedia Commons views from the lawn of Piazza Vittorio Gui, of the long staircase, and from the
campanile of Santa Maria Novella. What they show: a wide plinth whose roofs are terraces and slope up towards the
railway at the back; on it, facing the piazza to the south-east, the marble block of the opera hall, its roof the
open-air cavea stepping down towards the stage tower; behind it the stage tower, a plain box clad in terracotta strips
standing on a recessed glazed storey; a long straight staircase up the north-east side of the hall; stepped terraces
down the south-west side; the auditorium along the north-east edge.

Published: the stage tower 35 m high (the theatre's own site); the inclined hall volume about 38 m by 43 m and 19 m
high above its base (infobuild). Estimated from the photographs and imagery: the hall block's outside size as the
roof shows it (46 m by 60 m), its front top at 27 m and back at 17 m, the foyer storey 7 m, the plinth 14 m at the back
and 7 m at the front, the auditorium 19 m, the stage tower's plan (68 m by 35 m) from its roof in the imagery.
`along` runs north-east along the front, from the south-west terraces towards the auditorium; `out` runs south-east,
from the railway at the back (out = -69) to the piazza (the front at out = 68). Origin: the record's pin, on the hall's
north-west edge, at the foot of the stage tower.
"""


def draw(h):
    s = h.site(34.0, 43.77888, 11.23487)
    part = h.part
    p = []
    # The back wing along the railway: offices, workshops and stores, one level of roof.
    p.append(part(s.box(-55, 78, -69, -33), 0, 14.0))
    # The plinth under the stage tower and the hall's back.
    p.append(part(s.box(-33, 30, -33, 6), 0, 14.0))
    # The north-east wing: its roof terraces fall towards the piazza in bands, round a small court.
    p.append(part(s.box(30, 78, -33, 0), 0, 12.0))
    p.append(part(s.box(30, 78, 0, 26), 0, 10.0))
    p.append(part(s.box(30, 37, 26, 42), 0, 8.5))
    p.append(part(s.box(65, 78, 26, 42), 0, 8.5))
    p.append(part(s.box(30, 72, 42, 68), 0, 7.0))
    # The auditorium (Sala Zubin Mehta) along the north-east edge, its roof a garden.
    p.append(part(s.box(49, 69, -54, 20), 0, 19.0))
    # The stone volume beside the staircase, between the hall and the auditorium.
    p.append(part(s.box(30, 48, -33, 22), 0, 16.0))
    # The long straight staircase up from the piazza along the hall's north-east side, to the terrace at 14 m.
    p.append(part(s.box(14, 30, 6, 20), 0, 14.0))
    for i, (o0, o1) in enumerate(((20, 33), (33, 46), (46, 59), (59, 72), (72, 84), (84, 96))):
        p.append(part(s.box(14, 30, o0, o1), 0, round(12.0 - 2.0 * i, 1)))
    # The south-west flank: broad terraces stepping down from the back to the piazza.
    for i, (o0, o1) in enumerate(((-33, -16), (-16, 1), (1, 18), (18, 35), (35, 52), (52, 68))):
        p.append(part(s.box(-55, -33, o0, o1), 0, round(13.0 - 2.0 * i, 1)))
    # The stage tower: a recessed glazed storey on the terrace, then the box clad in terracotta strips, to 35 m.
    p.append(part(s.box(-39, 25, -31, 0), 14.0, 18.0))
    p.append(part(s.box(-41, 27, -33, 2), 18.0, 35.0))
    # The opera hall: the glazed foyer set back under the marble block, which overhangs it towards the piazza.
    p.append(part(s.box(-31, 12, 6, 62), 0, 7.0))
    p.append(part(s.box(-33, 14, 6, 66), 7.0, 17.0))
    # Its roof, the cavea: rows stepping up from the stage tower to the front edge at 27 m.
    for o0, top in ((14, 19.0), (22, 21.0), (30, 23.0), (38, 25.0), (46, 27.0)):
        p.append(part(s.box(-33, 14, o0, 66), 17.0, top))
    # The ground the complex covers, as OpenStreetMap outlines it.
    outline = [(78.0, -68.7), (33.8, -68.4), (-55.3, -67.8), (-55.3, -30.4), (-55.3, 4.9), (-55.3, 90.7), (-48.7, 90.2),
               (-48.4, 98.0), (-36.7, 98.0), (-36.7, 68.6), (-16.3, 67.9), (9.8, 67.4), (10.4, 96.7), (30.8, 96.2),
               (30.7, 69.2), (71.6, 68.1)]
    o = s.ring(outline)
    # Its mark: the piazza front, the marble block with its slot windows over the glazed foyer, the stage tower behind.
    mark = ['.#######...',
            '.#######...',
            '.########..',
            '.#.#######.',
            '...###.###.',
            '...#######.',
            '...#..#..#.',
            '...#######.',
            '#.........#',
            '##.#.#.#.##',
            '###########']
    # Seen from the lawn of Piazza Vittorio Gui: the camera looks north-west at the front.
    return {'o': [o], 'p': p, 'v': 304, 'g': mark}
