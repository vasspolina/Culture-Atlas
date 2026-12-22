"""LABoral Centro de Arte y Creación Industrial, Gijón: the art centre in the former workshops (talleres) of the
Universidad Laboral.

The Universidad Laboral (Luis Moya Blanco and team, 1946-1957) is a vast complex; the record is an organisation that
occupies its workshop sector, and only the art-centre building it holds is drawn here, not the university. The
workshops are long two-storey halls under north-light sawtooth roofs, laid out as a fishbone: a spine along the south,
three halls running north from it with two garden courts between, and a lower block to the north-east. Andrés Diego
Llaca won the 2002 competition for the sector (Arquitectura 334, 2003) and converted it; the centre opened on 30 March
2007 with about 14,000 m². His addition is the flat-roofed hall on the east side with its long roof light, ending at
the south-east corner in the grey clad entrance volume with its overhang.

Sources: OpenStreetMap relation 2119471 "LABoral Centro de Arte y Creación Industrial" (outline with the two courts,
traced from PNOA), which matches the Esri World Imagery view; the competition plan, elevation and section in
Arquitectura 334; the six Commons photographs of the centre (entrance, halls). Published: opening date, floor area.
Estimated from the elevation drawing and photographs: halls about 9 m to the eaves with sawtooth teeth of about 3 m at
about 9.5 m spacing, the spine 10.5 m, the east hall and entrance volume 12 m. The ground falls to the north and the
north-east block stands a level lower; the model stands it on the same ground.

`along` runs north-north-east (bearing 8°), with the halls; `out` runs east-south-east, square to it. Origin: the pin,
which sits on the middle hall.
"""

B = 8
EAVE, TOOTH = 9.0, 3.0

OUTER = [(-54.3, -72.1), (-65.1, -71.9), (-64.5, 39.0), (-64.4, 43.8), (-83.2, 43.9), (-83.0, 65.4), (13.3, 64.8),
         (13.5, 86.5), (92.4, 85.3), (91.7, -1.0), (69.9, -1.0), (70.2, 47.6), (43.8, 47.7), (43.8, 42.2),
         (51.5, 42.1), (51.2, -1.2), (34.7, -1.9), (34.8, 5.3), (21.7, 4.8), (21.8, -1.0), (21.4, -64.9),
         (-54.3, -64.5)]
COURTS = [[(-54.6, -21.7), (-54.6, -43.9), (-7.5, -44.1), (-7.4, -21.9)],
          [(-7.3, 0.2), (-7.2, 22.4), (-54.4, 22.6), (-54.5, 0.5)]]


def draw(h):
    s = h.site(B)
    part = h.part
    p = []

    def teeth(a0, a1, o0, o1, n, eave=EAVE):
        """Sawtooth over a hall: n north-light teeth, each roof falling to the south."""
        step = (a1 - a0) / n
        for i in range(n):
            lo = a0 + i * step
            p.append([[s.box(lo, lo + step, o0, o1)], eave, eave + TOOTH, TOOTH, 'skillion', (B + 180) % 360, 0])

    # The spine along the south front, running west into the rest of the workshops.
    p.append(part(s.box(-65.0, -54.5, -72.0, 42.0), 0, 10.5))
    # The three halls running north from it, and the band that joins them north of the courts.
    halls = [(-65.0, -44.0), (-21.8, 0.2), (22.5, 42.0)]
    for o0, o1 in halls:
        p.append(part(s.box(-54.5, -7.3, o0, o1), 0, EAVE))
        teeth(-54.5, -7.3, o0, o1, 5)
    p.append(part(s.box(-7.3, 21.5, -65.0, 42.0), 0, EAVE))
    teeth(-7.3, 21.5, -65.0, 42.0, 3)

    # Diego Llaca's east hall, flat-roofed, with its long roof light; the halls continue north of it.
    p.append(part(s.box(-64.4, -8.0, 42.0, 65.0), 0, 12.0))
    p.append(part(s.box(-60.0, -24.0, 47.0, 54.0), 12.0, 12.8))
    p.append(part(s.box(-8.0, 13.0, 42.0, 65.0), 0, EAVE))
    teeth(-8.0, 13.0, 42.0, 65.0, 2)
    # The entrance volume at the south-east corner: a clad box carried over the doors, a solid pier at its east side.
    p.append(part(s.box(-83.1, -64.4, 43.9, 65.2), 5.0, 12.0))
    p.append(part(s.box(-83.1, -64.4, 57.0, 65.2), 0, 5.0))

    # The lower north-east block: a ring of halls round an open yard on the west.
    p.append(part(s.ring([(13.2, 65.0), (13.4, 86.5), (92.2, 85.5), (91.7, -1.0), (70.0, -1.0), (70.1, 47.6),
                          (51.4, 47.6), (51.2, -1.1), (21.6, -1.0), (21.5, 65.0)]), 0, EAVE))
    teeth(13.2, 21.5, 65.0, 86.5, 1)
    teeth(21.5, 51.3, -1.0, 86.5, 3)
    teeth(51.3, 70.0, 47.6, 86.5, 2)
    teeth(70.0, 91.8, -1.0, 85.5, 2)

    outline = [s.ring(OUTER)] + [s.ring(c) for c in COURTS]
    mark = [
        '...........',
        '...........',
        '.#..#..#..#',
        '.##.##.##.#',
        '.#########.',
        '.#########.',
        '.#.#.#.#.#.',
        '.#########.',
        '###########',
        '...........',
        '...........',
    ]
    return {'o': outline, 'p': p, 'v': 315, 'g': mark}
