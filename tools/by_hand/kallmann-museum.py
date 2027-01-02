"""Kallmann-Museum, Schlossstrasse 3b, Ismaning, Bavaria.

The museum opened in 1992 in a rebuilt orangery of the 19th century in the palace park. Venus Architekten of Munich
altered and enlarged it from 2023; it reopened in January 2025 (the museum's own page on its architecture). In front, a
long low bar with a glazed wall that leans back, and a narrow gabled entrance house through its middle; behind it, lower
galleries round the former court, which is now roofed over by a taller flat box.

Sources: Bavaria's state aerial and its 20 cm surface model, both taken after the rebuilding (they show the new gold
entrance house and the box over the court): every height and the outline of the parts, above the forecourt (489.2 m above
sea). OpenStreetMap relation 7691841 (Orangerie, number 3b) and the state's LoD2 model still show the old open court; the
north-west end of the bar, under trees, is from the LoD2 model. Photographs: the museum's site, the architects' site (a
view from above), Merkur, museen-in-bayern.de, Landkreis Muenchen.
Measured: entrance house 7.2 to the ridge, 5.7 to the eaves; bar 4.6 at the front, 4.1 behind; galleries 4.4; box 5.9.
Left out: the bamboo frames and benches of the forecourt, roof lights, solar panels.

`along` runs north from the forecourt into the building (bearing 352.2), `out` east, from 48.228497, 11.672236.
"""


def draw(h):
    s = h.site(352.2, 48.228497, 11.672236)
    p = []
    a, b = -15.5, 14.6
    p.append(s.slope([(-4.7, a), (-4.7, b)], [(-3.3, a), (-3.3, b)], 0, 4.6))       # the leaning front
    q = s.slope([(3.7, a), (3.7, b)], [(-3.3, a), (-3.3, b)], 4.1, 4.6)             # the bar's roof
    q[1] = 0
    p.append(q)
    q = h.part(s.box(-5.1, 2.3, -3.5, 1.9), 0, 7.2, 1.5, 'gabled')
    q[5] = 82.2
    p.append(q)
    p.append(h.part(s.box(3.7, 6.2, -13.4, 12.9), 0, 3.6))
    p.append(h.part(s.box(6.2, 19.8, -14.8, 13.1), 0, 4.4))
    p.append(h.part(s.box(6.2, 16, -8.8, 7.2), 4.4, 5.9))
    o = [(-4.7, a), (3.7, a), (3.7, -13.4), (6.2, -13.4), (6.2, -14.8), (19.8, -14.8), (19.8, 13.1), (6.2, 13.1), (6.2, 12.9),
         (3.7, 12.9), (3.7, b), (-4.7, b), (-4.7, 1.9), (-5.1, 1.9), (-5.1, -3.5), (-4.7, -3.5)]
    return {'o': [s.ring(o)], 'p': p, 'v': 352.2, 'g': [
        '.....#.....',
        '....###....',
        '...#####...',
        '...#...#...',
        '####.#.####',
        '#.##.#.##.#',
        '#.##.#.##.#',
        '####.#.####']}
