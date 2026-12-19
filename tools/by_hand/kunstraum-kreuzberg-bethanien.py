"""Kunstraum Kreuzberg/Bethanien, Mariannenplatz 2, Berlin-Kreuzberg: the former Central-Diakonissenhaus Bethanien, a
deaconesses' hospital (first design Ludwig Persius; built 1845 to 1847 by Theodor August Stein under Friedrich August
Stueler, with Friedrich Wilhelm IV's hand in the plans). Closed as a hospital in 1970, saved from demolition and listed;
the gallery is on the ground floor of the main building. Kuenstlerhaus Bethanien, a separate record, left in 2010.

A long three-storey block in yellow brick, Rundbogenstil, facing east onto Mariannenplatz, with two wings running back
west into the garden (the horseshoe of the sources) and a middle wing behind the entrance ending in a rounded apse. In
the middle of the front a projecting risalit with square corner piers carries the two slender towers, square below and
octagonal above, under tall octagonal spires, and between them a small bell gable.

Sources: German Wikipedia "Bethanien (Berlin)" (the horseshoe plan; the towers 35 m high, published); OpenStreetMap
way 17966278 "Bethanien" (outline, 3 levels) and way 1553416558 "Bethanien Suedflugel"; photographs on Wikimedia
Commons: the front from the square ("Bethanien - panoramio.jpg"), the front and south side from the south-east
("Berlin, Kreuzberg, Mariannenplatz 1-3, Bethanien.jpg"), a 1912 postcard of the risalit ("Berlin-Kreuzberg
Postkarte 054.jpg"), and an Esri World Imagery aerial view (roofs, wings, apse, the north annex with its two red
corner roofs; tower shadows). The outline is OpenStreetMap's, which sits on the aerial view; plan positions come from
it. Estimated from the frontal photograph, scaled on the 35 m spire tips: main cornice 17 m, risalit parapet 18.4 m,
corner piers 20 m, tower shafts square to 18.4 m and octagonal to 25 m, spires 26 to 35 m, bell gable 23 m.
Estimated from the aerial view only: the low gabled roof on the north wing (to 19.5 m), the chapel wing (eave 15 m,
ridge 19 m) and its apse (13 m), the north annex (eave 14 m, hipped to 17 m; corner roofs to 18 m); the front wing
and south wing roofs read flat behind the cornice.

`along` runs north-north-east (bearing 22.8), with the front on Mariannenplatz; `out` runs east-south-east, towards
the square, so the front wall is at out = 33.4, the risalit front at 37 and the tower fronts at 39.4; the garden side
is at out = -58. The origin is 52.504 N, 13.424 E. The towers' axis is at along = -5.1, the south wing at along = -59
to -42, the north wing at along = 31 to 48.5, the north annex beyond it to along = 74. The pin stands on the north
annex, inside the outline; the entrance under the towers is at about 52.50382 N, 13.42451 E.
"""

import math

# The outline, from OpenStreetMap way 17966278 as held in assets/buildings before this file ([lon, lat]).
OUTLINE = [
    (13.424428, 52.503764), (13.424409, 52.503735), (13.424421, 52.503732), (13.424411, 52.503718), (13.424390, 52.503724),
    (13.424394, 52.503729), (13.424355, 52.503739), (13.424128, 52.503408), (13.424139, 52.503405), (13.424130, 52.503391),
    (13.424109, 52.503397), (13.424114, 52.503403), (13.423914, 52.503454), (13.423909, 52.503446), (13.423885, 52.503453),
    (13.423894, 52.503465), (13.423906, 52.503462), (13.423912, 52.503470), (13.423123, 52.503669), (13.423119, 52.503662),
    (13.423127, 52.503660), (13.423117, 52.503645), (13.423094, 52.503651), (13.423099, 52.503658), (13.422902, 52.503707),
    (13.422898, 52.503701), (13.422877, 52.503707), (13.422885, 52.503719), (13.422894, 52.503716), (13.422977, 52.503838),
    (13.422969, 52.503840), (13.422975, 52.503848), (13.423186, 52.503795), (13.423191, 52.503802), (13.423236, 52.503791),
    (13.423217, 52.503763), (13.423471, 52.503698), (13.423518, 52.503766), (13.423748, 52.503709), (13.423704, 52.503643),
    (13.423979, 52.503571), (13.424022, 52.503633), (13.423932, 52.503656), (13.424012, 52.503772), (13.424102, 52.503749),
    (13.424148, 52.503816), (13.423884, 52.503884), (13.423911, 52.503923), (13.423905, 52.503924), (13.423911, 52.503933),
    (13.423883, 52.503945), (13.423873, 52.503963), (13.423875, 52.503973), (13.423892, 52.503990), (13.423903, 52.503995),
    (13.423919, 52.503999), (13.423954, 52.503997), (13.423990, 52.504044), (13.424248, 52.503978), (13.424290, 52.504039),
    (13.424201, 52.504062), (13.424285, 52.504182), (13.424371, 52.504160), (13.424414, 52.504222), (13.423624, 52.504425),
    (13.423618, 52.504416), (13.423628, 52.504414), (13.423619, 52.504401), (13.423600, 52.504406), (13.423603, 52.504411),
    (13.423412, 52.504460), (13.423407, 52.504453), (13.423384, 52.504459), (13.423392, 52.504471), (13.423400, 52.504469),
    (13.423484, 52.504590), (13.423473, 52.504593), (13.423479, 52.504601), (13.423623, 52.504564), (13.423703, 52.504680),
    (13.423684, 52.504685), (13.423726, 52.504745), (13.423780, 52.504731), (13.423793, 52.504736), (13.423809, 52.504734),
    (13.423829, 52.504763), (13.423934, 52.504736), (13.423915, 52.504709), (13.423925, 52.504701), (13.423926, 52.504693),
    (13.423982, 52.504679), (13.423906, 52.504570), (13.423916, 52.504567), (13.423873, 52.504505), (13.423943, 52.504487),
    (13.423966, 52.504521), (13.424066, 52.504495), (13.424049, 52.504470), (13.424179, 52.504437), (13.424197, 52.504461),
    (13.424293, 52.504437), (13.424273, 52.504407), (13.424387, 52.504378), (13.424409, 52.504409), (13.424509, 52.504383),
    (13.424487, 52.504350), (13.424617, 52.504316), (13.424654, 52.504371), (13.424745, 52.504347), (13.424710, 52.504296),
    (13.424740, 52.504289), (13.424729, 52.504273), (13.424719, 52.504276), (13.424488, 52.503942), (13.424529, 52.503931),
    (13.424534, 52.503937), (13.424555, 52.503932), (13.424547, 52.503921), (13.424540, 52.503923), (13.424521, 52.503896),
    (13.424536, 52.503892), (13.424545, 52.503877), (13.424536, 52.503864), (13.424519, 52.503859), (13.424498, 52.503865),
    (13.424448, 52.503792), (13.424469, 52.503786), (13.424477, 52.503776), (13.424471, 52.503765), (13.424450, 52.503758),
    (13.424428, 52.503764),
]

