"""The Shed (Bloomberg Building), 545 West 30th Street, Hudson Yards (Diller Scofidio + Renfro with Rockwell Group, 2019).

Two volumes on one 82 m strip between 15 Hudson Yards (west) and the plaza toward 10 Hudson Yards (east): the fixed
eight-level base building, glass, against the tower's base; and the telescoping steel shell clad in ETFE cushions, which
runs on rails (273 ft, 83 m, ASCE Civil Engineering, Nov 2020) to nest over the base or to stand over the plaza as the
McCourt hall. The shell is drawn DEPLOYED, over the plaza: both aerials seen (Esri World Imagery, winter; Bing, summer)
show its cushioned roof over the east half and the base's skylit roof with its rails open to the sky, OpenStreetMap maps
its roof over the east half too, and the Commons photographs "The Shed - Complete (48206488176).jpg" and "The Shed at
night.jpg" show it standing out on the plaza beside the glazed base. 15 Hudson Yards is a separate building, not drawn.

Sources: the outline is OpenStreetMap's (way 681503639, the city's footprint, BIN 1089411), which includes the
ground-floor strip under the High Line out to 30th Street; the shell's extent is OpenStreetMap's roof part (way
1220655932) and the aerials. Published: shell 120 ft (36.6 m) high (ASCE); McCourt 114 ft clear, 122 by 136 ft (The
Shed); travel about 115 ft. Estimated: the base at 32.5 m (the 2013 City Planning assessment projected 107 ft, and it
must fit under the nested shell), the shell's glazed foot about 7 m high, the lean of its east end (about 4 m, from the
photographs), the 5.5 m lobby strip (OpenStreetMap). OpenStreetMap's 40 m and 48 m heights are not used.
`along` runs east along 30th Street from the corner against 15 Hudson Yards (0) to the shell's east end (82.4);
`out` runs south from the north face on the Hudson Yards square (0) to the south face by the High Line (44).
"""


def draw(h):
    s = h.site(118.5, 40.7536275, -74.0029642)
    part = h.part
    p = []
    # The base building: a glass block against the tower, its roof skylit (Tisch Skylights) and carrying the shell's rails.
    p.append(part(s.box(0, 34.5, 0, 44), 0, 32.5))
    p.append(part(s.box(8, 24, 3, 20), 32.5, 33.5))
    p.append(part(s.box(3, 34.5, 13.5, 15), 32.5, 33.3))
    p.append(part(s.box(3, 34.5, 29, 30.5), 32.5, 33.3))
    # The ground-floor strip that runs south under the High Line to the 30th Street entrance.
    p.append(part(s.box(-0.8, 39, 44, 61.2), 0, 5.5))
    # The shell, deployed over the plaza. Its glazed foot, set in behind the bogie legs.
    p.append(part(s.box(34.5, 80.5, 1.5, 42.5), 0, 7.0))
    for a in (35.5, 57.5, 79.0):
        for o0, o1 in ((0, 2.0), (42.0, 44)):
            p.append(part(s.box(a - 1.5, a + 1.5, o0, o1), 0, 7.0))
    # The cushioned walls: the open west end against the base, the east end leaning out over the plaza as it rises.
    for z0, z1, east in ((7.0, 14.0, 80.5), (14.0, 21.0, 81.2), (21.0, 28.0, 81.8), (28.0, 34.5, 82.4)):
        p.append(part(s.box(34.5, east, 0, 44), z0, z1))
    # The rounded shoulder of the roof.
    p.append(part(s.box(35.0, 81.4, 1.2, 42.8), 34.5, 36.6))
    o = [s.at(a, b) for a, b in ((0, 0), (82.4, 0), (82.4, 44), (39, 44), (39, 61.2), (-0.8, 61.2), (-0.8, 44), (0, 44))]
    # Its mark: the quilted shell standing out from the lower glass base, its east end leaning out at the top.
    mark = ['...#######.',
            '...#.#.#.##',
            '##.##.#.#.#',
            '##.#.#.#.##',
            '##.##.#.#.#',
            '##.#.#.#.#.',
            '##.##.#.##.',
            '##.#.#.#.#.',
            '##.#######.',
            '##.#..#..#.',
            '##.#..#..#.']
    # Seen from the Hudson Yards square, as in the photographs: the camera looks southwest at the north side and east end.
    return {'o': [o + [o[0]]], 'p': p, 'v': 225, 'g': mark}
