"""Montreal Museum of Fine Arts, rue Sherbrooke Ouest (Hornstein Pavilion, Edward and W. S. Maxwell, 1912; Stewart
Pavilion, Fred Lebensold, 1976; Jean-Noel Desmarais Pavilion, Moshe Safdie, 1991; Bourgie Pavilion, the Erskine and
American Church of 1894 with its 2011 addition; Hornstein Pavilion for Peace, Atelier TAG and Jodoin Lamarre Pratte, 2016).

The museum is a campus on both sides of Sherbrooke Street at the foot of Avenue du Musee. OpenStreetMap outlines every
pavilion (the "Montreal Museum of Fine Arts" site relation and its neighbour, the Pavilion for Peace) but gives no
heights. The outlines are kept as mapped (fetched from the OpenStreetMap API, December 2026) and stood up from
photographs on Wikimedia Commons: the Hornstein facade seen square from Sherbrooke ("1379 rue Sherbrooke Ouest -
2025-07-20.jpg"), the Desmarais entrance and its Crescent Street side, the Bourgie church from the Desmarais steps, the
Pavilion for Peace on Bishop Street, and an aerial view from Mount Royal down Avenue du Musee ("Pavillon Jean-Noel
Desmarais 01.jpg"), which shows the roofs: the Hornstein's copper skylights, the three glass hips behind the Desmarais's
kept brick facade of the New Sherbrooke apartments (1905), the white marble cube over the Desmarais entrance and the
Bourgie bell tower. No heights are published; all are estimated from storeys and from the photographs: the Hornstein
front about 18 m (its width, 40 m, is the mapped one), the Desmarais cube 23 m, the brick facade 18 m, the Bourgie
tower 34 m to its parapet, the Pavilion for Peace about 27 m in its glass box.

`along` runs with Sherbrooke (bearing 34 here, Montreal's street "east") from Bishop Street toward Crescent; `out` runs
square to it, south-east, down the hill. Sherbrooke's middle is at out = -17: the Hornstein, Stewart and Bourgie pavilions stand north of it
(out < -36), the Desmarais and the buildings behind it south (out > -3). Avenue du Musee meets Sherbrooke at along = 1.
"""

# The pavilions as OpenStreetMap outlines them ([lon, lat]; ways 47175652, 107102804, 104104907, 20210130, 21347837,
# 374066805).
OUTLINE = {
    'hornstein': [[-73.580355, 45.49863], [-73.58035, 45.498635], [-73.580283, 45.498705], [-73.580482, 45.498799], [-73.580365, 45.498921], [-73.580461, 45.498966], [-73.58045, 45.498977], [-73.580537, 45.499018], [-73.580452, 45.499107], [-73.580401, 45.499082], [-73.579857, 45.498827], [-73.579994, 45.498683], [-73.580141, 45.498529], [-73.580355, 45.49863]],
    'stewart': [[-73.580537, 45.499018], [-73.580622, 45.49906], [-73.580692, 45.499093], [-73.580675, 45.499111], [-73.580699, 45.499123], [-73.580621, 45.499203], [-73.580805, 45.499291], [-73.580954, 45.499136], [-73.580925, 45.499122], [-73.580944, 45.499102], [-73.580971, 45.499115], [-73.58108, 45.499003], [-73.580771, 45.498856], [-73.580784, 45.498843], [-73.58035, 45.498635], [-73.580283, 45.498705], [-73.580482, 45.498799], [-73.580365, 45.498921], [-73.580461, 45.498966], [-73.58045, 45.498977], [-73.580537, 45.499018]],
    'bourgie': [[-73.579468, 45.499195], [-73.579728, 45.499321], [-73.579711, 45.499338], [-73.579949, 45.499453], [-73.580189, 45.499208], [-73.579684, 45.498965], [-73.579639, 45.49901], [-73.579625, 45.499003], [-73.579597, 45.499008], [-73.579583, 45.499023], [-73.579587, 45.499042], [-73.579626, 45.49906], [-73.579593, 45.499094], [-73.579531, 45.499157], [-73.579513, 45.499149], [-73.579468, 45.499195]],
    'desmarais': [[-73.579286, 45.498216], [-73.579318, 45.498231], [-73.579337, 45.498241], [-73.579428, 45.498144], [-73.579559, 45.498206], [-73.579798, 45.498319], [-73.579514, 45.498609], [-73.579491, 45.498629], [-73.579479, 45.498653], [-73.579414, 45.498714], [-73.579308, 45.498825], [-73.579241, 45.498792], [-73.578942, 45.49865], [-73.579053, 45.498534], [-73.579037, 45.498526], [-73.578999, 45.49851], [-73.579053, 45.498458], [-73.579286, 45.498216]],
    'desmarais_back': [[-73.578899, 45.497927], [-73.578992, 45.497969], [-73.579032, 45.49799], [-73.57917, 45.498055], [-73.579358, 45.498145], [-73.579286, 45.498216], [-73.579053, 45.498458], [-73.579013, 45.49844], [-73.578683, 45.498282], [-73.578777, 45.498183], [-73.578691, 45.498142], [-73.578762, 45.49807], [-73.578839, 45.49799], [-73.578868, 45.497961], [-73.578899, 45.497927]],
    'pavilion_for_peace': [[-73.578878, 45.497916], [-73.578857, 45.497902], [-73.578675, 45.497787], [-73.578662, 45.4978], [-73.578617, 45.497776], [-73.578604, 45.49779], [-73.578502, 45.497894], [-73.578399, 45.497998], [-73.578649, 45.49812], [-73.578691, 45.498142], [-73.578762, 45.49807], [-73.578839, 45.49799], [-73.578868, 45.497961], [-73.578846, 45.497949], [-73.578878, 45.497916]],
}


