"""Museum of Asian Art (Muzium Seni Asia), Universiti Malaya, Kuala Lumpur: a square three-storey block with blind panels
hung in front of its walls between brown piers, under a deep overhanging roof edge that carries the name; a flat concrete
canopy over the entrance at the north-east corner.

Size and place are OpenStreetMap's outline (24.4 x 29.2 m, three floors), which is the roof's edge on Esri's satellite
pictures of 2017 to 2026; the raised box on the roof and the canopy are read there too. The north front is drawn from the
photograph on ASEMUS and Culture360, the only outside view found: four bays, the outer one behind the canopy. No height is
published: 12 m is an estimate from three equal storeys. The other three sides were not seen and are left plain. The
ground rises about 1.7 m along the front to the west; it is drawn level.
`along` runs 90 degrees, east; `out` runs 180 degrees, south, away from the front.
"""


def draw(h):
    s = h.site(90, 3.1182613, 101.6532152)
    p = []
    A0, A1, O0, O1 = -16.6, 7.7, -7.5, 21.7

    def add(a0, a1, o0, o1, base, top):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    R = 1.9      # how far the roof's edge stands out
    N = O0 + R   # the north wall
    add(A0 + R, A1 - R, N, O1 - R, 0, 10.7)
    # The roof: its deep edge, the flat inside it, the raised box.
    add(A0, A1, O0, O1, 10.6, 11.5)
    for r in ((A0, A1, O0, O0 + .3), (A0, A1, O1 - .3, O1), (A0, A0 + .3, O0, O1), (A1 - .3, A1, O0, O1)):
        add(*r, 10.6, 12)
    add(-8, 1, 2.3, 8.8, 11.5, 12.9)
    # The north front: piers, and a blind panel on each of the two upper floors of every bay.
    w = (A1 - A0 - 2 * R) / 4
    for i in range(5):
        a = A0 + R + i * w
        add(max(a - .3, A0 + R), min(a + .3, A1 - R), N - .45, N, 0, 10.7)
    for i in range(4):
        a = A0 + R + i * w
        for b, t in ((3.4, 6.6), (7.1, 10.1)):
            add(a + .45, a + w - .45, N - 1.1, N, b, t)
    # The entrance canopy on its pillars.
    add(2, 11, -13, -7.2, 3.1, 4.1)
    for a in (3, 10):
        for o in (-12, -8):
            add(a - .25, a + .25, o - .25, o + .25, 0, 3.1)
    # The roof's edge, two rows of panels, the canopy at one side.
    mark = ['###########',
            '###########',
            '...........',
            '##.###.###.',
            '##.###.###.',
            '...........',
            '####.###.##',
            '####.###.##',
            '####.......',
            '#..#.###.##',
            '#..#.###.##']
    out = [(A0, O0), (2, O0), (2, -13), (11, -13), (11, -7.2), (A1, -7.2), (A1, O1), (A0, O1)]
    return {'o': [s.ring(out)], 'p': p, 'v': 180, 'g': mark}
