"""Luma Arles, Parc des Ateliers, 35 avenue Victor Hugo, Arles: the tower (Frank Gehry, 2014-2021) and the old railway
halls of the park (SNCF workshops of the 19th century; Les Forges, La Mécanique Générale and La Formation rehabilitated
by Selldorf Architects, La Grande Halle by Moatti & Rivière, Le Magasin Électrique by Atelier LUMA with BC architects
and Assemble, as luma.org lists them; park by Bas Smets).

Measured: every height, and the shapes of the tower, from the IGN LiDAR HD surface and terrain models (0.5 m grid,
data.geopf.fr). Zero is the park, 9.6 m above sea level, which is also the ground of the halls. The terrace on the
avenue's side, where the tower is entered from the town, lies 7.4 m higher; the published 56 m of the tower is counted
from there (top at 73.2 m above sea level: 56 m over the terrace, 63.6 m over the park). The tower is drawn from the
survey's contours at 40, 50, 58, 62, 66, 69 and 71 m above sea level, each carried up as a step, so its twisting
steel-clad faces are flattened into steps and its overhangs are lost.
From OpenStreetMap: the outlines of the terrace and the halls, which agree with the survey.
Seen in photographs: the tower from the avenue (Wikipedia); the whole site from the south in drone views by Adrian
Deweerdt and Iwan Baan (selldorf.com, architecturalrecord.com): the flat stone-coloured shaft on the tower's
south-east side beside the steel, the stone-coloured blocks round the drum, the roofless west court of Les Forges with
its two rows of gabled walls, the gabled halls;
the planted court on the west side of Le Magasin Électrique (luma.org). The IGN aerial photograph shows the same plan.
Estimated: the walls of the court of Les Forges, which the survey leaves out: they are drawn at the height of the
roofed bays beside them, as the drone view shows, and 0.7 m thick. The east bay's gables likewise. Left out: the
Médico-Social, the Lampisterie and the Réfectoire, small houses of the park.

The tower's parts are in metres east and north of the record's pin (43.67424, 4.63663), which is on the tower. The
halls are laid out on the workshops' grid: `along` runs east-north-east (bearing 65) with the halls' long sides, `out`
runs south-south-east, away from the tower towards the Grande Halle.
"""
import math

LAT, LON = 43.67424, 4.63663

PODIUM = [(-38.2, 38.5), (-39.2, 30.0), (-44.4, -10.9), (-45.2, -17.8), (-30.5, -19.5), (-29.9, -15.8), (-22.6, -16.7),
          (-25.1, -31.7), (-23.3, -32.0), (-1.1, -35.8), (2.5, -36.4), (4.7, -27.0), (4.9, -25.7), (6.7, -24.8),
          (15.5, -20.1), (20.7, -30.5), (28.1, -45.1), (28.6, -44.9), (65.9, -27.6), (59.7, -13.2), (73.9, -6.4),
          (76.0, -5.4), (71.8, 3.5), (62.9, 22.1), (57.9, 22.8), (58.3, 20.8), (54.4, 19.1), (52.5, 24.0),
          (49.5, 28.6), (44.7, 29.1), (-23.0, 36.8)]
# The raised roof of the terrace's south-east corner, the stone-coloured blocks round the drum.
CORNER = [(41.3, -6.9), (52.8, -3.6), (61.5, -15.0), (66.4, -29.4), (28.5, -46.4), (18.5, -27.0), (18.5, -23.4),
          (39.6, -14.9), (38.3, -8.3)]
SOUTH = [(-20.5, -14.6), (-23.6, -30.6), (-22.6, -31.6), (-0.3, -36.6), (3.2, -36.0), (5.8, -22.0), (0.0, -18.0)]
SOUTH_TOP = [(-14.9, -20.5), (-16.5, -25.7), (-12.6, -29.8), (-5.6, -31.4), (1.9, -29.6), (1.5, -20.5)]
EAST = [(26.5, 2.4), (32.0, 2.3), (33.8, 0.5), (39.6, -14.9), (19.5, -24.0), (18.5, -23.4), (16.0, -17.5)]
CAFE = [(21.0, 25.5), (28.5, 30.5), (36.0, 20.0), (29.0, 14.5), (26.0, 14.0)]
CAFE_TOP = [(28.0, 26.5), (33.4, 20.3), (28.0, 16.4), (23.4, 22.6)]
# On the drum's roof: the stone-coloured shoulder of the shaft on the south-east, a glazed lantern on the west.
SHOULDER = [(17.1, 5.2), (23.0, 2.5), (21.8, -6.5), (18.3, -6.9), (18.7, -11.2), (11.3, -16.3), (5.7, -12.1),
            (8.7, -8.0)]
