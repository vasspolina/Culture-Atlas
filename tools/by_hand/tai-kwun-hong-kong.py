"""Tai Kwun, 10 Hollywood Road, Central, Hong Kong: the former Central Police Station, Central Magistracy and Victoria
Prison compound (1841-1925), reopened as an arts centre on 29 May 2018 with two new buildings by Herzog & de Meuron:
JC Contemporary (the gallery, on the west above Old Bailey Street) and JC Cube (the hall, on the south-east above
Arbuthnot Road). Both are boxes clad in a grid of cast aluminium blocks and held up off the ground.

Sources. Plans and heights: the Hong Kong Lands Department's building survey (CSDI portal, dataset "Building"), which
gives each block's outline, base and top in metres above Principal Datum (mPD); its outlines are used, thinned to the
main corners. OpenStreetMap: the Superintendent's House and C Hall with their light well (relation 2001832), which the
survey query did not return, Bauhinia House (way 591035976) and the compound's edge (way 591035975). Photographs:
Iwan Baan's on ArchDaily (two aerials from the north over the parade ground; the boxes from the prison yard; the
Laundry Steps); Designboom (the prison yard, JC Contemporary between F, B and D Halls); Wikimedia Commons (the police
headquarters from Hollywood Road, the parade ground in 2018 and August 2026, the prison yard, JC Cube over the
Arbuthnot Road wall, the site map on the parade ground).

The slope. The ground climbs about 20 m from Hollywood Road (35.9 mPD) to the prison yard (56 mPD), and the map is
flat. Zero here is the parade ground, taken as 46.0 mPD (the Barrack Block's base is 46.1, the Armoury's 45.8), and
every height is mPD less 46. So all the blocks stand at their true heights to each other. The two prison levels are
drawn as terraces (the A and B Hall level at +4, the prison yard at +10). What lies below the parade ground is cut off:
the Hollywood Road front of the headquarters is really 10 m taller than drawn, the magistracy 2 m, the two small
quarters 3 to 4 m. On Chancery Lane the street is near the yard's own level, so the terrace edge there looks too high.

Surveyed tops (mPD): JC Contemporary 81.2, JC Cube 81.0 (base 58.1, taken as its underside), headquarters 57.1,
Barrack Block 67.8, Armoury 56.1, magistracy 63.8, Ablutions Block 62.8, A Hall 58.0, B Hall 62.1, D Hall 70.3, E Hall
69.0, F Hall 67.4, Married Sergeants' and Single Inspectors' Quarters 54.2 each. Both boxes thus end about 25 m above
the prison yard, 11 m over D Hall and 13 m over the Barrack Block's ridge.
Read off the photographs: JC Contemporary is two boxes, a gallery box about 7 m high held 4 m above the yard, an open
restaurant terrace 3 m high, and a taller box of 11 m; its roof is flat and bare. JC Cube is one box, about 2 m clear
of the yard and 9 m clear of the foot of the Laundry Steps, which go down eastwards under it.
Estimated: how much of each surveyed top is roof; the roof monitors on B and D Halls; F Hall's roof plant; the
Superintendent's House and C Hall (no survey height; judged against the Barrack Block and B Hall); Bauhinia House;
the supports under the boxes; the steps, drawn as three; the Arbuthnot Road wall's top (+8). The verandahs of the
Barrack Block and the headquarters are drawn as open floors in front of a set-back wall. Chimneys are left out.
Left out too: the Married Inspectors' Quarters (Block 4), which partly collapsed in 2016. Photographs of August 2026
show a hoarding and open sky where it stood, though the survey and OpenStreetMap still carry it.

Frame: h.site(0) at the pin (beside B Hall): `along` runs north, `out` runs east, in metres; the points below are
(east, north).
"""

ZERO = 46.0        # mPD of the parade ground
YARD = 10          # the prison yard, 56 mPD
LOW = 4            # the level of A and B Halls, about 50 mPD

