"""Centro Andaluz de Arte Contemporaneo: the Monasterio de Santa Maria de las Cuevas (La Cartuja), Seville.

A Carthusian monastery (church 1410 to 1419, enlarged 1526; chapels, cloisters and cells of the fifteenth to eighteenth
centuries) turned into Charles Pickman's ceramics factory in 1841, with brick bottle kilns and a tall round chimney in its
courts; restored for Expo 92 and, in part, by Guillermo Vazquez Consuegra (1988 to 1995); the CAAC since 1997.

OpenStreetMap maps the complex as three flat outlines with no heights (the CAAC multipolygon with fourteen courts, the
church block, the factory wing to the south) and the kilns and chimney as points. Here the outlines are kept as the
ground mark, and the wings are laid out from the IGN PNOA orthophoto (near vertical, shadows short) and the Esri World
Imagery view (oblique, which shows the chimney and bell tower leaning north), with photographs from Wikimedia Commons:
"Chimeneas de la Cartuja.jpg" and "SevillaLaCartujaChimeneas.jpg" (the kilns, the chimney, the church's belfry and dome
seen from the south-east) and "Cartuja de Santa Maria de la Cuevas.jpg" (the west entrance front).

Nothing about the heights is published that I could find. Estimated: the chimney about 37 m (from its lean in the
oblique view against the lean of two-storey walls, and its shadow against the kilns' in the orthophoto); the kilns about
17 m on a 7.4 m drum (the orthophoto gives their width and places); the church nave 13 m to its parapet, the belfry 22 m,
the dome over the chapel by the apse 18 m, the cloister ranges 7 to 8 m at the eaves, the factory sheds 6 to 8.5 m. The
only published figure, the Capilla de Santa Ana's 13.8 by 4.8 m, is too small to place.

The frame is set at the record's pin with `along` running north and `out` running east, so (out, along) are plain metres
east and north of the pin: the church runs from out = 0 (west front) to out = 47 (apse) at along = 38 to 54; the row of
five kilns stands at out = 52 to 56 in the yard south of it; the factory wings reach along = -106. Free-standing
buildings (the domed Capilla de Afuera 40 m west, the sheds to the north and south) are left out.
"""
import math

CAAC = [(-6.007851, 37.398477), (-6.007851, 37.398499), (-6.007850, 37.398539), (-6.007877, 37.398556),
        (-6.008060, 37.398559), (-6.008203, 37.398567), (-6.008209, 37.398640), (-6.008067, 37.398638),
        (-6.008081, 37.399067), (-6.006848, 37.399071), (-6.006581, 37.398027), (-6.006781, 37.398006),
        (-6.006967, 37.397989), (-6.006982, 37.398097), (-6.007321, 37.398046), (-6.007297, 37.397962),
        (-6.007437, 37.397948), (-6.007491, 37.398105), (-6.007562, 37.398092), (-6.007536, 37.397935),
        (-6.007729, 37.397904), (-6.007729, 37.397894), (-6.007728, 37.397867), (-6.007262, 37.397880),
        (-6.007262, 37.397862), (-6.007261, 37.397807), (-6.007620, 37.397803), (-6.007616, 37.397522),
        (-6.007298, 37.397513), (-6.007076, 37.397511), (-6.007074, 37.397546), (-6.006985, 37.397547),
        (-6.006990, 37.397632), (-6.006897, 37.397636), (-6.006899, 37.397469), (-6.007541, 37.397464),
        (-6.007538, 37.397358), (-6.007650, 37.397358), (-6.007659, 37.397673), (-6.007721, 37.397672),
        (-6.007710, 37.397201), (-6.007613, 37.397202), (-6.007613, 37.397197), (-6.007612, 37.397110),
        (-6.007818, 37.397112), (-6.007840, 37.397373), (-6.007881, 37.397366), (-6.007895, 37.397881),
        (-6.007909, 37.398371), (-6.007845, 37.398374), (-6.007850, 37.398455), (-6.007851, 37.398477)]
