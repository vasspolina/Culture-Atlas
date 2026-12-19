"""Ruhr Museum, in the coal washery (Kohlenwäsche, A14) of Zollverein Shaft XII, Essen (Fritz Schupp and Martin Kremmer,
1930-32; converted by OMA with Heinrich Böll, 2006-10, with the orange-lit exterior escalator).

Only the washery is drawn: the belt bridges, the corner tower and the coke-coal bunker (A16) beside it are separate
structures. Sources: the LVR KuLaDig entry by Walter Buschmann (2010) gives 91 m by 34 m by 37 m, three sections each about
30 m long, the northern one about 8 m taller, raised on concrete columns over five tracks, with two concrete bunker towers
carried above the roof at the corners of the north gable; OMA's long section (published by Metalocus) gives the levels
P6, P12, P17, P21, P24, P30, P38 and P45, the entrance at 24 m, and a box on the roof over the middle section reaching
P45; Wikipedia gives the escalator up to the 24 m level. Photographs: Wikimedia Commons "Ruhrmuseum Kohlenwäscheanlage
Coalwash Zeche Zollverein Essen.jpg" (from the southeast: the south front with the RUHR MUSEUM letters, the dark box on the
roof, the north section and its concrete tower behind, the escalator rising to a glazed head on the east side),
"Kohlenwäsche-Ruhrmuseum-Zeche-Zollverein-2026.jpg" (the north gable square on: two concrete towers and a brick middle
tower), "Zollverein3978.jpg" (the escalator from its foot at night), and the Metalocus construction photographs.
OpenStreetMap's outline (way 35573623) is a 30.7 m by 92 m rectangle and is kept; the escalator's plan is OpenStreetMap's
glazed bridge (way 344134931) from the east wall to its foot about 59 m away.
Published: 37 m main roof, about 45 m north section (KuLaDig, OMA's P45), the 24 m entrance, the 6 m storey. Estimated
from the photographs and the section: the north section's length (25 m), the corner towers at 46 m, the roof box's plan
(30 m by 20 m, set back from the east front) and its top at 44.5 m, the recess of the concrete bunker wall under the brick
on the east side, the tube's height of 4.5 m.
`along` runs north up the west wall from the southwest corner (0 to 92 m); `out` runs east across the building, the east
wall at out = 30.7.
"""
import math


def draw(h):
    sw, nw, se = [7.04186, 51.485735], [7.0420778, 51.4865512], [7.0422969, 51.4856898]
    k = math.cos(math.radians(sw[1])) * 111320
    bearing = math.degrees(math.atan2((nw[0] - sw[0]) * k, (nw[1] - sw[1]) * 111320))
    s = h.site(bearing, sw[1], sw[0])
    part = h.part
    L = round(s.of(nw)[0], 1)          # about 92
    W = round(s.of(se)[1], 1)          # about 30.7
    p = []
    # The ground storey: concrete columns and bunker walls over the tracks, a little behind the fronts above.
    for a0, a1 in ((0.8, 30), (30, 67), (67, 83)):
        p.append(part(s.box(a0, a1, 0.8, W - 0.8), 0, 6.3))
    p.append(part(s.box(83, L - 0.8, 8.0, W - 8.0), 0, 6.3))
    # The main body to the 37 m roof: the south and middle sections, brick on steel frame above the bunkers.
    # On the east side the steel frame comes down to 6 m only in the south section; along the middle the bare concrete
    # bunkers stand a little behind the brick up to 17.3 m.
    p.append(part(s.box(0, 30, 0, W), 6.3, 37.0))
    p.append(part(s.box(30, 67, 0, W - 2.0), 6.3, 17.3))
    p.append(part(s.box(30, 67, 0, W), 17.3, 37.0))
    # The box on the roof over the middle section (visitor centre and offices), dark, set back from the east front.
    p.append(part(s.box(37, 67, 4.0, W - 6.0), 37.0, 44.5))
    # The north section, about 8 m taller than the rest.
    p.append(part(s.box(67, L, 0, W), 6.3, 44.0))
    # The north gable: two concrete bunker towers at its corners, carried above the roof, and the brick middle tower
    # where the raw-coal belt bridge came in.
    p.append(part(s.box(83, L, 0, 8.0), 0, 46.0))
    p.append(part(s.box(83, L, W - 8.0, W), 0, 46.0))
    p.append(part(s.box(L - 3.0, L + 1.5, 9.7, 20.6), 0, 46.5))
    # The escalator: a glazed tube from its foot east of the building up to the 24 m entrance hall, in steps.
    top_a, top_o = s.of([7.0423593, 51.4859238])          # the middle of its end at the east wall
    foot_a, foot_o = s.of([7.0431169, 51.486163])          # the middle of its foot
    n, half, tube = 12, 3.0, 4.5
    da, do = top_a - foot_a, top_o - foot_o
    run = math.hypot(da, do)
    ua, uo = da / run, do / run                             # up the escalator
    va, vo = -uo, ua                                        # across it
    for i in range(n):
        t0, t1 = i / n, (i + 1) / n
        a0, o0 = foot_a + da * t0, foot_o + do * t0
        a1, o1 = foot_a + da * t1, foot_o + do * t1
        ring = s.ring([(a0 + va * half, o0 + vo * half), (a1 + va * half, o1 + vo * half),
                       (a1 - va * half, o1 - vo * half), (a0 - va * half, o0 - vo * half)])
        p.append(part(ring, round(24.0 * t0, 2), round(24.0 * t1 + tube, 2)))
    # The glazed head where the tube enters the east front at the 24 m level.
    p.append(part(s.box(top_a - 4.5, top_a + 4.5, W - 1.0, W + 2.0), 23.0, 29.5))
    o = [s.ring([(0, 0), (L, 0), (L, W), (0, W)])]
    esc = [[7.0423513, 51.4858942], [7.0423673, 51.4859534], [7.0430984, 51.4861856], [7.0431066, 51.4861758],
           [7.0431154, 51.4861649], [7.0431252, 51.4861529], [7.0431354, 51.4861403]]
    o.append(esc + [esc[0]])
    # Its mark: the washery from the southeast, the taller north end behind, the escalator running down to the right.
    mark = ['....##.....',
            '..####.....',
            '######.....',
            '######.....',
            '######.....',
            '########...',
            '######.##..',
            '######..##.',
            '######...##',
            '######....#',
            '#.##.#.....']
    # Seen from the southeast, as in the photographs: the camera looks north-northwest at the south front and the east side.
    return {'o': o, 'p': p, 'v': 330, 'g': mark}
