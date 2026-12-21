"""Luma Arles, Parc des Ateliers, Arles: the tower (Frank Gehry, 2014-2021) and the old railway halls of the park
(SNCF workshops of the 19th century, rehabilitated by Selldorf Architects; park by Bas Smets).

Sources: OpenStreetMap's mapping of the site (the tower as a site relation, "Tour Luma": the glass drum, three tower
parts with heights, the podium "Luma Arles"; the halls by name), the Esri World Imagery aerial of the park, and the
French Wikipedia article (tower 56 m, ten levels, clad in stainless steel blocks; the glass drum echoes the Roman
arena). Published: the tower's 56 m. From OpenStreetMap's tags: the drum 18 m, the tower's west block 40 m and east
block 26 m, the podium and its roof terraces 8 m (the 44-step stair up to it agrees), the Drum Café 4 m. Estimated
from the aerial: the halls' heights and their roofs (the Mécanique Générale and Les Forges as rows of gabled bays, the
ridges running across the halls as the aerial's stripes show; the Grande Halle under one broad gable; the Atelier de la
Formation hipped). The west half of Les Forges is left out: OpenStreetMap maps it as an open court.

The tower's parts are taken as mapped, in metres east and north of the tower's middle (43.67424, 4.63663). The halls
are laid out on the workshops' grid: `along` runs east-north-east (bearing 65) with the halls' long sides, `out` runs
south-south-east, away from the tower towards the Grande Halle. The record's pin lies about 210 m west of the tower.
"""

LAT, LON = 43.67424, 4.63663

DRUM = [(-18.8, 22.4), (-23.7, 16.0), (-24.9, 12.7), (-26.5, 8.4), (-26.9, 0.4), (-24.9, -7.4), (-20.6, -14.3),
        (-14.5, -19.5), (-7.1, -22.7), (-0.5, -23.4), (0.9, -23.5), (8.8, -21.9), (15.8, -18.0), (16.3, -17.5),
        (21.4, -12.2), (25.0, -5.0), (25.7, 0.1), (26.2, 3.0), (25.0, 10.9), (23.3, 15.2), (20.9, 19.0), (17.9, 22.4),
        (11.3, 27.0), (3.6, 29.4), (-4.5, 29.4), (-12.2, 27.0), (-15.7, 24.5)]
CORE = [(5.0, -8.7), (0.4, -14.0), (0.2, -14.2), (-1.9, -12.4), (-2.8, -11.7), (-4.6, -10.2), (-8.2, -10.5),
        (-11.2, -7.2), (-10.8, -5.3), (-10.0, -2.6), (-12.5, 0.5), (-11.4, 4.8), (-9.2, 4.9), (-5.9, 4.4), (-6.0, 6.5),
        (-5.7, 7.3), (-5.1, 9.5), (-3.0, 11.9), (0.0, 11.1), (3.0, 9.3), (4.3, 7.1), (4.1, 3.4), (4.4, 1.6),
        (8.9, -1.2), (6.2, -6.7), (5.6, -6.3), (4.4, -8.0)]
WEST = [(4.4, 1.6), (6.3, 3.5), (8.4, 2.8), (10.0, 3.7), (11.6, 4.5), (13.0, 6.7), (15.3, 10.6), (15.4, 13.4),
        (11.9, 16.3), (10.1, 19.4), (6.4, 18.3), (5.6, 14.5), (2.7, 17.3), (-2.5, 14.8), (-7.0, 11.7), (-8.6, 15.5),
        (-12.6, 13.7), (-15.8, 13.5), (-17.2, 11.5), (-18.0, 5.8), (-15.6, 5.6), (-14.7, 1.8), (-15.5, -1.3),
        (-16.7, -6.6), (-14.2, -10.2), (-13.4, -12.5), (-11.2, -13.8), (-10.1, -12.8), (-7.8, -13.3), (-4.8, -13.2),
        (-2.8, -11.7), (-4.6, -10.2), (-8.2, -10.5), (-11.2, -7.2), (-10.8, -5.3), (-9.9, -2.8), (-12.5, 0.5),
        (-11.4, 4.9), (-9.2, 4.9), (-5.9, 4.4), (-5.7, 7.3), (-5.1, 9.5), (-3.0, 11.9), (0.0, 11.1), (3.0, 9.3),
        (4.3, 7.1), (4.1, 3.4)]
