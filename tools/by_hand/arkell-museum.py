"""Arkell Museum and Canajoharie Library, 2 Erie Boulevard, Canajoharie: the stone library of 1929 with its slate
roofs (the east range on Church Street with a small portico, the west range whose gable end carries the museum's
name, and the gallery block between them), and north of it the white brick wing of 2007 (designLAB architects),
a flat block with rows of raised roof lights and the tall glazed hall under the ARKELL sign.

The outline follows OpenStreetMap's (way 228468889, "Canajoharie Library And Art Gallery") corrected by the New York
laser scan of 2018 (FEMA R2 Central), which also shows the west range that the mapped outline leaves out. Heights
are measured from that scan: new wing 5.2 m with roof lights and hall at 7.5 m, the low link 3.6 m, west range
eaves 4.7 m and ridge 7.4 m, gallery block 5.8 m with a ridge of 8.1 m along its north side, east range eaves
4.5 m and ridge 8.0 m. The gambrel roofs are drawn as plain gables; the portico's 4 m is read from a photograph.
Photographs: amandcl.org (the museum's own site), visitmontgomerycountyny.com, whichmuseum.com.
`along` runs east-south-east (bearing 103.7), `out` runs south-south-west, towards the old library.
"""


def draw(h):
    s = h.site(103.7, 42.90745, -74.57205)
    part, box = h.part, s.box
    p = [part(s.ring([(-29.5, -21), (-18.5, -21), (-18.5, -25.5), (-7, -25.5), (-7, -21), (0, -21), (0, 7), (-13, 7),
                      (-13, 1.5), (-29.5, 1.5)]), 0, 5.2)]
    # The raised roof lights: two rows lying east to west at the north, five running north to south below them.
    for a0, a1, o0, o1, top in ((-29, -17.5, -20, -17.5, 7.5), (-29, -17.5, -15.5, -12.5, 7.6), (-10, -4, -20, -17.5, 7.5),
                                (-10, -4.5, -15, -12.5, 6.5), (-29.5, -27, -9.5, 1.5, 7.6), (-23.5, -21, -9.5, 1.5, 7.5),
                                (-18, -15.5, -9.5, 1.5, 7.5), (-12.5, -10, -9.5, 7, 7.5), (-7, -5, -9.5, 2.5, 7.6)):
        p.append(part(box(a0, a1, o0, o1), 5.2, top))
    p += [part(s.ring([(-13, 7), (24, 7), (24, 10.8), (10.5, 10.8), (10.5, 16), (-7.5, 16), (-7.5, 9.5), (-13, 9.5)]), 0, 3.6),   # the low link
          part(box(-14, -7.5, 9.5, 36), 0, 7.4, 2.7, 'gabled'),            # the west range
          part(box(-7.5, 26, 16, 27.5), 0, 5.8),                           # the gallery block
          part(box(10.5, 26, 10.8, 19), 0, 8.1, 2.7, 'gabled'),
          part(box(26, 34, 10.8, 30.9), 0, 8.0, 3.5, 'gabled'),            # the east range, on Church Street
          part(box(34, 35.6, 18.8, 22.8), 0, 4.0)]                         # its portico
    o = s.ring([(-29.5, -21), (-18.5, -21), (-18.5, -25.5), (-7, -25.5), (-7, -21), (0, -21), (0, 7), (24, 7), (24, 10.8),
                (34, 10.8), (34, 18.8), (35.6, 18.8), (35.6, 22.8), (34, 22.8), (34, 30.9), (26, 30.9), (26, 27.5),
                (-7.5, 27.5), (-7.5, 36), (-14, 36), (-14, 9.5), (-13, 9.5), (-13, 1.5), (-29.5, 1.5)])
    mark = ['...........',
            '...........',
            '....####...',
            '#.#.####.#.',
            '#.#.####.#.',
            '###.####.##',
            '###.####.##',
            '###.####.##',
            '###.####.##',
            '###########',
            '...........']
    return {'o': [o], 'p': p, 'v': 60, 'g': mark}
