"""Museum Kueppersmuehle fuer Moderne Kunst (MKM), Philosophenweg 55, Duisburg Inner Harbour. A brick grain mill of
1908 to 1916 (three wings of seven storeys, the 1912 western part with its boiler house and chimney) and its steel
silos of 1934, converted into a museum by Herzog & de Meuron (opened 1999); their extension on the far side of the
silos opened in 2021 (the earlier scheme of a box floating on the silos was abandoned in 2011 and its steel scrapped,
so nothing of it is drawn).

The complex is one long row on the south quay of the harbour basin, known from the water: from west to east the mill,
gabled and six storeys high along most of its length and a storey higher in its eastern section; the white silo block
with its concrete head and viewing gallery; and the brick extension, three volumes of different heights, the tallest
crowned along its quay front by the zigzag profile of its top-lit shed roof, the next a wedge whose east side follows
the 40 m building-free strip along the A59 motorway, the third (stairs, services, art handling) behind them.
Behind the mill stand lower brick wings, the stair tower, and in the south-west the boiler house with its chimney.

Sources: the OpenStreetMap building "Kueppersmuehle" (way 1584419287) and its building:parts, whose outline matches the
architects' plans; Herzog & de Meuron's project text and fact sheet for the extension; the architects' section S1 and
third-floor plan (published by Dezeen, 2021); de.wikipedia; photographs on Wikimedia Commons: the quay front from
across the basin ("Museum Kueppersmuehle-1Duisburg-2025-09-msu-.jpg"), the west gable with the boiler house and
chimney ("...-2025-09-msu-.jpg"), the south side with the silos ("Kuppersmuhle-Museum-Duisburg-October-2024.jpg").

Published: the extension's three parts at about 33.5, 30.5 and 27.5 m, its 54 by 25 m extent and 850 m2 footprint;
the silos at 42.75 m (de.wikipedia, taken here as the top of the head). Plan positions are OpenStreetMap's. Estimated
from the section (scaled by the mill's mapped length, as its scale bar disagrees) and the photographs: the mill's quay
front at 22 m with its roof rising to 27.5 m on the south side (the west gable shows a half gable, sloping only to the
north), the eastern section at 29.5 m, the silo cylinders and gallery at 36.5 m, the extension's front parapet at
29 m under eight roof teeth to 33.5 m, the boiler house 15 to 18.5 m, the chimney 35 m, the lower rear wings from
OpenStreetMap's storey counts.

`along` runs east-north-east (bearing 76) along the quay front, from the mill's north-west corner (along = 0) to the
extension's north-east corner (along = 155.5); `out` runs south-south-east, away from the water, the quay front at
out = 0. The pin stands on the mill, at along 60, out 11.5.
"""

# The OpenStreetMap outline of the whole complex (way 1584419287), [lon, lat].
OUTLINE = [
    [6.774011, 51.441006], [6.773991, 51.44106], [6.773821, 51.441034], [6.773837, 51.440991], [6.7739, 51.441001],
    [6.773907, 51.440982], [6.773922, 51.440984], [6.773942, 51.440976], [6.773941, 51.440961], [6.773983, 51.440967],
    [6.77402, 51.440872], [6.773726, 51.440828], [6.773672, 51.440968], [6.773779, 51.440983], [6.773764, 51.441025],
    [6.773553, 51.440994], [6.77349, 51.44115], [6.774857, 51.441356], [6.775478, 51.441447], [6.775473, 51.441459],
    [6.775665, 51.441486], [6.775456, 51.441114], [6.775438, 51.441164], [6.775184, 51.441128], [6.775151, 51.441215],
    [6.774922, 51.44118], [6.774934, 51.441149], [6.774961, 51.441157], [6.774976, 51.441137], [6.77506, 51.441162],
    [6.775123, 51.441082], [6.774975, 51.441039], [6.774834, 51.441018], [6.774835, 51.441014], [6.774677, 51.440981],
    [6.774637, 51.441087], [6.774619, 51.441155], [6.774335, 51.441112], [6.774395, 51.441108], [6.774423, 51.441067],
    [6.774285, 51.441048], [6.774281, 51.441104], [6.774268, 51.441102], [6.774241, 51.441098], [6.774263, 51.441042],
    [6.774011, 51.441006]]

BEARING = 76
FRONT = 22.0        # the mill's quay front
MILL = 27.5         # the mill roof at its high south side
EAST = 29.5         # the mill's eastern section
SILO = 36.5         # silo cylinders and gallery
HEAD = 42.75        # the silo head
PARAPET = 29.0      # the extension's quay front under the roof teeth
TEETH = 33.5        # the tallest extension volume, to the tips of its shed roof
WEDGE = 30.5        # the wedge on the motorway side
BACK = 27.5         # the third part, behind