LANTERN = [(-16.9, 5.9), (-12.5, 2.8), (-13.5, -2.2), (-18.5, -3.6), (-21.5, -2.1), (-20.9, 3.9)]
# The tower: (from, to, ring), heights over the park, each ring a contour of the survey.
TOWER = [
    (24.2, 35.4, [(5.9, 19.4), (13.8, 17.2), (16.8, 15.2), (18.2, 12.1), (17.0, 3.6), (18.5, 2.1), (16.9, -2.9),
                  (8.7, -12.2), (3.8, -9.1), (-0.8, -13.5), (-7.7, -12.4), (-9.7, -10.8), (-9.7, -7.8), (-12.6, -3.7),
                  (-9.9, 3.2), (-15.8, 7.3), (-16.2, 12.9), (-13.6, 16.3), (-9.6, 18.7), (-4.6, 18.6), (-0.2, 14.0),
                  (1.4, 17.5)]),
    (35.4, 44.4, [(-10.1, 17.7), (-4.1, 17.6), (-1.2, 13.0), (-1.3, 10.5), (0.2, 11.0), (1.3, 17.0), (7.8, 17.4),
                  (13.8, 16.7), (16.3, 15.2), (17.2, 11.7), (14.6, 7.7), (15.6, 4.7), (18.0, 2.6), (18.0, 0.6),
                  (14.3, -6.3), (9.2, -11.7), (7.7, -11.7), (4.8, -8.6), (-2.2, -11.0), (-5.7, -10.4), (-11.6, -5.8),
                  (-9.4, 3.7), (-13.4, 6.3), (-14.2, 13.3), (-13.7, 15.8)]),
    (44.4, 50.4, [(-9.6, 17.7), (-3.7, 16.6), (-1.7, 13.6), (-1.8, 10.6), (1.2, 11.0), (0.3, 14.5), (4.8, 17.4),
                  (9.8, 16.3), (13.7, 12.2), (14.7, 9.7), (13.6, 5.2), (17.5, 3.1), (18.0, 1.1), (15.9, -3.8),
                  (9.2, -11.7), (7.3, -11.2), (4.8, -8.1), (-3.7, -10.4), (-7.7, -8.9), (-10.1, -6.3), (-11.1, -3.8),
                  (-9.0, 1.7), (-7.0, 1.6), (-6.4, 3.6), (-10.9, 4.7), (-14.3, 10.3), (-13.7, 15.3)]),
    (50.4, 54.4, [(-9.1, 17.2), (-4.7, 16.1), (-1.3, 10.0), (1.2, 11.0), (0.8, 15.0), (4.8, 16.9), (6.8, 16.9),
                  (13.2, 12.2), (13.1, 5.2), (17.0, 3.1), (18.0, 1.1), (13.8, -6.8), (8.7, -11.7), (4.8, -8.1),
                  (1.3, -9.0), (-0.6, -6.0), (-2.6, -6.5), (-5.6, -4.4), (-5.0, -1.9), (-7.5, -0.3), (-6.0, 2.1),
                  (-7.4, 5.7), (-10.9, 4.7), (-14.2, 11.3), (-13.2, 15.3)]),
    (54.4, 59.6, [(-9.2, 16.2), (-5.7, 15.6), (-3.7, 12.1), (-3.3, 9.6), (-5.9, 5.6), (-12.3, 8.3), (-12.7, 12.3)]),
    (54.4, 57.9, [(8.3, 13.9), (12.2, 11.3), (12.6, 5.2), (17.5, 2.6), (15.4, -4.3), (8.7, -11.7), (3.8, -7.6),
                  (1.3, -8.5), (-3.5, -2.4), (-7.0, -0.4), (-3.8, 8.1), (1.7, 8.0), (3.7, 9.4), (5.1, 7.4), (9.2, 8.3),
                  (11.7, 9.8)]),
    (57.9, 61.3, [(3.2, 8.9), (5.1, 6.9), (9.1, 7.8), (10.6, 5.3), (17.5, 2.6), (15.4, -4.3), (8.7, -11.7),
                  (3.8, -7.1), (0.3, -7.0), (-6.0, -0.4), (-4.3, 7.6), (0.6, 7.0)]),
    (61.3, 63.0, [(2.2, 8.0), (4.6, 6.9), (8.6, 7.8), (10.6, 5.8), (10.5, 2.3), (8.5, -0.7), (8.9, -3.7), (7.4, -5.7),
                  (0.4, -6.5), (-4.5, -1.4), (-4.9, 4.1), (-3.8, 7.6), (0.6, 6.5)]),
]


