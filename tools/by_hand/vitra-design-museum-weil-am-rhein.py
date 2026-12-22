"""Vitra Design Museum, Charles-Eames-Strasse 2, Weil am Rhein (Frank O. Gehry with Günter Pfeifer, 1987-89).

Gehry's first building in Europe: a cluster of white plastered volumes with titanium-zinc roofs: a tall square tower,
a cantilevered box over the entrance, a sloping zinc-roofed wing, tilted skylight boxes over the central hall, a tall
slab with one window and a spiral stair wound round the back. There is no mapped file for this record; the outline is
OpenStreetMap way 208410276 ("Vitra Design Museum, Frank Gehry (1989)", wikidata Q700747), copied below. The pin sits
on it. The Vitra Design Museum Gallery (way 196642513, 2011) just north-west is a separate building and is not drawn.

Sources: Wikimedia Commons photographs "Vitra Design Museum, front view", "... rear view", "... side view",
"Vitra Design Museum Weil am Rhein.JPG" and "... 4.JPG" (camera positions north and south-east of the building),
"Vitra Design Museum and Gallery - entrance.jpg" and "2015-05-25-Vitra-Design-Museum-Weil-am-Rhein-Frank-Gehry.jpg";
vitra.com (about 700 m2 of exhibition space on two floors). No height is published: every height here is estimated
from the photographs against the entrance doors (main walls 6-9.5 m, the front tower 11 m, the window slab about
14.5 m, the skylight boxes 11-12.5 m). Plan positions are taken from the mapped outline.

`along` runs north-east along the entrance front (bearing 44); `out` runs away from it, to the south-east, into the
building. The entrance front is at out = -14 (the cantilevered box reaches -16.3); the spiral is at the back, out 16-23.
"""

OUTLINE = [[7.6187724, 47.6018184], [7.6187986, 47.6017944], [7.618828, 47.6018206], [7.6188571, 47.6018464],
           [7.6189286, 47.6018128], [7.6189086, 47.6017936], [7.6189309, 47.6017884], [7.6189515, 47.60178],
           [7.6189772, 47.6017666], [7.6189957, 47.601754], [7.6190092, 47.6017416], [7.6190256, 47.6017236],
           [7.6190435, 47.6017029], [7.6190512, 47.6017042], [7.6190484, 47.6017193], [7.6190898, 47.6017246],
           [7.6190901, 47.6016806], [7.6190568, 47.6016764], [7.6190625, 47.601665], [7.6190692, 47.6016483],
           [7.6190403, 47.6016586], [7.6190749, 47.6016264], [7.6191349, 47.6016166], [7.6191183, 47.60157],
           [7.6190506, 47.6015808], [7.6189951, 47.6015547], [7.6190296, 47.6015552], [7.6190417, 47.6015537],
           [7.6190532, 47.6015502], [7.6190631, 47.6015439], [7.619068, 47.6015386], [7.619071, 47.6015338],
           [7.6190719, 47.6015246], [7.6190683, 47.6015142], [7.6190618, 47.6015075], [7.6190506, 47.6015009],
           [7.6190378, 47.6014962], [7.6190283, 47.6014945], [7.619021, 47.6014938], [7.6190082, 47.6014945],
           [7.6189951, 47.6014971], [7.6189854, 47.6015008], [7.6189665, 47.6015114], [7.6189622, 47.6014856],
           [7.6189066, 47.6015358], [7.6188427, 47.6015033], [7.6186405, 47.6016968], [7.6187059, 47.6017289],
           [7.6186896, 47.6017442], [7.6187724, 47.6018184]]


