"""McClelland Sculpture Park and Gallery, Langwarrin: the gallery building in the park.

A long, low, flat-roofed building of concrete block on the bank of a lake: separate boxes of slightly different height
in a row, glazed or screened between block walls, with taller metal-clad roof boxes above the middle. Munro and Sargeant
built the first gallery (opened 1971); Williams Boag extended it.

Measured: positions of the walls and roofs, from a satellite picture; OpenStreetMap's outline fits its south half and
leaves out part of the north half, so the outline here is redrawn from the picture.
Estimated: all heights, from the doors and block courses in the photographs: walls 3.6 to 4.8 m, roof boxes about 6 m.
Seen: the west side across the lake, the entrance court on the same side, and the picture from above; the east side only
from above. The sculptures and the pool are left out.

`along` runs a little south of east, from the lake side to the drive behind; `out` runs a little west of south.
"""


def draw(h):
    s = h.site(93, -38.145893, 145.176595)
    p = []

    def box(a0, a1, o0, o1, t, b=0):
        p.append(h.part(s.box(a0, a1, o0, o1), b, t))

    # north end
    box(-1.8, 18.2, -40.3, -30.3, 4.4)
    box(3.5, 17.8, -38.3, -30.8, 5.0, 4.4)
    box(-9.0, -1.0, -32.5, -26.0, 4.4)
    # screened gallery towards the lake, and the white-roofed block behind it
    box(-9.0, 1.8, -26.0, -7.0, 4.0)
    box(-1.0, 1.8, -30.3, -26.0, 4.0)
    box(1.8, 13.4, -30.3, -6.8, 5.2)
    # the first gallery: two roofs with a step of windows between
    box(0.0, 13.0, -6.8, 1.8, 4.8)
    box(-4.5, 11.0, 1.8, 8.3, 4.2)
    box(11.0, 13.6, 1.8, 9.8, 3.4)
    # foyer, block wall and entrance porch on the lake side
    box(-10.6, 0.0, -7.0, 1.8, 3.8)
    box(-11.4, -10.6, -3.5, 0.5, 4.6)
    box(-13.2, -4.5, 1.8, 13.4, 3.6)
    box(-15.4, -13.2, 5.2, 10.0, 3.4, 3.0)
    box(-15.4, -15.0, 9.6, 10.0, 3.0)
    box(-15.4, -15.0, 5.2, 5.6, 3.0)
    # roof boxes
    box(-6.6, -0.4, -7.0, 2.4, 6.0)
    box(-4.4, 5.0, 7.8, 16.4, 5.6)
    # south wing
    box(-16.0, -5.2, 13.4, 22.4, 3.6)
    box(-16.0, -13.2, 10.0, 13.4, 3.6)
    box(-14.4, -5.4, 22.4, 37.2, 3.4)

    o = [s.ring([(-1.8, -40.3), (18.2, -40.3), (18.2, -30.3), (13.4, -30.3), (13.4, -6.8), (13.0, -6.8), (13.0, 1.8),
                 (13.6, 1.8), (13.6, 9.8), (11.0, 9.8), (11.0, 8.3), (5.0, 8.3), (5.0, 16.4), (-4.4, 16.4), (-4.4, 13.4),
                 (-5.2, 13.4), (-5.2, 22.4), (-5.4, 22.4), (-5.4, 37.2), (-14.4, 37.2), (-14.4, 22.4), (-16.0, 22.4),
                 (-16.0, 10.0), (-15.4, 10.0), (-15.4, 5.2), (-13.2, 5.2), (-13.2, 1.8), (-10.6, 1.8), (-10.6, 0.5),
                 (-11.4, 0.5), (-11.4, -3.5), (-10.6, -3.5), (-10.6, -7.0), (-9.0, -7.0), (-9.0, -32.5), (-1.8, -32.5)])]
    g = ['......####.',
         '......#..#.',
         '###########',
         '#.###.###.#',
         '#.###.###.#',
         '#.###.###.#',
         '###########']
    return {'o': o, 'p': p, 'v': 110, 'g': g}
