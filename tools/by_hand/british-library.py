"""British Library, 96 Euston Road, London (Colin St John Wilson with M. J. Long, designed from 1975, built 1982 to
1999, opened 1997 to 1998; Grade I listed 2015; Centre for Conservation on the north side by Long & Kentish, 2007).

The library is one long brick building on two grids. The west wing (the humanities reading rooms) is set square to
Ossulston Street and Euston Road's piazza; the east wing (science, rare books, the conference centre) is set square to
Midland Road, which runs 22 degrees off it. Between them the entrance hall opens on the piazza's north-east corner
under long stepped slate roofs that climb towards the clock tower, which stands where the two wings meet. The west wing
shows the piazza a low brick base with round windows under two great hipped slate roofs with flat tops, a long slope
along Ossulston Street, and a tall flat-roofed block behind; the east wing steps down towards the piazza and Euston
Road in terraces edged with green louvres, from a top block under a hipped slate roof to the low conference centre on
the street, whose long wall with one round window closes the piazza's east side.

Sources. OpenStreetMap maps the whole library as one outline (way 4680891, "British Library", 5 levels), which fits
the building on the aerial imagery and is kept as `o`; its corners are copied below. The massing was read from Esri
World Imagery (the roofs, terraces and the clock tower's top) and from photographs on Wikimedia Commons and
e-architect: the aerial panorama from the south-west ("British Library + St Pancras 7527-31hug.jpg"), the library's
own model seen from Euston Road ("Model of the British Library.jpg"), the view across the piazza with the clock tower
("British library (2825447785).jpg") and views from the piazza and from Euston Road at Ossulston Street. Published:
14 floors, 9 above ground and 5 below (basements 24.5 m deep). No heights above ground are published; every height
here is an estimate from storeys and proportions in the photographs: the west wing's base 12 m, its front roof to
21 m and the one behind to 24 m, its back block 27 m; the entrance hall's roofs 15, 20 and 26 m; the east wing's top
block 32 m at the eaves and 37 m at the ridge, its terraces 29, 23 and 18 m, the conference centre 14 m; the clock
tower 44 m. Plan positions are from the outline and the aerial view; the imagery leans the tall parts a few metres to
the north, so the clock tower and the top block are set where their bases stand, not where their roofs show.

Two frames at the pin. W: `along` runs east-north-east (bearing 58) with the west wing's piazza front, `out`
south-south-east towards Euston Road; the entrance front is at out = 41, Ossulston Street at along = -58.5. E:
`along` runs east (bearing 80), `out` south (bearing 170) along Midland Road, which is at along = 67.3; the east wing's
piazza wall is at along = 31. The pin stands on the entrance hall.
"""

# The mapped outline (OpenStreetMap way 4680891), [lon, lat].
OUTLINE = [
    [-0.128921, 51.5301445], [-0.1287076, 51.5302289], [-0.1286819, 51.5302389], [-0.1284426, 51.5303335],
    [-0.1284367, 51.5303277], [-0.1283259, 51.5303714], [-0.1283095, 51.5303553], [-0.1278686, 51.5305295],
    [-0.127862, 51.530523], [-0.1278525, 51.5305268], [-0.1278579, 51.5305469], [-0.1279013, 51.5305424],
    [-0.1279097, 51.5305444], [-0.1281128, 51.5305234], [-0.1282088, 51.5308826], [-0.1282556, 51.5308778],
    [-0.1282758, 51.5309532], [-0.1282234, 51.5309586], [-0.1282261, 51.5309686], [-0.1277294, 51.5310199],
    [-0.1277272, 51.531012], [-0.1276746, 51.5310174], [-0.1276499, 51.5309246], [-0.1276275, 51.5309269],
    [-0.1276249, 51.5308493], [-0.1276164, 51.5308174], [-0.1276211, 51.5308169], [-0.1275732, 51.5306377],
    [-0.127421, 51.5306987], [-0.1273858, 51.5306647], [-0.1273032, 51.5306978], [-0.1273134, 51.5307363],
    [-0.1271593, 51.5307522], [-0.1271359, 51.5306649], [-0.1270647, 51.5306722], [-0.1270659, 51.5306768],
    [-0.1269413, 51.5306897], [-0.1268997, 51.5305339], [-0.1268722, 51.5305367], [-0.1266247, 51.5296387],
    [-0.126499, 51.5291825], [-0.1264963, 51.5291727], [-0.1269718, 51.5289846], [-0.1269885, 51.5290453],
    [-0.1270083, 51.5291171], [-0.1270769, 51.5293661], [-0.1271386, 51.5295901], [-0.1271632, 51.5296793],
    [-0.1273266, 51.5296148], [-0.1273069, 51.5296036], [-0.1273886, 51.5295714], [-0.1274702, 51.5295391],
    [-0.1274764, 51.5295556], [-0.1275004, 51.5295461], [-0.1275082, 51.5295538], [-0.1280191, 51.529352],
    [-0.1280326, 51.5293652], [-0.128099, 51.529339], [-0.128921, 51.5301445]]