def draw(h):
    s = h.site(44, 47.601671, 7.618864)
    part = h.part
    p = []
    # The ground storey under everything that the outline covers, kept low so the volumes above read.
    p.append([[OUTLINE], 0, 3.0, 0, '', None, 0])
    # The south-west wing: a long zinc roof that falls away from the entrance, drawn as three steps.
    p.append(part(s.ring([(-3.6, -13.0), (-1.5, -13.0), (-1.5, 11.0), (-3.6, 12.0)]), 0, 7.5))
    p.append(part(s.ring([(-7.0, -13.6), (-3.6, -13.0), (-3.6, 12.0), (-7.0, 12.3)]), 0, 6.2))
    p.append(part(s.ring([(-9.6, -14.1), (-7.0, -13.6), (-7.0, 12.3), (-14.5, 11.8)]), 0, 4.8))
    # The low back block at the west corner.
    p.append(part(s.ring([(-14.5, 11.8), (-8.6, 12.8), (-9.0, 16.5), (-13.0, 15.5)]), 0, 6.0))
    # The central hall and its upper gallery.
    p.append(part(s.ring([(-1.5, -9.0), (9.0, -9.5), (12.5, 0.0), (12.0, 10.5), (-1.5, 13.0)]), 0, 9.0))
    # The cantilevered box over the entrance, its underside about 4.5 m up, the door beneath set back.
    p.append(part(s.box(-3.2, 7.0, -13.5, -9.0), 0, 4.5))
    p.append(part(s.ring([(-3.2, -15.1), (7.0, -16.3), (8.0, -8.0), (-3.5, -7.5)]), 4.5, 10.0))
    # The white wedge rising behind the south-west wing, right of the box.
    p.append(part(s.box(-3.5, 1.0, -7.5, 2.0), 0, 10.8))
    # The square tower at the north corner of the front.
    p.append(part(s.ring([(9.2, -14.6), (13.7, -13.9), (14.7, -7.5), (9.5, -7.8)]), 0, 11.0))
    # The curved roof that sweeps down from the tower to the entrance box, in steps.
    for a0, a1, top in ((7.0, 8.0, 5.5), (8.0, 9.2, 7.5)):
        p.append(part(s.box(a0, a1, -13.5, -2.0), 0, top))
    p.append(part(s.box(9.5, 13.3, -7.5, 0.0), 0, 9.8))
    # The tilted zinc skylight boxes over the hall: one over the middle, one cantilevered out to the east at the back.
    p.append(part(s.box(2.0, 8.0, -6.0, 3.0), 9.0, 12.5))
    p.append(part(s.ring([(4.0, 7.0), (12.6, 11.5), (9.8, 18.8), (5.2, 21.5), (2.5, 17.1), (2.0, 9.0)]), 7.0, 11.5))
    p.append(part(s.ring([(4.0, 7.0), (12.6, 11.5), (9.8, 18.8), (5.2, 21.5), (2.5, 17.1), (2.0, 9.0)]), 0, 4.5))
    # The white box that juts from the east side under the zinc box.
    p.append(part(s.ring([(12.0, 4.5), (16.1, 8.0), (12.6, 11.5), (11.0, 8.0)]), 3.5, 8.5))
    # The tall slab with one window, at the back beside the spiral.
    p.append(part(s.ring([(-9.7, 12.5), (-5.0, 13.0), (-5.0, 19.5), (-9.7, 19.6)]), 0, 14.5))
    # The curved wall behind the spiral, and the stair's drum.
    p.append(part(s.circle(-2.5, 15.5, 4.0, 24), 0, 9.5))
    sa, so = -3.6, 19.4
    p.append(part(s.circle(sa, so, 1.8, 18), 0, 8.0))
    # The spiral: a band that winds up round the drum, in six rising pieces.
    for i in range(6):
        d0 = -60 + 45 * i
        p.append(part(s.arc(sa, so, 2.0, 4.0, d0, d0 + 45, 6), 1.0 + 0.4 * i, 4.5 + 0.6 * i))
    g = [
        "......##...",
        "....#####..",
        ".##.######.",
        ".##.#####..",
        ".##.#####.#",
        ".###.....##",
        ".####.#.###",
        ".####.#.###",
        "###########",
    ]
    return {'o': [OUTLINE], 'p': p, 'v': 134, 'g': g}
