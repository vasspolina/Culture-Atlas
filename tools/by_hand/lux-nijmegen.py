"""LUX, Marienburg 38, Nijmegen: the arthouse of 2000 by Jos van Eldonk, a red brick gate building whose hollow front
closes the square, with a glass bay over a passage that runs straight through it to the street.

Sources: the national building register (building 0268100000088710: outline), 3DBAG and the AHN lidar surface (one flat
roof), the national aerial (PDOK); photographs of the square side (image-search copies of pictures on lux-nijmegen.nl,
followfox.nl, intonijmegen.com and others) and of the street side (architectuur.org). Architect: architectuur.org and
Dutch Wikipedia; commonaffairs.nl for the street side being made of the cinema halls as separate boxes.
Measured: the outline with the hollow front and the roof at 18 m. The passage's width and place come from two steps in the
registered outline and agree with the street photograph. Read off photographs: the passage's height (9.8 m), the glass bay, the
brown gate on the street and the red boxes that hang over the ground floor beside it (from 4.3 m). Estimated: how far
those boxes stand out. Left out: the glass footbridge to the next building, the letters on the roof, the small white stones.
`along` runs from the square to the street, east-south-east (bearing 105); `out` runs to the right along the front.
"""


def draw(h):
    s = h.site(105, 51.845, 5.867083)
    part = h.part
    p = []
    TOP, PASS, HANG = 18.0, 9.8, 4.3
    front = [(-7.5, -27.1), (-7.4, -24.7), (-7.4, -19.4), (-7.5, -17.7), (-7.7, -14.2), (-7.9, -10.7), (-8.3, -7.2), (-8.7, -3.7),
             (-9.2, -0.2), (-9.5, 1.5), (-10.4, 6.3), (-11.0, 9.1), (-11.7, 12.4), (-12.6, 15.8), (-13.5, 19.1), (-14.0, 20.8)]

    def at(o):
        for (a0, o0), (a1, o1) in zip(front, front[1:]):
            if o0 <= o <= o1:
                return round(a0 + (a1 - a0) * (o - o0) / (o1 - o0), 2)
    B = 10.6                                                    # the wall of the ground floor on the street
    P0, P1 = 1.7, 6.3                                           # the passage
    p.append(part(s.ring([q for q in front if q[1] < P0] + [(at(P0), P0), (B, P0), (B, -27.0)]), 0, TOP))
    p.append(part(s.ring([(at(P1), P1)] + [q for q in front if q[1] > P1] + [(-11.0, 22.0), (9.5, 28.2), (B, 21.0), (B, P1)]), 0, TOP))
    p.append(part(s.ring([(at(P0), P0), (at(P1), P1), (B, P1), (B, P0)]), PASS, TOP))

    # the glass bay on the square: its frame, two posts and a head
    def strip(o0, o1, base, top):
        p.append(part(s.ring([(at(o0) - 0.3, o0), (at(o0), o0), (at(o1), o1), (at(o1) - 0.3, o1)]), base, top))
    strip(0.2, 0.6, 0, 17.0)
    strip(7.4, 7.8, 0, 17.0)
    strip(0.2, 7.8, 17.0, 17.4)
    strip(P0, P1, PASS, PASS + 0.5)
    # the street side: the brown gate, and the halls as boxes over the ground floor
    p.append(part(s.box(B, 11.7, -0.3, P0), 0, TOP))
    p.append(part(s.box(B, 11.7, P1, 8.3), 0, TOP))
    p.append(part(s.box(B, 11.7, P0, P1), PASS, TOP))
    p.append(part(s.box(B, 11.4, -10.6, -0.3), HANG, TOP))
    p.append(part(s.box(B, 11.4, 8.3, 11.2), HANG, TOP))
    p.append(part(s.ring([(B, -27.0), (11.6, -27.0), (12.0, -18.0), (12.6, -10.6), (B, -10.6)]), HANG, TOP))
    p.append(part(s.ring([(B, 11.2), (12.6, 11.2), (12.6, 13.6), (10.2, 28.2), (9.5, 28.2), (B, 21.0)]), HANG, TOP))
    o = front + [(-11.0, 22.0), (9.5, 28.2), (12.6, 13.6), (12.6, 11.2), (11.7, 11.2), (11.7, -10.6), (12.6, -10.6), (11.6, -27.0)]
    mark = ['###########',
            '#.#.##...##',
            '######...##',
            '#.#.##...##',
            '###########',
            '#.#.##...##',
            '#.#.##...##',
            '#.#.##...##',
            '######...##']
    return {'o': [s.ring(o)], 'p': p, 'v': 90, 'g': mark}
