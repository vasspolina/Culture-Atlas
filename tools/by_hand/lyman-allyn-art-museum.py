"""Lyman Allyn Art Museum, 625 Williams Street, New London, Connecticut.

Charles A. Platt's granite museum of 1932 on its hill: a flat-roofed block of two storeys facing south, with a portico of
four columns under a pediment at the head of broad steps, a narrower link behind it and a lower flat-roofed block at the
back.
Sources: the 2016 laser survey of Connecticut (USGS 3DEP, CT_Statewide_B2_2016): every height and wall line, above the
forecourt at the steps (46.5 m above sea; the ground behind lies 1 to 2 m higher). OpenStreetMap way 244881161 (named),
which has the same shape 1 to 3 m further west; Esri aerial. Photographs of the front with the museum's name on the
frieze (the museum's own site, Alamy, Tripadvisor, This Is Mystic).
Measured: front block and link 13.2, pediment ridge 13.7, back block 8.9, the two low rooms beside the link 5 and 5.5.
Read from the photographs: columns about 8.8 m on a platform of 0.9 m, four of them; the portico's eaves.
Left out: lamp standards, lettering, roof machinery, planting.

`along` runs east with the front (bearing 94.8); `out` runs south, down the steps.
"""


def draw(h):
    B = 94.8
    s = h.site(B, 41.373733, -72.103072)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    box(-14.5, 20.5, 1.5, 18.5, 13.2)
    box(-5, 13, -7, 1.5, 13.2)
    box(-9, 15, -21, -7, 8.9)
    box(-9, -5, -5, 1.5, 5.5)
    box(13, 17, -3, 1.5, 5)
    # portico: platform, steps, four columns, entablature and pediment
    box(-3.5, 9.5, 18.5, 23, .9)
    box(-5, 11, 23, 25.5, .45)
    for a in (-2, 1.25, 4.75, 8):
        p.append(h.part(s.circle(a, 21.8, .55, 12), .9, 9.7))
    q = h.part(s.box(-3.3, 9.3, 18.5, 22.6), 9.7, 13.7, 2.3, 'gabled')
    q[5] = B
    p.append(q)
    o = [(-14.5, 1.5), (-9, 1.5), (-9, -21), (15, -21), (15, -3), (17, -3), (17, 1.5), (20.5, 1.5), (20.5, 18.5), (9.5, 18.5), (9.5, 23), (11, 23),
         (11, 25.5), (-5, 25.5), (-5, 23), (-3.5, 23), (-3.5, 18.5), (-14.5, 18.5)]
    return {'o': [s.ring(o)], 'p': p, 'v': 5, 'g': [
        '.....#.....',
        '....###....',
        '###########',
        '####.#.####',
        '####.#.####',
        '####.#.####',
        '###########']}