# The church block with the small mudejar cloister in it.
CHURCH = [(-6.007705, 37.398488), (-6.007668, 37.398520), (-6.007614, 37.398569), (-6.007578, 37.398587),
          (-6.007504, 37.398596), (-6.007197, 37.398616), (-6.007158, 37.398349), (-6.007240, 37.398341),
          (-6.007253, 37.398307), (-6.007239, 37.398255), (-6.007484, 37.398225), (-6.007495, 37.398159),
          (-6.007589, 37.398147), (-6.007613, 37.398277), (-6.007677, 37.398275), (-6.007705, 37.398488)]
CLAUSTRILLO = [(-6.007510, 37.398415), (-6.007487, 37.398301), (-6.007321, 37.398322), (-6.007344, 37.398436),
               (-6.007510, 37.398415)]
FACTORY = [(-6.007612, 37.397110), (-6.007613, 37.397197), (-6.007587, 37.397197), (-6.007584, 37.397233),
           (-6.007636, 37.397233), (-6.007643, 37.397239), (-6.007644, 37.397310), (-6.007636, 37.397316),
           (-6.007552, 37.397318), (-6.007542, 37.397312), (-6.007540, 37.397234), (-6.007551, 37.397233),
           (-6.007553, 37.397197), (-6.007513, 37.397197), (-6.007510, 37.397425), (-6.006831, 37.397431),
           (-6.006829, 37.397884), (-6.006759, 37.397883), (-6.006767, 37.397480), (-6.006625, 37.397482),
           (-6.006622, 37.397422), (-6.006550, 37.397424), (-6.006550, 37.397462), (-6.006475, 37.397565),
           (-6.006453, 37.397607), (-6.006362, 37.397636), (-6.006343, 37.397629), (-6.006257, 37.397738),
           (-6.006198, 37.397710), (-6.006295, 37.397582), (-6.006367, 37.397497), (-6.006416, 37.397518),
           (-6.006523, 37.397424), (-6.006595, 37.397386), (-6.006633, 37.397397), (-6.006909, 37.397182),
           (-6.006652, 37.397177), (-6.006673, 37.397126), (-6.007612, 37.397110)]
# The west range (rectorate of the Universidad Internacional de Andalucia), joined to the cloister's north-west corner.
WEST = [(-6.008775, 37.398843), (-6.008863, 37.398836), (-6.008880, 37.398694), (-6.008894, 37.398567),
        (-6.008724, 37.398566), (-6.008543, 37.398568), (-6.008290, 37.398565), (-6.008216, 37.398564),
        (-6.008217, 37.398633), (-6.008292, 37.398632), (-6.008552, 37.398631), (-6.008575, 37.398983),
        (-6.008781, 37.398977), (-6.008775, 37.398843)]


