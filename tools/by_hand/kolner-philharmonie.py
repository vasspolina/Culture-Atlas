"""Kölner Philharmonie and Museum Ludwig, Bischofsgartenstraße 1 / Heinrich-Böll-Platz, Cologne (Busmann + Haberer,
competition won in the early 1980s, opened in September 1986).

The concert hall and the museum are one building, between the choir of the cathedral and the Rhine, south of the
railway to the Hohenzollern Bridge. The museum sits above ground under rows of zinc-clad shed roofs: their ridges run
east to west, every 5.4 m (half of the building's 10.80 m grid), and each has a steep, glazed north face and a curved
back that falls to the south, so seen end-on from the plaza, the cathedral or the Rhine they make the wave-shaped
skyline the building is known for. The concert hall, an amphitheatre for about 2,000 people, lies underground beneath
the Heinrich-Böll-Platz, the plaza north-east of the museum, and under the south-east part of the building that holds
its foyer. It has no volume above the plaza, so the drawing is the whole complex above ground: the museum and the shed
roofs over the hall's foyer. The record museum-ludwig is the same building and reuses this file.

Sources: OpenStreetMap way 10154135 (the complex, building=public, no name or heights), whose outline agrees with Esri
World Imagery and is kept as the outline. The shed rows were laid out from that imagery: their west ends make the
saw-tooth steps of the mapped west front at 5.4 m spacing, and the bright strips of the roofs run at the same spacing.
Wikipedia (de) "Kölner Philharmonie" and "Museum Ludwig" and the museum's architecture page give the hall's place under
the plaza, the 2,000 places, the 10.80 m grid, the 260,000 m³ volume and the three exhibition floors. Wikimedia Commons
photographs: "Museum Ludwig 001.jpg" (the roofs from the cathedral tower, looking east), "Museum Ludwig 002.jpg" (the
shed gables on the plaza at night, looking west), "Heinrich-Böll-Platz, Ma'alot, Museum Ludwig im Morgenlicht" (the
plaza front), "Museum Ludwig Köln - Südansicht.jpg" (the south entrance) and "Köln Panorama.jpg" (the east end from
across the Rhine).

Heights are not published; all were estimated from the photographs, scaled by storey heights and by people. They are
measured from the level of the Domplatte and the plaza. The main block reaches about 20 m at the crests (eaves
16.5 m), the shed rows of the north-west wing along the path to the bridge 18.5 m (the inner two) and 15.5 m (the outer
two), the east part over the hall's foyer 17 m, the low sheds at the west end 11 m and the shed south of the roof
terrace 12 m; the roof terrace over the auditorium, facing the cathedral, is flat at 9 m. The ground falls about 8 m
from the plaza to the Rheingarten (the 50-step stair east of the building), so the east wing, which stands over that
fall, is given 15 m and 13 m, a middle value between what it shows to the plaza and to the river. Each shed is drawn as
a one-way (skillion) roof, high on the north edge, falling south over its 5.4 m.

Frame: `along` runs east (bearing 88.5, square to the mapped walls) from the pin of the Kölner Philharmonie; `out`
runs south. The west front faces the cathedral at along = -98, the east end faces the Rhine at along = 65.6, the
north-west wing's edge along the path is at out = -56 and the south front on Bischofsgartenstraße at out = 18.8. The
Heinrich-Böll-Platz lies at along = -20 to 33, out = -60 to -24. The pin stands on the building, in the main block over
the hall's foyer.
"""

BEARING = 88.5
STEP = 5.4

# OpenStreetMap way 10154135, in metres (along, out) from the pin.
OUTLINE = [(-23.1, -32.5), (-23.0, -35.1), (-22.2, -35.1), (-22.2, -43.3), (-32.0, -43.4), (-32.0, -46.0),
           (-31.2, -46.0), (-31.1, -54.2), (-40.0, -54.2), (-40.1, -56.1), (-58.1, -56.2), (-58.1, -54.3),
           (-67.1, -54.5), (-67.1, -50.9), (-79.7, -51.0), (-79.6, -49.2), (-83.2, -49.2), (-83.2, -45.7),
           (-92.2, -45.7), (-92.2, -43.8), (-95.8, -43.9), (-95.9, -35.7), (-94.1, -35.7), (-94.1, -31.4),
           (-98.1, -31.4), (-98.1, -29.7), (-99.3, -29.7), (-99.3, -26.7), (-98.2, -26.7), (-98.2, -24.3),
           (-99.3, -24.3), (-99.3, -21.3), (-98.2, -21.3), (-98.2, -18.9), (-99.3, -18.9), (-99.3, -15.9),
           (-98.2, -15.9), (-98.2, -13.5), (-99.4, -13.5), (-99.4, -10.5), (-98.3, -10.5), (-98.3, -8.7),
           (-97.0, -8.7), (-97.1, -1.5), (-62.0, -1.1), (-62.0, 2.2), (-59.0, 2.2), (-59.1, 4.8), (-46.8, 4.7),
           (-46.9, 18.7), (27.7, 18.8), (27.8, 16.2), (47.5, 16.2), (47.5, 13.8), (61.9, 13.8), (61.9, 3.2),
           (65.6, 3.3), (65.6, -4.8), (49.5, -5.0), (49.5, -7.7), (45.8, -7.7), (45.8, -9.2), (27.9, -9.3),
           (27.9, -12.5), (6.4, -12.6), (6.4, -14.5), (6.5, -16.1), (2.9, -16.1), (2.9, -17.7), (-12.9, -17.7),
           (-12.9, -24.4), (-11.6, -24.4), (-11.5, -32.4)]