JC_CONTEMPORARY = [(-50.0, 18.2), (-61.0, -3.1), (-31.7, -16.1), (-22.1, 5.8)]
JC_CUBE = [(9.7, -50.8), (37.9, -67.7), (44.0, -49.0), (14.6, -37.8)]
HQ = [(43.6, 72.3), (34.6, 75.0), (34.4, 74.2), (19.6, 78.4), (19.8, 79.3), (10.4, 82.0), (10.2, 81.2), (-4.6, 85.2),
      (-4.4, 86.0), (-13.9, 88.8), (-19.6, 67.2), (-10.8, 64.5), (-9.4, 69.5), (5.8, 65.1), (5.6, 64.5), (14.4, 62.0),
      (14.6, 62.5), (30.1, 58.3), (28.6, 53.1), (37.3, 50.6)]
MAGISTRACY = [(61.6, 8.3), (39.1, 15.5), (36.1, 5.6), (38.7, 4.8), (32.6, -15.2), (52.5, -21.5)]
SITE = [(-71.2, -21.2), (-61.7, -3.0), (-50.0, 18.4), (-42.7, 32.5), (-38.0, 30.4), (-29.8, 49.5), (-22.5, 66.4),
        (-13.6, 90.1), (18.5, 80.5), (43.8, 72.9), (53.3, 70.1), (63.4, 64.4), (62.4, 48.8), (69.8, 30.8),
        (52.9, -22.5), (50.2, -30.9), (39.1, -65.7), (39.1, -84.9), (-38.8, -40.0), (-66.9, -23.6)]


def quad(a, b, c, f0, f1, g0, g1):
    """A piece of the parallelogram with corner a, sides a-b and a-c: fractions f along a-b, g along a-c."""
    def at(f, g):
        return (a[0] + (b[0] - a[0]) * f + (c[0] - a[0]) * g, a[1] + (b[1] - a[1]) * f + (c[1] - a[1]) * g)
    return [at(f0, g0), at(f1, g0), at(f1, g1), at(f0, g1)]


def shrink(pts, f):
    cx, cy = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
    return [(cx + (x - cx) * f, cy + (y - cy) * f) for x, y in pts]


