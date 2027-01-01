"""Reading Public Museum, 500 Museum Road, Reading, Pennsylvania.

The museum was founded in 1904 (Wikipedia). A long two-storey stone building in a park: one bar 93 m long under a low hipped roof, with wider pavilions at both ends and a shallow projection in the
middle of each long side. In front of the middle of the north side stands the modern entrance: a low flat-roofed pavilion
with a glazed front between stone piers and a glass roof light.

Sources: the 2018 laser survey of south-central Pennsylvania (USGS 3DEP): every height, above the ground at the entrance
(66.8 m above sea; the ground behind the building lies 2 m higher). OpenStreetMap way 239133425 (named for the museum) is
the outline and agrees with the survey. Esri aerial. Photographs of the entrance pavilion with the tall building behind
(the museum's own site, Reading Eagle, BCTV, Tourist Landmarks, Experience Berks), tied by the museum's name cut over
the door.
Measured: walls 14.4; ridge 16.9; middle of the rear 15.9; entrance pavilion 4.4, its roof light 7.5; rear stair
blocks 12.4.
Left out: the terrace steps, planters, the lettered lintel over the door.

`along` runs east-south-east with the building (bearing 117.9) from the pin; `out` runs south-south-west, to the rear.
The entrance is on the side where out is negative.
"""


def draw(h):
    s = h.site(117.9)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    box(-30.7, 32.6, -6.1, 8.2, 14.4)
    box(-45.7, -30.7, -9.5, 10.8, 14.4)
    box(32.6, 47, -9.5, 10.8, 14.4)
    box(-7.3, 7.7, -8.8, -6.1, 14.4)
    box(-6.3, 8.3, 8.2, 10.2, 15.9)
    q = h.part(s.box(-45.7, 47, -6.1, 8.2), 14.4, 16.9, 2.5, 'hipped')
    q[5] = 27.9
    p.append(q)
    box(-42.2, -36.2, 10.8, 14.8, 12.4)
    box(37.2, 42.7, 10.8, 14, 12.4)
    # entrance pavilion and its roof light
    box(-10, 9.9, -24.1, -8.8, 4.4)
    box(-7.4, 6.9, -26.3, -24.1, 4.4)
    p.append(h.part(s.box(-5, 4.5, -22, -13), 4.4, 7.5, 3.1, 'pyramidal'))
    o = [(-45.7, -9.5), (-30.7, -9.5), (-30.7, -6.1), (-7.3, -6.1), (-7.3, -8.8), (-10, -8.8), (-10, -24.1), (-7.4, -24.1),
         (-7.4, -26.3), (6.9, -26.3), (6.9, -24.1), (9.9, -24.1), (9.9, -8.8), (7.7, -8.8), (7.7, -6.1), (32.6, -6.1),
         (32.6, -9.5), (47, -9.5), (47, 10.8), (42.7, 10.8), (42.7, 14), (37.2, 14), (37.2, 10.8), (32.6, 10.8), (32.6, 8.2),
         (8.3, 8.2), (8.3, 10.2), (-6.3, 10.2), (-6.3, 8.2), (-30.7, 8.2), (-30.7, 10.8), (-36.2, 10.8), (-36.2, 14.8),
         (-42.2, 14.8), (-42.2, 10.8), (-45.7, 10.8)]
    return {'o': [s.ring(o)], 'p': p, 'v': 207.9, 'g': [
        '..#######..',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#...###...#',
        '#..#####..#',
        '####.#.####']}