# Corners of the outline used by the parts (indexes into OUTLINE).
CONSERVATION = range(13, 28)      # the Centre for Conservation, north side
EUSTON_SE, EUSTON_SW = 41, 42     # the conference centre's front on Euston Road, at Midland Road and the piazza
PIAZZA_S = 43                     # the conference centre's piazza wall, a little up from Euston Road


def draw(h):
    w = h.site(58)
    e = h.site(80)
    part = h.part
    p = []

    def r(*pts):
        pts = [list(q) for q in pts]
        return pts + [pts[0]]

    def meet(o):
        """The point on the east wing's piazza line (E along = 31) at W out = o."""
        f0, f1 = e.of(w.at(0, o))[0], e.of(w.at(10, o))[0]
        return w.at(10 * (31 - f0) / (f1 - f0), o)

    # West wing: the low brick base under its roofs, the long slope along Ossulston Street and the one on the north
    # side, the tall flat-roofed block at the back and the brick range between it and the reading-room roofs.
    p.append(part(w.box(-58.5, -10, -67.3, 40.5), 0, 12))
    p.append(part(w.box(-58.5, -47, -67.3, 40.5), 12, 19, 7, 'hipped'))
    p.append(part(w.box(-47, -12, -67.0, -58), 12, 19, 7, 'hipped'))
    p.append(part(w.box(-48, -12, -60, -27), 0, 27))
    p.append(part(w.box(-47, 18, -28, -17), 0, 21))
    # The two great hipped roofs with flat tops over the reading rooms, the lower one to the piazza.
    p.append(part(w.box(-50, -10, 15, 40.5), 12, 21, 9, 'mansard'))
    p.append(part(w.box(-48, -12, -17, 15), 12, 24, 10, 'mansard'))
    # The low skylit range on the north side, round to the east wing's back.
    p.append(part(r(w.at(-12, -65), w.at(26, -65), e.at(22, -78.4), e.at(22, -36), w.at(18, -28), w.at(-12, -28)),
                  0, 10))

    # Entrance hall, from the west wing to the east wing's piazza line: a link to the brick range, then three long
    # hipped slate roofs stepping up from the piazza towards the clock tower.
    p.append(part(r(w.at(-10, -17), meet(-17), meet(-5), w.at(-10, -5)), 0, 20))
    p.append(part(r(w.at(-10, -5), meet(-5), meet(41), w.at(-10, 41)), 0, 9))
    for o0, o1, top, roof in ((28, 41, 15, 6), (14, 28, 20, 8), (-5, 14, 26, 10)):
        p.append(part(r(w.at(-10, o0), meet(o0), meet(o1), w.at(-10, o1)), 9, top, roof, 'hipped'))

    # East wing, the back: the block behind the clock tower, its lower north side and the ventilation block on the
    # north-east corner.
    p.append(part(e.box(22, 67.3, -50, -6), 0, 27))
    p.append(part(r(e.at(22, -78.4), e.at(33.6, -83.2), e.at(35.3, -79.1), e.at(41.6, -81.7), e.at(41.7, -86.1),
                    e.at(52.5, -85.9), e.at(52.4, -76.1), e.at(66.1, -76.5), e.at(66.0, -58.9), e.at(67.3, -58.9),
                    e.at(67.3, -50), e.at(22, -50)), 0, 15))
    p.append(part(e.box(41.7, 52.5, -86, -50), 0, 29))
    # The clock tower, where the wings meet.
    p.append(part(e.box(25, 31, -6, 1), 0, 44))
    # The top block under its hipped slate roof, and the terraces stepping down to the piazza and Euston Road.
    p.append(part(e.box(33, 61, -3, 13), 0, 37, 5, 'hipped'))
    p.append(part(e.box(31, 61, 13, 20), 0, 29))
    p.append(part(e.box(61, 67.3, -6, 75), 0, 22))
    p.append(part(e.box(31, 61, 20, 50), 0, 23))
    p.append(part(e.box(31, 67.3, 50, 75), 0, 18))
    # The conference centre on Euston Road, behind the long wall to the piazza.
    p.append(part(r(e.at(31.3, 75), e.at(67.3, 75), OUTLINE[EUSTON_SE], OUTLINE[EUSTON_SW], OUTLINE[PIAZZA_S]),
                  0, 14))

    # The Centre for Conservation on the north side.
    p.append(part([OUTLINE[i] for i in CONSERVATION] + [OUTLINE[CONSERVATION[0]]], 0, 16))

    # Its mark: the west wing's stepped roofs, the clock tower and the east wing's terraces.
    mark = ['......#....',
            '......#....',
            '......#.##.',
            '......#####',
            '..##..#####',
            '.####.#####',
            '###########',
            '#.#.#.#####',
            '###########']
    # Seen from the gate on Euston Road at Ossulston Street, looking north-north-east across the piazza.
    return {'o': [OUTLINE], 'p': p, 'v': 15, 'g': mark}