def draw(h):
    s = h.site(65, LAT, LON)
    part = h.part

    def en(pts):
        r = [[round(LON + e / s.k, 6), round(LAT + n / 111320, 6)] for e, n in pts]
        return r + [r[0]]

    drum = [(1.2 + 26.7 * math.cos(math.radians(t)), 3.5 + 26.7 * math.sin(math.radians(t))) for t in range(0, 360, 10)]
    p = []
    # The terrace, the blocks round the drum, the glass drum, and the tower rising out of it.
    p.append(part(en(PODIUM), 0, 7.4))
    p.append(part(en(CORNER), 7.4, 9.3))
    p.append(part(en(SOUTH), 0, 14.6))
    p.append(part(en(SOUTH_TOP), 14.6, 21.4))
    p.append(part(en(EAST), 0, 14.7))
    p.append(part(en(CAFE), 0, 13.0))
    p.append(part(en(CAFE_TOP), 13.0, 20.3))
    p.append(part(en(drum), 0, 24.2))
    p.append(part(en(SHOULDER), 24.2, 27.6))
    p.append(part(en(LANTERN), 24.2, 26.2))
    for lo, hi, ring in TOWER:
        p.append(part(en(ring), lo, hi))

    # Les Forges: twelve bays of 10.1 m, ridges running across the hall. The five west ones and half the sixth are a
    # court without a roof, the next five are roofed, the last holds plant in the open.
    bay = 121.1 / 12

    def wall(a, o0, o1):
        q = part(s.box(a, a + bay, o0, o1), 0, 9.5, 1.8, 'gabled')
        q[6] = 1    # the gable shows along the wall
        return q

    for i in (0, 1, 2, 3, 4, 5, 11):
        a = -53.4 + i * bay
        p.append(wall(a, 63.0, 63.7))
        p.append(wall(a, 87.1, 87.8))
    p.append(part(s.box(-53.4, -52.7, 63.7, 87.1), 0, 7.7))
    p.append(part(s.box(67.0, 67.7, 63.7, 87.1), 0, 7.7))
    for i in range(6, 11):
        a = -53.4 + i * bay
        p.append(part(s.box(a, a + bay, 63.0, 87.8), 0, 9.5, 1.8, 'gabled'))
    p.append(part(s.box(57.5, 67.0, 63.7, 87.1), 0, 5.1))    # the plant
    p.append(part(s.box(-15.0, 2.0, 65.0, 86.0), 5.0, 5.7))    # the timber shelter in the court
    # La Mécanique Générale: seven gabled bays, and a deep canopy along its west end.
    for i in range(7):
        a = -4.0 + i * (70.7 / 7)
        p.append(part(s.box(a, a + 70.7 / 7, 119.1, 177.8), 0, 9.5, 1.8, 'gabled'))
    p.append(part(s.box(-7.5, -4.0, 119.1, 177.8), 4.6, 5.0))
    # La Grande Halle: one long hall under a broad gable.
    p.append(part(s.box(-54.4, 66.6, 208.6, 249.6), 0, 20.7, 12.2, 'gabled'))
    # La Formation: a gabled house on the park's west side, its gables to the tower and to the pond.
    p.append(part(s.box(-83.8, -62.5, 62.9, 87.1), 0, 14.5, 3.5, 'gabled'))
    # Le Magasin Électrique, south of the Grande Halle: three gabled bays side by side.
    for a0, a1 in ((25.5, 40.5), (40.5, 54.0), (54.0, 68.5)):
        p.append(part(s.box(a0, a1, 264.5, 320.0), 0, 10.5, 2.9, 'gabled'))

    o = [en(PODIUM), en(SOUTH), en(CAFE), en(drum),
         s.box(-53.4, 67.7, 63.0, 87.8),
         s.box(-7.5, 66.7, 119.1, 177.8),
         s.box(-54.4, 66.6, 208.6, 249.6),
         s.box(-83.8, -62.5, 62.9, 87.1),
         s.box(25.5, 68.5, 264.5, 320.0)]
    # Its mark: the crumpled steel tower standing out of the round glass drum.
    mark = ['....##.....',
            '...####....',
            '..#####....',
            '...######..',
            '..######...',
            '...######..',
            '..#####....',
            '.#########.',
            '###########',
            '###########',
            '###########']
    # Seen from the park, south-west of the tower, past the halls: the camera looks north-east.
    return {'o': o, 'p': p, 'v': 35, 'g': mark}