def draw(h):
    s = h.site(0)
    p = []

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    def add(pts, lo, hi, roof=0, shape=''):
        p.append(h.part(ring(pts), round(lo, 1), round(hi, 1), roof, shape))

    # The terraces: the prison yard, and the A and B Hall level north of it.
    add([(-66.9, -23.6), (-71.2, -21.2), (-61.7, -3.0), (-50.0, 18.2), (-22.1, 5.8), (-25.5, -2.0), (-16.9, -22.0),
         (15.2, -36.2), (14.6, -37.8), (9.7, -50.8), (12.3, -54.7), (33.6, -67.7), (37.5, -84.0), (-38.8, -40.0)], 0, YARD)
    add([(-48.9, 20.6), (-45.5, 27.5), (-17.9, 15.4), (9.1, 3.7), (31.7, -5.9), (30.0, -20.0), (44.5, -36.3),
         (40.9, -46.1), (-16.9, -22.0), (-25.5, -2.0), (-22.1, 5.8)], 0, LOW)

    # JC Contemporary: recessed entrance, gallery box, open restaurant floor, upper box.
    add(shrink(JC_CONTEMPORARY, 0.72), YARD, 14.2)
    add(JC_CONTEMPORARY, 14.2, 21)
    add(shrink(JC_CONTEMPORARY, 0.72), 21, 24.1)
    add(JC_CONTEMPORARY, 24.1, 35.2)

    # JC Cube over the Laundry Steps, its supports, and the granite wall on Arbuthnot Road.
    a, b, c = JC_CUBE[0], JC_CUBE[1], JC_CUBE[3]
    for f0, f1, top in ((0, 0.3, 8.3), (0.3, 0.55, 5.8), (0.55, 1, 3.3)):
        add(quad(a, b, c, f0, f1, 0, 1), 0, top)
    add(quad(a, b, c, 0.08, 0.24, 0.72, 0.95), 8.3, 12.1)
    add(quad(a, b, c, 0.08, 0.2, 0.08, 0.26), 8.3, 12.1)
    add(quad(a, b, c, 0.84, 0.9, 0.05, 0.9), 3.3, 12.1)
    add(JC_CUBE, 12.1, 35)
    add([(50.2, -30.9), (39.1, -65.7), (39.1, -76.0), (40.1, -76.0), (40.1, -65.9), (51.2, -31.2)], 0, 8)

    # Police Headquarters Block: tiled hipped roofs, a parapet on the Hollywood Road front, verandahs to the yard.
    core = HQ[:12] + [(-8.7, 72.0), (6.5, 67.6), (5.6, 64.5), (14.4, 62.0), (15.3, 65.1), (30.8, 60.8), (28.6, 53.1), (37.3, 50.6)]
    add(core, 0, 7.4)
    for q in ([(-9.4, 69.5), (5.8, 65.1), (6.5, 67.6), (-8.7, 72.0)], [(14.6, 62.5), (30.1, 58.3), (30.8, 60.8), (15.3, 65.1)]):
        add(q, 3.4, 4.6)
        add(q, 6.8, 7.4)
    add([(-10.2, 69.7), (39.3, 55.6), (43.0, 69.4), (-6.4, 83.5)], 7.4, 11.1, 3.7, 'hipped')
    add([(-19.6, 67.2), (-10.8, 64.5), (-5.2, 83.4), (-14.2, 86.1)], 7.4, 10.9, 3.5, 'hipped')
    add([(28.6, 53.1), (37.3, 50.6), (42.8, 69.6), (34.0, 72.2)], 7.4, 10.9, 3.5, 'hipped')
    add([(5.6, 64.5), (14.4, 62.0), (18.8, 77.0), (10.0, 79.5)], 7.4, 11.1, 3.7, 'hipped')
    add([(43.6, 72.3), (34.6, 75.0), (34.4, 74.2), (19.6, 78.4), (19.8, 79.3), (10.4, 82.0), (10.2, 81.2), (-4.6, 85.2),
         (-4.4, 86.0), (-13.9, 88.8), (-14.5, 86.3), (43.0, 69.9)], 7.4, 9.2)

    # Barrack Block: four storeys, three open verandah floors over an arcade, end pavilions and a canted centre.
    bay = [(7.8, 22.2), (6.0, 26.7), (-6.2, 32.0), (-10.3, 30.1)]
    add([(-37.8, 30.8), (26.5, 2.7), (32.2, 15.3), (22.8, 19.4), (20.4, 13.9), (6.7, 19.7), (4.9, 24.2), (-7.3, 29.5),
         (-11.4, 27.6), (-24.8, 33.3), (-22.2, 39.1), (-32.4, 43.5)], 0, 17.4)
    front = [(20.7, 16.7)] + bay + [(-23.6, 35.9), (-24.8, 33.3), (-11.4, 27.6), (-7.3, 29.5), (4.9, 24.2), (6.7, 19.7), (19.6, 14.2)]
    for z in (4.4, 8.8, 13.1):
        add(front, z - 0.3, z + 0.9)
    add(front, 16.8, 17.4)
    add([(-37.8, 30.8), (26.5, 2.7), (31.2, 12.6), (-33.4, 40.1)], 17.4, 21.8, 4.4, 'hipped')
    add([(26.5, 2.7), (32.2, 15.3), (22.8, 19.4), (17.1, 6.8)], 17.4, 21.5, 4.1, 'hipped')
    add([(-37.8, 30.8), (-32.4, 43.5), (-22.2, 39.1), (-27.8, 26.4)], 17.4, 21.5, 4.1, 'hipped')
    add([(7.8, 22.2), (6.0, 26.7), (-6.2, 32.0), (-10.3, 30.1), (-14.3, 20.6), (3.8, 12.7)], 17.4, 21.8, 4.4, 'hipped')

    # Armoury, Married Sergeants' Quarters, Single Inspectors' Quarters: two storeys under hipped roofs.
    add([(-12.5, 61.5), (-24.4, 67.3), (-32.1, 50.2), (-20.7, 44.8)], 0, 10.1, 3, 'hipped')
    add([(56.6, 39.5), (60.8, 49.2), (47.2, 55.2), (43.1, 45.2)], 0, 8.2, 2.8, 'hipped')
    add([(50.0, 61.9), (60.0, 57.6), (62.6, 64.3), (52.6, 68.2)], 0, 8.2, 2.5, 'hipped')

    # Central Magistracy: four tiled ranges round a light well, a flat stone colonnade towards Arbuthnot Road.
    a, b, c = (32.6, -15.2), (41.9, 14.6), (52.5, -21.5)
    add(quad(a, b, c, 0, 1, 0.85, 1), 0, 14.4)
    for f0, f1, g0, g1 in ((0, 1, 0, 0.32), (0, 1, 0.53, 0.85), (0, 0.28, 0, 0.85), (0.66, 1, 0, 0.85)):
        add(quad(a, b, c, f0, f1, g0, g1), 0, 17.8, 3.8, 'hipped')

    # The prison. Ablutions Block, A and B Halls; the Superintendent's House and flat-roofed C Hall with its well.
    add([(-20.7, 9.0), (-17.9, 15.4), (-45.5, 27.5), (-48.9, 20.6)], 0, 16.8, 3, 'hipped')
    add([(-17.9, 15.4), (-20.7, 9.0), (-16.0, 7.1), (-15.2, 9.0), (2.4, 1.3), (1.6, -0.6), (6.3, -2.7), (8.8, 3.6)], 0, 12)
    b_hall = [(-23.5, -2.9), (-0.6, -12.2), (2.7, -4.2), (-20.2, 5.1)]
    add(b_hall, 0, 14.8)
    add(quad(b_hall[0], b_hall[1], b_hall[3], 0.14, 0.86, 0.32, 0.68), 14.8, 16.1)
    for q in ([(1.7, -13.8), (18.1, -20.8), (20.1, -15.7), (4.8, -9.2)], [(4.1, -8.0), (10.0, -11.5), (12.9, -4.6), (6.9, -1.4)],
              [(6.4, -2.6), (19.9, -7.5), (22.4, -2.0), (9.1, 3.7)]):
        add(q, 0, 13.2)
    add([(18.1, -20.8), (26.5, -24.4), (31.7, -5.9), (22.4, -2.0)], 0, 18.5, 4, 'gabled')

    # D Hall: two white blocks with a lower link, each with a raised monitor on its flat roof.
    a, b, c = (-16.9, -22.0), (40.9, -46.1), (-12.8, -12.5)
    add(quad(a, b, c, 0, 0.56, 0, 1), 0, 22.5)
    add(quad(a, b, c, 0.56, 0.64, 0.25, 0.9), 0, 21.3)
    add(quad(a, b, c, 0.64, 1, 0, 1), 0, 22.5)
    add(quad(a, b, c, 0.04, 0.5, 0.33, 0.67), 22.5, 24.3)
    add(quad(a, b, c, 0.7, 0.92, 0.33, 0.67), 22.5, 24.3)

    # E Hall, Bauhinia House, F Hall.
    add([(33.6, -67.7), (12.3, -54.7), (7.7, -62.4), (29.1, -75.6)], 0, 23, 2.8, 'hipped')
    add([(32.0, -80.9), (35.1, -74.8), (39.0, -76.3), (39.0, -82.4)], 0, 13, 1.5, 'hipped')
    a, b, c = (-58.6, -6.6), (-29.6, -19.4), (-65.3, -21.1)
    add([(-29.6, -19.4), (-58.6, -6.6), (-65.3, -21.1), (-61.2, -23.4), (-37.1, -36.7)], 0, 19)
    add(quad(a, b, c, 0.45, 0.85, 0.15, 0.5), 19, 21.4)

    # Its mark: the two stacked aluminium boxes of JC Contemporary, held up over the yard.
    mark = ['###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '...#####...',
            '###########']
    # From over Hollywood Road on the north, as the aerial photographs look: the parade ground, then both boxes.
    return {'o': [ring(SITE)], 'p': p, 'v': 200, 'g': mark}