def draw(h):
    s = h.site(0)
    part = h.part
    p = []

    def ll(r):
        return [[round(a, 6), round(b, 6)] for a, b in r]

    def box(x0, x1, y0, y1, top, roof=0, shape='', base=0):
        p.append(part(s.box(y0, y1, x0, x1), base, top, roof, shape))

    def quad(pts, top, roof=0, shape='', base=0):
        p.append(part(s.ring([(y, x) for x, y in pts]), base, top, roof, shape))

    def round_(x, y, r, base, top, roof=0, shape='', n=24):
        p.append(part(s.circle(y, x, r, n), base, top, roof, shape))

    # The church block round the Claustrillo, at the height of its chapels and galleries.
    p.append([[ll(CHURCH), ll(CLAUSTRILLO)], 0, 8.0, 0, '', None, 0])
    # The church: a single nave behind a parapet, the west front at out = 0, the polygonal presbytery to the east.
    box(0, 37, 39, 50, 13.0)
    apse = [(36, 38)] + [(41 + 6.5 * math.cos(math.radians(a)), 46 + 7.5 * math.sin(math.radians(a)))
                         for a in range(-90, 91, 30)] + [(36, 54)]
    quad(apse, 13.0)
    # The belfry on the nave's north side, by the presbytery.
    box(34.5, 38.0, 50.5, 54.0, 22.0, 2.0, 'pyramidal')
    # The octagonal lantern over the sacristy, north of the apse.
    round_(44.0, 58.5, 3.6, 8.0, 14.5, 3.0, 'dome', 8)
    # The domed chapel south-east of the apse: a square base, a drum and a dome with its lantern.
    box(41, 51, 29, 39, 11.0)
    round_(46.0, 34.0, 4.3, 11.0, 17.0, 4.3, 'dome')
    round_(46.0, 34.0, 0.8, 16.5, 18.5, 0.6, 'dome', 8)
    # The great cloister: the north range, the long east range and the south range with its new red roof.
    box(-5, 64, 84, 97, 9.5, 2.5, 'gabled')
    quad([(55, 97), (69, 97), (79, 18), (66, 18)], 10.0, 3.0, 'gabled')
    quad([(20, 0), (80, 9), (80, 21), (20, 12)], 11.0, 3.0, 'gabled')
    # The west range along the atrium, the low gallery beside it, and the buildings round the refectory.
    box(-15, -4, -20, 111, 10.0, 3.0, 'gabled')
    box(-4, 2, 12, 50, 7.0)
    box(-5, 15, -19, 12, 10.5, 2.5, 'hipped')
    box(23, 38, -14, -2, 7.0)
    box(0, 40, -30, -20, 7.0)
    # North-west: the garden court's north and west ranges and the wing that runs out to the university's range.
    box(-31, -15, 103, 111, 7.0)
    box(-32, -28, 63, 103, 6.0)
    box(-42, -15, 54, 63, 7.0)
    p.append([[ll(WEST)], 0, 9.0, 0, '', None, 0])
    # The factory to the south: the long west range, the white exhibition halls, the gabled range north of the sheds,
    # the four shed roofs, the east wing and the low ranges between, and the two wings set diagonally along the road.
    box(-12, -1, -106, -20, 11.0, 3.0, 'gabled')
    box(10, 36, -61, -30, 10.0)
    box(36, 45, -50, -33, 13.0)
    box(10, 39, -68.5, -61, 9.5, 2.5, 'gabled')
    box(39, 78, -67, -50, 6.0)
    box(72, 78.5, -70, -22, 6.5)
    box(78.5, 91, -70, -22, 11.5, 3.5, 'gabled')
    for y0, y1 in ((-80, -72.5), (-89, -80), (-98, -89)):
        box(20, 45, y0, y1, 8.5, 2.5, 'gabled')
    box(11, 45, -106, -98, 8.5, 2.5, 'gabled')
    box(2, 19, -97, -70, 7.0)
    box(45, 90, -80, -70, 6.0)
    quad([(61, -100), (65, -105), (99, -74), (95, -69)], 9.0, 2.5, 'gabled')
    quad([(95, -70), (100, -74), (126, -42), (121, -38)], 9.0, 2.5, 'gabled')
    # The round chimney, beside the church's sacristy.
    round_(54.5, 52.5, 2.0, 0, 20.0, 0, '', 16)
    round_(54.5, 52.5, 1.5, 20.0, 37.0, 0, '', 16)
    # The seven bottle kilns: a banded drum, then the brick cone narrowing to its collar.
    for x, y in ((53.0, 23.7), (53.0, 13.0), (52.6, 2.3), (54.0, -7.0), (56.0, -17.0), (55.0, -45.0), (89.0, -88.0)):
        round_(x, y, 3.7, 0, 5.5, 0, '', 20)
        round_(x, y, 3.0, 5.5, 10.0, 0, '', 20)
        round_(x, y, 2.3, 10.0, 17.0, 5.5, 'cone', 20)
    # The ground: the cloister and factory outlines (the church block lies inside the first) and the west range.
    o = [ll(CAAC), ll(FACTORY), ll(WEST)]
    # Its mark: the chimney between two bottle kilns.
    mark = ['.....#.....',
            '.....#.....',
            '.#...#...#.',
            '.#...#...#.',
            '###..#..###',
            '###..#..###',
            '###.###.###',
            '###########',
            '###########']
    # Seen from the south-east, as in the photographs: the kilns in front of the church's dome, belfry and chimney.
    return {'o': o, 'p': p, 'v': 320, 'g': mark}
