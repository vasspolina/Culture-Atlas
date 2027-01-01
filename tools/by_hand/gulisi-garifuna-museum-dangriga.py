"""Gulisi Garifuna Museum, George Price Drive (Stann Creek Valley Road), Dangriga: the museum of the National
Garifuna Council, opened in 2004 beside the Chuluhadiwa monument. One floor, yellow walls under a red hipped sheet
roof, with a porch of three arches in the middle of the west front, where the statue of the drummer stands.

The ground is OpenStreetMap's way 900849494, the long red roof 35 m east of the monument, which Esri World Imagery
(zoom 18) shows with the porch on its west side; the map's museum point stands 20 m east of it, on the track. The
front comes from a captioned view with the drummer in the porch (anjmal.com) and the Alamy and Tripadvisor views of
the same porch and statue. Nothing is published for the heights. Read from the photograph: eaves 3.3 m (the doors and
the car in front). Estimated: the ridge, 5.4 m, from the slope of the roof; the porch roof a little lower (4.9 m).
The smaller red roof to the south (way 900849493) is left out: no photograph shows what it is.

`along` runs east, `out` runs south, both from the pin.
"""


def draw(h):
    s = h.site(90)
    p = []

    def add(a0, a1, o0, o1, z0, z1, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), z0, z1, roof, shape))

    # The long room under its hipped roof, eaves a little out from the walls.
    add(-24.9, -14.8, -5.0, 20.8, 0, 3.3)
    add(-25.4, -14.3, -5.5, 21.3, 3.3, 5.4, 2.1, 'hipped')
    # The porch: three arches to the front, one to each side, its own low hipped roof.
    add(-30.0, -24.9, 3.8, 11.8, 3.0, 4.9, 1.6, 'hipped')
    for o in (4.1, 6.45, 8.8, 11.15):
        add(-29.7, -29.3, o, o + .4, 0, 3.0)
    outline = [s.ring([(-24.9, 20.8), (-24.9, 11.55), (-29.7, 11.55), (-29.7, 4.1), (-24.9, 4.1), (-24.9, -5.0),
                       (-14.8, -5.0), (-14.8, 20.8)])]
    # The low hipped roof, the three arches of the porch in the middle.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '###.#.#.###',
            '###.#.#.###']
    return {'o': outline, 'p': p, 'v': 75, 'g': mark}