def draw(h):
    s = h.site(BEARING, 51.44115, 6.77349)
    part = h.part
    p = []

    # The mill, west of its eastern section: the quay front, the roof falling to the north from the high south side.
    p.append(part(s.box(0.0, 76.1, 0.0, 18.2), 0, FRONT))
    p.append([[s.box(0.0, 76.1, 0.0, 8.5)], FRONT, MILL, MILL - FRONT, 'skillion', (BEARING - 90) % 360, 0])
    p.append(part(s.box(0.0, 76.1, 8.5, 18.2), FRONT, MILL))
    # Its wing to the yard, the stair tower, and the bridge to the boiler house.
    p.append(part(s.box(31.2, 49.2, 18.2, 24.5), 0, 22.0))
    p.append([[s.ring([(52.0, 18.3), (50.8, 24.3), (60.6, 24.7), (59.8, 19.7), (55.9, 18.3)])], 0, 24.0, 1.5,
              'skillion', (BEARING + 90) % 360, 0])
    p.append(part(s.box(15.0, 19.2, 18.1, 23.0), 3.2, 6.4))
    # The eastern section, a storey higher.
    p.append(part(s.ring([(76.1, 0.6), (97.6, 0.6), (97.3, 20.8), (97.2, 26.3), (75.5, 26.0), (76.1, 18.4)]), 0, EAST))
    # The lower wings behind it, and the shed east of them (OpenStreetMap's storeys).
    p.append(part(s.box(75.5, 81.4, 26.0, 37.9), 0, 13.0, 3.0, 'gabled'))
    p.append(part(s.box(81.4, 97.1, 26.1, 36.9), 0, 11.0, 3.0, 'gabled'))
    p.append(part(s.ring([(97.2, 26.9), (97.2, 24.3), (99.2, 23.9), (106.0, 25.0), (108.1, 34.7), (97.0, 36.9)]),
                  0, 9.4, 3.0, 'half-hipped'))
    p.append(part(s.box(81.3, 86.9, 36.8, 37.4), 0, 4.0))

    # The boiler house in the south-west, gabled to the west, its higher flat block to the south, and the chimney.
    p.append(part(s.box(7.3, 23.7, 22.8, 33.4), 0, 18.5, 3.5, 'gabled'))
    p.append(part(s.box(7.2, 23.8, 33.4, 38.9), 0, 18.5))
    p.append(part(s.box(23.7, 28.2, 28.0, 33.5), 0, 8.0))
    p.append(part(s.box(23.7, 28.2, 33.5, 38.9), 0, 18.5))
    p.append(part(s.circle(25.3, 26.8, 1.7, 16), 0, 35.0))

    # The silos: twelve cylinders, three along and four out, round a filled core, under the gallery; the head above.
    p.append(part(s.box(99.0, 112.5, 2.0, 19.4), 0, SILO))
    for a in (100.3, 105.75, 111.2):
        for o in (3.1, 8.15, 13.2, 18.25):
            p.append(part(s.circle(a, o, 2.6, 20), 0, SILO))
    p.append(part(s.ring([(103.2, 0.8), (107.4, 0.9), (109.4, 2.1), (109.4, 11.6), (107.3, 13.3), (103.1, 13.0),
                          (101.7, 11.4), (101.9, 2.0)]), SILO, HEAD))

    # The extension. The tallest volume: walls to the parapet, then eight shed-roof teeth whose ridges run inland.
    p.append(part(s.ring([(113.9, 1.0), (141.8, 1.3), (141.8, 20.8), (140.9, 22.4), (113.6, 22.4)]), 0, PARAPET))
    n, a0, a1 = 8, 113.9, 141.8
    for i in range(n):
        b0 = a0 + (a1 - a0) * i / n
        b1 = a0 + (a1 - a0) * (i + 1) / n
        p.append(part(s.box(b0, b1, 1.2, 20.8), PARAPET, TEETH, TEETH - PARAPET, 'gabled'))
    # The wedge on the motorway side, and the third part behind.
    p.append(part(s.ring([(141.8, 0.0), (155.5, 0.2), (141.8, 20.8)]), 0, WEDGE))
    p.append(part(s.ring([(113.6, 22.4), (140.9, 22.4), (131.4, 36.8), (131.5, 31.2), (113.5, 30.9)]), 0, BACK))

    return {
        'o': [OUTLINE],
        'p': p,
        'v': (BEARING + 90) % 360,
        'g': [
            '.....#.....',
            '.....#.....',
            '#.#.###....',
            '#######....',
            '#########..',
            '###########',
            '###########',
            '###########',
            '###########',
        ],
    }
