"""Sisimiut Museum (Sisimiut Katersugaasiviat), Jukkorsuup Aqqutaa, Sisimiut: the timber houses of the old colony of
Holsteinsborg round a small green above the harbour. Drawn here are the four nearest the pin: the blue Bethel church
of 1775 with its belfry over the west door, the two-storey Gammelhuset (Kommandørboligen) with its low wing, the
Missionærbygning under a half-hipped shingle roof, and the small red Tørvehus.

Sources: OpenStreetMap's outlines and names (ways 180986127, 181845579, 181836461, 181845576, inside the area mapped
as the museum, way 181845586); Alamy's captioned photographs GDR8J4 and GDR8HX (the museum buildings and the church
seen from the hill to the north-east), 2JKMCDT and 2RD36FF (the church's west front) and the view of Gammelhuset
through the whalebone arch. No aerial view was to be had (Esri shows none here).
Measured: the plans (OpenStreetMap). No height is published.
Estimated from the photographs, taking doors as 2.1 m: church walls 3.2 m, ridge 7.7 m, belfry 9.6 m, its cap 11 m;
Gammelhuset eaves 5 m (two storeys), ridge 8.8 m; the two single-storey houses 2.3 to 2.8 m to the eaves.
The old shop, the manager's house and the assistant's house to the south-west are part of the museum too, but no
photograph seen shows them by name, so they are left as mapped.
`along` runs north and `out` east.
"""


def draw(h):
    s = h.site(0)
    part = h.part
    church = [(3.0, -23.4), (1.4, -35.5), (8.9, -36.5), (10.6, -24.4)]
    old = [(-13.9, -1.4), (-9.8, -8.1), (1.0, -1.1), (-2.8, 5.3)]
    wing = [(-4.7, -5.0), (-1.6, -10.2), (2.2, -7.9), (-0.9, -2.7)]
    mission = [(8.7, -3.0), (7.7, 4.7), (17.7, 6.0), (18.7, -1.7)]
    peat = [(-25.3, 5.4), (-22.0, -0.1), (-17.2, 2.8), (-20.5, 8.2)]
    p = [part(s.ring(church), 0, 7.7, 4.5, 'gabled'),
         part(s.ring([(4.3, -34.8), (6.1, -35.0), (6.3, -33.2), (4.5, -33.0)]), 6.4, 9.6),        # the belfry on the ridge
         part(s.ring([(4.1, -35.0), (6.3, -35.2), (6.5, -33.0), (4.3, -32.8)]), 9.6, 11.0, 1.4, 'pyramidal'),
         part(s.ring(old), 0, 8.8, 3.8, 'half-hipped'),
         part(s.ring(wing), 0, 4.6, 1.8, 'gabled'),
         part(s.ring(mission), 0, 6.6, 3.8, 'half-hipped'),
         part(s.ring(peat), 0, 4.6, 2.3, 'gabled')]
    gammel = [(-13.9, -1.4), (-9.8, -8.1), (-4.7, -5.0), (-1.6, -10.2), (2.2, -7.9), (-1.2, -2.4), (1.0, -1.1), (-2.8, 5.3)]
    mark = ['.....#.....',
            '....###....',
            '....#.#....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [s.ring(church), s.ring(gammel), s.ring(mission), s.ring(peat)], 'p': p, 'v': 100, 'g': mark}