def draw(h):
    s = h.site(34.4, 45.4987, -73.57938)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # --- Hornstein Pavilion (1912): the marble front on Sherbrooke, its four Ionic columns in antis, the steps.
    box(-49.3, -9.3, -58.4, -38.4, 0, 18.0)
    box(-36.0, -22.6, -38.4, -33.0, 0, 2.4)                    # the steps up to the portico
    box(-34.5, -24.0, -40.0, -38.4, 2.4, 13.5)                 # the portico's columns (in antis)
    box(-46.0, -12.5, -55.0, -42.0, 18.0, 20.0, 2.0, 'hipped') # the copper roof over the front galleries
    # Its back galleries under long copper and glass skylights, to Avenue du Musee.
    box(-39.4, -9.6, -94.5, -58.4, 0, 14.0)
    for a0, a1 in ((-37.0, -27.0), (-24.0, -12.0)):
        box(a0, a1, -90.0, -61.0, 14.0, 17.0, 3.0, 'gabled')
    # --- Stewart Pavilion (1976): the concrete wing behind, along Avenue du Musee and on round to the back.
    box(-48.8, -39.4, -99.4, -58.4, 0, 14.0)
    box(-47.1, -8.5, -128.9, -94.5, 0, 15.0)
    # --- Bourgie Pavilion: the Erskine and American Church (1894), its gable to Sherbrooke, the bell tower on the
    # corner of Avenue du Musee, a lower hipped tower on the east corner; behind it the 2011 galleries.
    box(19.0, 35.0, -62.0, -36.5, 0, 22.0, 8.0, 'gabled')
    box(11.0, 19.5, -45.0, -36.2, 0, 34.0)
    for a, o in ((12.2, -37.4), (18.3, -37.4), (12.2, -43.8), (18.3, -43.8)):
        p.append(part(s.circle(a, o, 1.0, 8), 34.0, 38.5, 4.5, 'cone'))
    box(11.0, 19.0, -62.0, -45.0, 0, 15.0)
    box(35.0, 41.7, -43.5, -36.8, 0, 16.0)
    box(35.0, 41.7, -43.5, -36.8, 16.0, 22.5, 6.5, 'pyramidal')
    box(35.0, 41.7, -61.4, -43.5, 0, 14.0)
    box(11.0, 44.1, -84.1, -62.0, 0, 16.0)
    box(16.0, 38.0, -80.0, -64.0, 16.0, 20.5, 4.5, 'pyramidal')   # the glass pyramid
    # --- Desmarais Pavilion (1991): the kept brick facade of the New Sherbrooke on the street, the galleries behind
    # it under three glass hips, the white marble entrance block with its cube, the granite wing on Crescent Street.
    box(-53.3, -10.0, -2.9, 8.0, 0, 18.0)
    box(-53.3, -1.0, 8.0, 31.8, 0, 20.0)
    box(-40.3, -1.0, 31.8, 36.4, 0, 20.0)
    for a0, a1 in ((-51.0, -40.0), (-38.0, -27.0), (-25.0, -14.0)):
        box(a0, a1, 12.0, 28.0, 20.0, 23.5, 3.5, 'hipped')
    box(-10.0, 14.6, -3.2, 6.0, 0, 17.0)
    box(-10.0, 14.6, 6.0, 20.0, 0, 23.0)
    box(-1.0, 14.6, 20.0, 31.4, 0, 21.0)
    for a0, a1 in ((-0.5, 6.5), (7.0, 14.0)):
        box(a0, a1, 21.0, 30.5, 21.0, 23.5, 2.5, 'hipped')
    # The red-brick galleries behind, toward Bishop Street, with their saw-tooth of glazed gables.
    box(-50.0, -7.7, 36.4, 79.5, 0, 15.0)
    for i in range(6):
        o0 = 37.5 + i * 7.0
        box(-49.0, -9.0, o0, o0 + 6.5, 15.0, 18.0, 3.0, 'gabled')
    # --- Hornstein Pavilion for Peace (2016): a glass base on Bishop Street under a glass box of four storeys.
    box(-52.0, -21.1, 79.5, 107.2, 0, 9.0)
    box(-53.5, -24.0, 81.0, 107.2, 9.0, 27.0)
    box(-24.0, -21.1, 81.0, 107.2, 0, 29.0)

    o = list(OUTLINE.values())
    # Its mark: the Hornstein front, four columns between the two marble wings, on its steps.
    mark = ['###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '.#########.',
            '###########']
    # Seen from the Crescent Street end, looking down Sherbrooke to the west-south-west: the Desmarais corner on the
    # left, the Bourgie tower on the right, the Hornstein front beyond it.
    return {'o': o, 'p': p, 'v': 240, 'g': mark}
