"""Glyptothek, Munich (Leo von Klenze for Ludwig I, 1816 to 1830; bombed 1944, reopened 1972).

OpenStreetMap outlines the museum well: four wings, about 65 by 67 m, round a square court (the hole), the Ionic portico
standing forward on the Koenigsplatz side and the small portico on the back. It stands the wings as one gabled block to
15 m with an 8 m roof and the portico as a flat box to 20 m. Here the mapped outline and court are kept and the heights
are redrawn from photographs (Wikimedia Commons: the front from the Koenigsplatz, 2013 and 2023; the west side from the
Arcisstrasse corner; the back from the park, two views) and Johann Soeltl's plan of 1838 (wing and court depths).

Published: single storey, the rooms round a court, the vestibule behind the portico higher than the halls; a portico
of twelve Ionic columns under a pediment (German Wikipedia: eight across the front, four behind in the plan).
Estimated from the photographs (front scaled to the mapped 65.3 m): the cornice of all four wings about 9.8 m, the front
wing carrying an attic to 11.3 m; low metal roofs behind the parapets, about 1 to 1.5 m; the portico's columns standing
on a 1 m plinth to 12.8 m, its entablature to 15.6 m and the pediment's apex at 19.1 m, its roof running back over the
vestibule to the court; the columns 1.3 m thick on centres 3.3 m apart. The back portico, four columns under a pediment,
from the back views (10.2 m wide, cornice about 10.3 m, apex about 12.6 m). Wing depths about 14 m (the plan).

`along` runs east-south-east (113 degrees) along the Koenigsplatz front, from its south-west corner (along = 0) to the
south-east corner (along = 65.3); `out` runs square to it, positive towards the Koenigsplatz, so the front wall is
out = 0, the portico stands forward to out = 4.5 and the back wall is out = -66.7. The court: along 13.7 to 50.2,
out -15.7 to -52.9.
"""


def draw(h):
    s = h.site(112.96, 48.146402, 11.565248)
    part = h.part

    outer = [[11.565498, 48.146332], [11.565248, 48.146402], [11.5656, 48.146957], [11.565941, 48.146861],
             [11.565968, 48.146904], [11.566093, 48.146868], [11.566064, 48.146822], [11.566408, 48.146725],
             [11.566058, 48.146173], [11.5658, 48.146246], [11.565777, 48.146209], [11.565625, 48.146252],
             [11.565474, 48.146295], [11.565498, 48.146332]]
    court = [[11.565696, 48.146791], [11.565501, 48.146484], [11.565577, 48.146462], [11.565587, 48.146478],
             [11.56589, 48.146392], [11.565882, 48.146379], [11.565954, 48.146359], [11.566148, 48.146664],
             [11.565696, 48.146791]]

    def gable(ring, base, top, roof):
        """A gabled roof whose ridge runs across the longer side (the pediment faces along `out`)."""
        return [[ring], base, top, roof, 'gabled', None, 1]

    # The four wings round the court, to the cornice.
    body = s.ring([(0, 0), (65.3, 0), (65.3, -66.7), (37.6, -66.7), (37.6, -72.3), (27.4, -72.3), (27.4, -67.1),
                   (0, -67.1)])
    p = [[[body, court], 0, 9.8, 0, '', None, 0]]
    # The attic over the front wing, and the low roofs behind the parapets.
    p.append(part(s.box(0, 65.3, 0, -15.7), 9.8, 11.3))
    p.append(part(s.box(0.6, 64.7, -0.6, -15.1), 11.3, 12.3, 1.0, 'hipped'))
    p.append(part(s.box(0.6, 13.7, -15.7, -66.4), 9.8, 11.2, 1.4, 'hipped'))
    p.append(part(s.box(50.2, 64.7, -15.7, -66.1), 9.8, 11.2, 1.4, 'hipped'))
    p.append(part(s.box(13.7, 50.2, -52.9, -66.2), 9.8, 11.2, 1.4, 'hipped'))

    # The portico on its plinth: eight columns across the front, four behind, the walls of the vestibule behind them.
    A0, A1, MID = 19.9, 44.6, 32.25
    p.append(part(s.box(A0, A1, 4.5, 0), 0, 1.0))
    for i in range(8):
        p.append(part(s.circle(MID + (i - 3.5) * 3.3, 3.6, 0.65, 12), 1.0, 12.8))
    for i in range(4):
        p.append(part(s.circle(MID + (i - 1.5) * 3.3, 0.9, 0.65, 12), 1.0, 12.8))
    # The vestibule, higher than the halls, from behind the porch to the court.
    p.append(part(s.box(A0 + 1.2, A1 - 1.2, 0, -15.7), 0, 15.6))
    # The entablature over porch and vestibule, and the pediment's roof running back to the court.
    p.append(part(s.box(A0, A1, 4.5, -15.7), 12.8, 15.6))
    p.append(gable(s.box(A0, A1, 4.5, -15.7), 15.6, 19.1, 3.5))

    # The back portico: four columns under a pediment, on a low plinth.
    p.append(part(s.box(27.4, 37.6, -66.7, -72.3), 0, 0.8))
    for i in range(4):
        p.append(part(s.circle(32.5 + (i - 1.5) * 2.9, -71.4, 0.45, 12), 0.8, 8.8))
    p.append(part(s.box(27.4, 37.6, -66.7, -72.3), 8.8, 10.3))
    p.append(gable(s.box(27.4, 37.6, -66.7, -72.3), 10.3, 12.6, 2.3))

    # Its mark: the Koenigsplatz front, the pediment over the columns between the two wings with their niches.
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '..#######..',
            '####.#.####',
            '#.##.#.##.#',
            '####.#.####',
            '###########']
    # Seen from the Koenigsplatz, looking north-north-east at the portico.
    return {'o': [outer, court], 'p': p, 'v': 23, 'g': mark}
