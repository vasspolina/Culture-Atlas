"""Allen Memorial Art Museum, 87 North Main Street, Oberlin (Cass Gilbert, 1917; Ward Art Building, Clarence Ward, 1937;
addition by Venturi and Rauch with Denise Scott Brown, 1977).

From photographs of the Main Street front (Wikimedia Commons, "Oberlin College - Allen Memorial Art Museum.jpg",
"Art Center P5080617.jpg" and "P5080618.jpg"), views of the 1977 addition from the southwest, the south and the
southeast parking lot (Bluffton University's Venturi pages, 1977 photographs), Esri satellite imagery, and the
OpenStreetMap outline (way 35220217, one flat block for the whole complex). The sources give no dimensions.

What the sources show: the Gilbert building is one tall storey of sandstone under a low hipped tile roof, with a
seven-arched loggia recessed in the middle of the west front on Main Street, facing Tappan Square, and a raised flat
skylight over the central sculpture court. East of it, across a small court with a fountain, joined by a low link on
the north, is Ward's matching hipped-roof art building. The Venturi addition stands south of both, set back from the
front: the one-storey checkered granite and sandstone gallery (Ellen Johnson Gallery) with a band of windows under a
thin overhanging roof, and behind it the three-storey loft of the art library and studios with ribbon windows.

Plan sizes: the Gilbert block (40.3 m along Main Street, 33 m deep), the gallery's west and south walls and the north
link are OpenStreetMap's outline, which matches the imagery there. The Ward building's west wall, the loft's east wall
(about 9 m short of the mapped line, which runs over the parking lot) and the small links are measured off the
imagery; the open courts between the wings are left open. The loggia's width (about 21 m) and depth are estimated
from the photographs. All heights are estimates from the photographs: Gilbert's eave 9.5 m, its roof 12.4 m and
skylight 13.9 m; Ward 9 m and 11.4 m; the gallery 9 m; the loft 13.3 m.

`along` runs north up Main Street, `out` runs east, away from it; both from the record's pin, which stands in the
fountain court between the Gilbert and Ward buildings. The Main Street front is at out = -37.9.
"""


def draw(h):
    s = h.site(0)
    part = h.part
    p = []
    rings = []

    def block(a0, a1, o0, o1, base, top, roof=0, shape='', outline=True):
        r = s.box(a0, a1, o0, o1)
        p.append(part(r, base, top, roof, shape))
        if outline:
            rings.append(r)

    # Gilbert's museum. The front on Main Street: solid end bays, and between them the loggia, recessed 3.5 m, with its
    # stylobate, eight columns and the band of arches and frieze above them.
    front, back = -37.9, -5.0
    la0, la1 = -0.2, 20.9                                # the loggia, centred on the front
    block(-9.8, 30.5, front + 3.5, back, 0, 9.5)          # the galleries round the sculpture court
    block(-9.8, la0, front, front + 3.5, 0, 9.5, outline=False)
    block(la1, 30.5, front, front + 3.5, 0, 9.5, outline=False)
    block(la0, la1, front, front + 3.5, 0, 1.2, outline=False)
    block(la0, la1, front, front + 3.5, 6.8, 9.5, outline=False)
    for i in range(8):
        a = la0 + 0.6 + i * (la1 - la0 - 1.2) / 7
        block(a - 0.3, a + 0.3, front + 0.2, front + 0.8, 1.2, 6.8, outline=False)
    rings.append(s.box(-9.8, 30.5, front, front + 3.5))
    # The low hipped tile roof all round, and the flat skylight over the sculpture court rising out of it.
    block(-9.8, 30.5, front, back, 9.5, 12.4, 2.9, 'mansard', outline=False)
    block(-2.2, 23.0, -31.5, -11.5, 11.6, 13.9)

    # The low link on the north side of the fountain court, and Ward's art building beyond it, hipped like Gilbert's.
    block(16.0, 23.0, back, 5.5, 0, 7.0)
    block(-5.0, 25.9, 5.5, 37.3, 0, 11.4, 2.4, 'mansard')
    # The small link south of the court, and the low entrance block that joins it to the 1977 addition.
    block(-5.0, 2.1, 0.6, 7.3, 0, 5.0)
    block(-14.6, -5.0, back, 4.3, 0, 6.0)

    # Venturi's addition. The checkered gallery against Gilbert's south wall, set back from the front, under a thin
    # overhanging roof.
    block(-28.6, -9.8, -18.5, -6.3, 0, 9.0)
    block(-29.4, -9.8, -19.3, -6.3, 9.0, 9.6, outline=False)
    # The three-storey loft of the library and studios behind it, with its shallow roof and broad eaves.
    block(-43.8, -15.2, -6.3, 41.0, 0, 12.5)
    block(-44.6, -14.4, -7.1, 41.8, 12.5, 13.3, 0.8, 'hipped', outline=False)

    # Its mark on the map: the Main Street front, the skylight over the low hipped roof and the arches of the loggia.
    mark = ['...#####...',
            '..#######..',
            '###########',
            '.#########.',
            '.##.#.#.##.',
            '.##.#.#.##.',
            '.##.#.#.##.',
            '###########']
    # Seen from Tappan Square, a little from the south so the checkered gallery shows beside the loggia.
    return {'o': rings, 'p': p, 'v': 70, 'g': mark}