EAST = [(10.0, 3.7), (12.9, 1.9), (13.7, 4.0), (20.2, 1.0), (17.9, -8.6), (15.3, -7.7), (13.9, -9.9), (15.8, -12.2),
        (7.3, -18.1), (2.8, -14.0), (0.9, -14.5), (0.4, -14.0), (5.0, -8.7), (4.4, -8.0), (5.6, -6.3), (6.2, -6.7),
        (8.9, -1.2), (4.4, 1.6), (6.3, 3.5), (8.4, 2.8)]
PODIUM = [(-38.2, 38.5), (-39.2, 30.0), (-44.4, -10.9), (-45.2, -17.8), (-30.5, -19.5), (-29.9, -15.8), (-22.6, -16.7),
          (-25.1, -31.7), (-23.3, -32.0), (-1.1, -35.8), (2.5, -36.4), (4.7, -27.0), (4.9, -25.7), (6.7, -24.8),
          (15.5, -20.1), (20.7, -30.5), (28.1, -45.1), (28.6, -44.9), (65.9, -27.6), (59.7, -13.2), (73.9, -6.4),
          (76.0, -5.4), (71.8, 3.5), (62.9, 22.1), (57.9, 22.8), (58.3, 20.8), (54.4, 19.1), (52.5, 24.0),
          (49.5, 28.6), (44.7, 29.1), (-23.0, 36.8)]
CAFE = [(28.0, 28.0), (34.7, 16.5), (25.0, 10.9), (23.3, 15.2), (20.9, 19.0), (17.9, 22.4)]


def draw(h):
    s = h.site(65, LAT, LON)
    part = h.part

    def en(pts):
        r = [[round(LON + e / s.k, 6), round(LAT + n / 111320, 6)] for e, n in pts]
        return r + [r[0]]

    p = []
    # The tower: the podium with its roof terraces, the glass drum, and the steel-clad tower rising out of the drum
    # in three blocks, the east one lowest, the middle one to the full 56 m.
    p.append(part(en(PODIUM), 0, 8.0))
    p.append(part(en(CAFE), 0, 4.0))
    p.append(part(en(DRUM), 0, 18.0))
    p.append(part(en(EAST), 18.0, 26.0))
    p.append(part(en(WEST), 18.0, 40.0))
    p.append(part(en(CORE), 18.0, 56.0))

    # Les Forges, the east half: seven gabled bays, ridges running across the hall.
    for i in range(7):
        a0 = 2.3 + i * (65.4 / 7)
        p.append(part(s.box(a0, a0 + 65.4 / 7, 63.2, 87.7), 0, 10.0, 3.0, 'gabled'))
    # La Mécanique Générale: a glazed strip on its west end, then seven gabled bays.
    p.append(part(s.box(-2.2, 4.0, 119.1, 177.6), 0, 8.0))
    for i in range(7):
        a0 = 4.0 + i * (63.4 / 7)
        p.append(part(s.box(a0, a0 + 63.4 / 7, 119.3, 177.7), 0, 11.0, 3.5, 'gabled'))
    # La Grande Halle: one long hall under a broad gable.
    p.append(part(s.box(-54.4, 66.6, 208.6, 249.6), 0, 16.0, 7.0, 'gabled'))
    # L'Atelier de la Formation: a small hipped block on the park's west side.
    p.append(part(s.box(-83.8, -62.5, 62.9, 87.1), 0, 12.0, 4.0, 'hipped'))

    o = [en(PODIUM), en(DRUM),
         s.box(-53.4, 67.7, 63.0, 87.8),
         s.box(-2.2, 67.4, 119.1, 177.8),
         s.box(-54.4, 66.6, 208.6, 249.6),
         s.box(-83.8, -62.5, 62.9, 87.1)]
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
