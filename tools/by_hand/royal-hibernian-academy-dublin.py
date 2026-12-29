"""Royal Hibernian Academy (RHA Gallagher Gallery), Ely Place, Dublin: a windowless box over a glazed ground floor. Raymond
McGrath's design (Archiseek also credits Arthur Gibney), refaced in pale stone by Henry J. Lyons in the works of 2007-09.

Sources: OpenStreetMap's outline; photographs of the front, the south corner and the north corner (Archiseek, Henry J.
Lyons, Discover Ireland); Esri's aerial view for the roof and the rear.
Measured: the plan (OpenStreetMap: 33.5 m of front, about 20 m deep, with a rear block and a south-west wing). No height is
published. Counted on the photographs: the stone runs in even courses, taken as 0.6 m (each stone is twice as long as it is
high), 16.5 courses over a glazed floor of 3.4 m, so 13.3 m in all. Estimated: the raised glass band round the roof,
and the heights of the rear block (12.5 m) and wing (9.5 m), known only from above.
`along` runs up Ely Place from south to north (bearing 23.7); `out` runs from the front out to the street.
"""


def draw(h):
    s = h.site(23.7, h.pin[0] - 26.3 / 111320, h.pin[1] - 11.9 / 66470.0)      # the south end of the front
    part = h.part
    a0, L, D = 1.6, 33.5, 20.2
    p = []
    p.append(part(s.box(a0, L, -D, -1.3), 0, 3.4))                             # the glazed ground floor, set back
    p.append(part(s.box(L - 1.0, L, -D, -5.5), 0, 3.4))
    n = 9
    for i in range(n + 1):                                                     # its mullions
        a = a0 + 0.4 + i * (L - a0 - 0.8) / n
        p.append(part(s.box(a - 0.12, a + 0.12, -1.3, -0.9), 0, 3.4))
    p.append(part(s.box(a0, L, -D, 0), 3.4, 13.3))                             # the stone box
    p.append(part(s.box(19.0, 30.6, 0, 0.12), 4.6, 5.2))                       # the band with the name
    p.append(part(s.box(a0 + 3.0, L - 3.0, -D + 2.6, -3.0), 13.3, 13.8))       # the band of glass round the roof
    p.append(part(s.box(a0 + 4.6, L - 4.6, -D + 4.2, -4.6), 13.8, 14.3))
    p.append(part(s.box(0, a0, -D, 0), 0, 3.9))                                # the low wall at the south corner
    p.append(part(s.box(7.5, L, -38.0, -D), 0, 12.5))                          # the rear block
    p.append(part(s.box(7.5, 8.0, -38.0, -D), 12.5, 13.3))
    p.append(part(s.box(12.0, 20.0, -32.0, -24.0), 12.5, 14.0))                # plant on its roof
    p.append(part(s.box(23.0, 29.0, -36.0, -28.0), 12.5, 13.8))
    p.append(part(s.box(22.5, L, -43.4, -38.0), 0, 12.5))
    p.append(part(s.box(-8.4, 7.5, -37.9, -27.1), 0, 9.5))                     # the south-west wing
    o = [(0, 0), (L, 0), (L, -43.4), (22.5, -43.4), (22.5, -38.0), (-8.4, -37.9), (-8.4, -27.1), (7.2, -27.2), (7.2, -20.5), (0, -20.5)]
    mark = ['###########',
            '###########',
            '###########',
            '###########',
            '#.........#',
            '###########',
            '#..#..#..#.',
            '#..#..#..#.']
    return {'o': [s.ring(o)], 'p': p, 'v': 294, 'g': mark}