# Crest and eave heights of each kind of shed row.
NW_OUTER = (15.5, 12.5)
NW_INNER = (18.5, 15.5)
MAIN = (20.0, 16.5)
EAST_PART = (17.0, 14.0)
WEST_END = (11.0, 8.5)
WEST_SOUTH = (12.0, 9.5)
WEST_NORTH = (14.0, 11.0)
WING = (15.0, 12.0)
WING_END = (13.0, 10.0)
TERRACE = 9.0


def row(k):
    """The out range of shed row k; row 0 is the one whose west end steps out at out = -29.7."""
    return (-29.7 + STEP * k, -29.7 + STEP * (k + 1))


# Shed rows: (row, along from, along to, kind), and where a row is cut short by the outline, its own out range.
SHEDS = [
    (-5, -67.1, -31.1, NW_OUTER, (-55.2, None)),
    (-4, -81.4, -31.4, NW_OUTER, None),
    (-3, -93.5, -22.2, NW_INNER, None),
    (-2, -95.9, -22.2, NW_INNER, None),
    (-1, -95.0, -62.0, WEST_NORTH, None),
    (-1, -62.0, -22.2, NW_INNER, None),
    (-1, -22.2, -11.5, MAIN, (-32.4, None)),
    (0, -98.7, -88.0, WEST_END, None),
    (0, -62.0, -11.5, MAIN, None),
    (1, -98.7, -88.0, WEST_END, None),
    (1, -62.0, -12.9, MAIN, None),
    (2, -98.7, -88.0, WEST_END, None),
    (2, -62.0, 2.9, MAIN, (-17.7, None)),
    (2, -62.0, -12.9, MAIN, (None, -17.7)),
    (3, -98.8, -88.0, WEST_END, None),
    (3, -62.0, 6.4, MAIN, None),
    (3, 6.4, 27.9, EAST_PART, (-12.5, None)),
    (4, -97.0, -62.0, WEST_SOUTH, (None, -1.3)),
    (4, -62.0, 6.4, MAIN, None),
    (4, 6.4, 27.9, EAST_PART, None),
    (4, 27.9, 49.5, WING, (-9.2, None)),
    (4, 49.5, 65.6, WING_END, (-4.9, None)),
    (5, -62.0, 6.4, MAIN, None),
    (5, 6.4, 27.9, EAST_PART, None),
    (5, 27.9, 49.5, WING, None),
    (5, 49.5, 65.6, WING_END, None),
    (6, -59.0, -46.8, MAIN, (None, 4.75)),
    (6, -46.8, 6.4, MAIN, None),
    (6, 6.4, 27.9, EAST_PART, None),
    (6, 27.9, 47.5, WING, None),
    (6, 47.5, 61.9, WING_END, None),
    (7, -46.8, 6.4, MAIN, None),
    (7, 6.4, 27.9, EAST_PART, None),
    (7, 27.9, 47.5, WING, None),
    (7, 47.5, 61.9, WING_END, (None, 13.8)),
    (8, -46.8, 6.4, MAIN, (None, 18.75)),
    (8, 6.4, 27.8, EAST_PART, (None, 18.8)),
    (8, 27.8, 47.5, WING, (None, 16.2)),
]

# The roof terrace over the auditorium, facing the cathedral, between the west-end sheds and the main block.
TERRACES = [(-88.0, -62.0, -29.7, -8.1)]


def draw(h):
    s = h.site(BEARING)
    falls = round((BEARING + 90) % 360)     # the curved backs of the sheds fall to the south
    p = []
    for k, a0, a1, (crest, eave), cut in SHEDS:
        o0, o1 = row(k)
        if cut:
            o0 = cut[0] if cut[0] is not None else o0
            o1 = cut[1] if cut[1] is not None else o1
        p.append([[s.box(a0, a1, o0, o1)], 0, crest, round(crest - eave, 2), 'skillion', falls, 0])
    for a0, a1, o0, o1 in TERRACES:
        p.append(h.part(s.box(a0, a1, o0, o1), 0, TERRACE))
    # Its mark: the shed gables end-on, as from the Rhine or the plaza, stepping down to the east wing.
    mark = ['....#..#..#',
            '...##.##.##',
            '..#########',
            '.##########',
            '###########',
            '###########']
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 250, 'g': mark}
