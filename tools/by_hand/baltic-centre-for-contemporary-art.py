"""BALTIC Centre for Contemporary Art, Gateshead (Baltic Flour Mills, Gelder and Kitchen, designed late 1930s, opened 1950;
converted by Ellis Williams Architects, Dominic Williams, opened 2002).

OpenStreetMap outlines the mill and its low visitor pavilion well (traced from Bing at the base) but stands the mill at
one height of 28.8 m. The real building is a brick slab with a yellow brick service tower at each corner, the red brick
north and south walls of the mill kept (BALTIC FLOUR MILLS lettering on the river side), the east and west ends new and
glazed, a long glass lantern on the roof, and the rooftop viewing box cantilevered out of the west end over the
pavilion. On the river side, at its west end, a lower yellow brick bay with a glazed terrace on top stands forward of
the north-west tower. Sources: Wikipedia (overall height 42 m, the only published figure; which walls were kept); views on
Wikimedia Commons and Geograph from across the Tyne, from the Millennium Bridge, by night from the north-west, and two
from Baltic Square looking at the west end; Esri aerial imagery for the roof (lantern, corner towers). The plan (58 m by
25 m) is OpenStreetMap's. Estimated from the photographs, scaled to the 42 m: the west towers 42 m (their rust caps
from 39 m), the east towers 37 m, the main roof 32.5 m, the lantern to 36 m, the river bay 29 m, the viewing box
33 to 41.5 m and about 7 m out from the towers, the tower widths (about 6 to 8.7 m) and the bay's depth. OpenStreetMap's
outline is kept for `o`, and its pavilion part (6.4 m).

`along` runs east-north-east along the river face, from the west end (along -6.1) to the east end (51.7); `out` runs
south-south-east, from the river face (out -27.7) to the south face (-2.7). The pin is about 3 m south of the south face.
"""


def draw(h):
    s = h.site(74.8, 54.969167, -1.597778)
    part = h.part
    # OpenStreetMap's outline (way 31870028) and its pavilion part (way 483169074), as mapped; written out here because
    # the mapped file is the one this drawing replaces.
    outline = [[[-1.598113, 54.969304], [-1.597954, 54.969329], [-1.597984, 54.969393], [-1.597104, 54.96953],
                [-1.597077, 54.969472], [-1.597053, 54.969476], [-1.597017, 54.969398], [-1.597048, 54.969393],
                [-1.597009, 54.969312], [-1.597882, 54.969176], [-1.597906, 54.969227], [-1.598001, 54.969213],
                [-1.597936, 54.969076], [-1.598466, 54.968993], [-1.598593, 54.969263], [-1.598127, 54.969335],
                [-1.598113, 54.969304]]]
    # The low visitor pavilion on Baltic Square, 6.4 m.
    p = [part(s.ring([(-47.5, -24.0), (-16.6, -23.9), (-16.7, -20.3), (-6.1, -20.4), (-6.1, -8.6), (-12.4, -8.7),
                      (-12.4, 7.1), (-47.5, 7.2)]), 0, 6.4)]
    # The mill block, its glazed ends set back a little between the corner towers.
    p.append(part(s.box(-5.2, 50.8, -27.7, -2.7), 0, 32.5))
    # Corner towers: the west pair taller, rust caps; the east pair lower.
    for o0, o1 in ((-21.7, -15.7), (-8.7, -2.7)):
        p.append(part(s.box(-6.1, 0.4, o0, o1), 0, 39.0))
        p.append(part(s.box(-6.0, 0.3, o0 + 0.1, o1 - 0.1), 39.0, 42.0))
    for o0, o1 in ((-27.7, -20.7), (-9.7, -2.7)):
        p.append(part(s.box(43.0, 51.7, o0, o1), 0, 34.0))
        p.append(part(s.box(43.1, 51.6, o0 + 0.1, o1 - 0.1), 34.0, 37.0))
    # The river bay at the west end, standing forward of the north-west tower, with its glass terrace.
    p.append(part(s.box(-6.1, 9.0, -27.7, -21.7), 0, 29.0))
    p.append(part(s.box(-4.5, 8.0, -27.2, -22.2), 29.0, 31.0))
    # The glass lift on the east end.
    p.append(part(s.box(50.8, 53.7, -21.0, -12.0), 0, 34.0))
    # The glass lantern along the roof.
    p.append(part(s.box(9.0, 42.0, -20.5, -9.5), 32.5, 36.0, 2.0, 'gabled'))
    # The viewing box, cantilevered west from between the west towers over the pavilion.
    p.append(part(s.box(-12.5, -5.2, -15.7, -8.7), 33.0, 41.5))
    # Its mark: the river face, the low east tower, the long wall, the tall west tower and the viewing box.
    mark = ['......##...',
            '......####.',
            '.##...####.',
            '.######.#..',
            '.#....#.#..',
            '.######.#..',
            '.#.#.##.#..',
            '.######.#..',
            '.#.#.##.#..',
            '.######.#..',
            '###########']
    # Seen from the Millennium Bridge end of the quay, the river face and the glazed west end.
    return {'o': outline, 'p': p, 'v': 150, 'g': mark}