EAVE = 17.0          # the main cornice of the three-storey block
RISALIT = 18.4       # the parapet of the middle risalit
AXIS = -5.1          # the towers' axis
TOWERS = (-11.3, 1.1)


def draw(h):
    s = h.site(22.8, 52.504, 13.424)

    def p(pts, base, top, roof=0, shape=''):
        return [[s.ring(pts)], base, top, roof, shape, None, 0]

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        return [[s.box(a0, a1, o0, o1)], base, top, roof, shape, None, 0]

    def octagon(a, o, r, base, top, roof=0, shape=''):
        return [[s.circle(a, o, r, n=8)], base, top, roof, shape, None, 0]

    parts = [
        # the front wing on Mariannenplatz, flat behind the cornice, with its north end block and the two stair
        # projections on the garden side
        box(-58.3, 48.6, 17.2, 33.4, 0, EAVE),
        box(48.6, 55.3, 24.8, 31.5, 0, EAVE),
        box(-37.1, -23.1, 10.6, 17.2, 0, EAVE),
        box(11.6, 26.2, 9.9, 16.3, 0, EAVE),
        # the south wing (Suedfluegel, New Yorck), back to the garden, flat
        box(-58.7, -44.7, -38.7, 17.2, 0, EAVE),
        box(-44.9, -36.6, -20.0, -3.2, 0, EAVE),
        box(-59.5, -42.4, -57.5, -38.7, 0, EAVE),
        # the north wing, with a low gabled roof and three shallow projections on its north side
        box(33.7, 48.8, -41.8, 17.2, 0, EAVE),
        box(31.0, 48.0, -58.5, -41.8, 0, EAVE),
        box(33.7, 48.5, -58.3, 17.2, EAVE, EAVE + 2.5, 2.5, 'gabled'),
        box(48.8, 52.6, -24.6, -17.3, 0, EAVE),
        box(48.8, 52.5, -7.6, -0.6, 0, EAVE),
        box(48.8, 52.7, 7.9, 15.2, 0, EAVE),
        # the middle wing behind the entrance, gabled, its ridge meeting the front wing; the rounded apse at its end
        box(-15.0, 4.3, -2.5, 21.0, 0, 19.0, 4.0, 'gabled'),
        p([(-5.6 + 4.0 * math.cos(math.radians(t)), -2.5 + 4.0 * math.sin(math.radians(t))) for t in range(180, 361, 15)],
          0, 13.0),
        # the north annex: hipped, a projection on its north front and two corner blocks under red pyramid roofs
        box(48.5, 69.2, -47.9, -29.7, 0, 17.0, 3.0, 'hipped'),
        box(69.2, 73.8, -43.6, -35.9, 0, 14.0),
        box(62.0, 69.9, -49.3, -43.6, 0, 18.0, 3.0, 'pyramidal'),
        box(62.0, 69.9, -35.9, -30.5, 0, 18.0, 3.0, 'pyramidal'),
        # the middle risalit, its square corner piers with small caps, and the bell gable between the towers
        box(-17.4, 7.6, 17.2, 37.0, 0, RISALIT),
        box(-18.1, -16.4, 35.2, 37.9, 0, 20.0, 0.6, 'pyramidal'),
        box(6.3, 7.6, 35.2, 37.6, 0, 20.0, 0.6, 'pyramidal'),
        box(AXIS - 1.8, AXIS + 1.8, 32.5, 37.0, RISALIT, 23.0, 1.5, 'gabled'),
    ]
    # the two towers: square shafts to the parapet, octagonal above, a cornice, and the octagonal spires to 35 m
    for a in TOWERS:
        parts += [
            box(a - 2.0, a + 2.0, 35.4, 39.4, 0, RISALIT),
            octagon(a, 37.4, 2.15, RISALIT, 25.0),
            octagon(a, 37.4, 2.5, 25.0, 26.0),
            octagon(a, 37.4, 2.3, 26.0, 35.0, 9.0, 'pyramidal'),
        ]

    o = [[[lon, lat] for lon, lat in OUTLINE]]
    g = ['..#.....#..',
         '..#.....#..',
         '.###...###.',
         '.###...###.',
         '.###.#.###.',
         '###########',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '#####.#####',
         '#####.#####']
    return {'o': o, 'p': parts, 'v': 292.8, 'g': g}
