"""National Museum of Finland (Kansallismuseo), Mannerheimintie 34, Helsinki (Gesellius, Lindgren and Saarinen,
competition 1902, built 1905 to 1910, opened 1916; national romantic, granite and render, tower restored 2017).

OpenStreetMap outlines the building well (relation 6635, "Kansallismuseo", 4 levels, roof:shape many) with its two
light courts, and maps the tower as a building:part 58 m high (way 481877111) on the street front; there is no
tools/by_hand/mapped file, so the outline is copied from assets/buildings/<id>.json
and kept as it is. The volumes are
set on it from photographs: a night drone view from the south-east over Mannerheimintie (Commons, "Kansallismuseo
2021-01-11"), two 1920s views from the north and the west (Helsinki City Museum, on Commons), a street view of the
north block with its dormers, round stair turret and the tower behind ("Suomen kansallismuseo 2017-03-28"), and Esri
World Imagery from above (the south block was under renovation tents when it was taken). The underground "Atlas"
extension by JKMM, under construction until 2027, has nothing above ground here and is not drawn.

Published: the tower is 58 m (Finnish Wikipedia, and the OpenStreetMap part); the plan is the mapped outline, about
80 m along Mannerheimintie by 67 m deep. Estimated from the photographs, with the tower as the scale: the tower shaft
to 36 m, its copper hood to 40.5 m, the brick belfry to 46.5 m and the spire above; the north block's eaves 15 m and
ridge 24 m; the church-like south hall with its gable to the street, eaves 14 m and ridge 27 m; the cross range 14 m
and 24 m; the round south-west tower 16 m with a dome and lantern to 25 m; the round stair turret on the street front
16 m with its copper cap to 22 m; wing depths read off the aerial view.

`along` runs north-north-west with the Mannerheimintie front (bearing 333.7), from the pin; `out` runs east-north-east,
towards the street. The street front of the north block is out = 15.7, the entrance pavilion out = 19.7, the south
hall's gable out = 2.4; the south end is along = -34, the north end along = 42.3.
"""
# The mapped outline (relation 6635) with its two court holes, as OpenStreetMap had it in December 2026.
OUTLINE = [[[24.931691,60.17537],[24.931764,60.175297],[24.931788,60.175296],[24.931809,60.175275],[24.931797,60.175264],[24.931977,60.175087],[24.932017,60.175089],[24.932039,60.175083],[24.932057,60.17507],[24.932059,60.175055],[24.932079,60.175061],[24.932199,60.174939],[24.932063,60.174906],[24.932078,60.174891],[24.931934,60.174856],[24.932084,60.174704],[24.931633,60.174597],[24.931613,60.174574],[24.931565,60.174556],[24.93151,60.174554],[24.931474,60.174561],[24.931445,60.174575],[24.931432,60.174586],[24.931425,60.174604],[24.931431,60.174621],[24.931363,60.174691],[24.931341,60.17469],[24.931328,60.174695],[24.931323,60.174711],[24.931338,60.174717],[24.931332,60.174721],[24.93128,60.174707],[24.931268,60.174718],[24.931111,60.17468],[24.931001,60.174791],[24.931152,60.174828],[24.931138,60.174842],[24.931432,60.174914],[24.931118,60.17523],[24.931495,60.175323],[24.931484,60.175333],[24.931644,60.175372],[24.931654,60.175362],[24.931691,60.17537]],[[24.931536,60.175038],[24.93157,60.175047],[24.931566,60.175057],[24.931589,60.175073],[24.931629,60.175073],[24.931644,60.175065],[24.931663,60.175069],[24.931533,60.175202],[24.931407,60.175171],[24.931536,60.175038]],[[24.931428,60.174746],[24.931485,60.174692],[24.931568,60.174713],[24.931587,60.174695],[24.93175,60.174737],[24.931673,60.17481],[24.931428,60.174746]]]


def draw(h):
    s = h.site(333.7)
    part = h.part
    p = []

    def hip(a0, a1, o0, o1, eave, ridge, shape='hipped', across=0):
        q = part(s.box(a0, a1, o0, o1), 0, ridge, ridge - eave, shape)
        q[6] = across
        p.append(q)

    # North block round its court, along the street, under steep hipped roofs with dormers.
    hip(3.0, 42.3, 4.0, 15.7, 15.0, 24.0)       # street wing
    hip(3.0, 42.3, -19.7, -8.4, 15.0, 24.0)     # west wing
    hip(29.3, 42.3, -8.4, 4.0, 15.0, 23.0)      # north wing
    hip(3.0, 12.9, -8.4, 4.0, 15.0, 23.0)       # south wing, by the court
    p.append(part(s.box(42.3, 43.6, 3.6, 13.5), 0, 6.0))   # north porch
    # Round stair turret between the north block and the entrance pavilion, with its copper cap and lantern.
    p.append(part(s.circle(4.6, 17.4, 2.4, 16), 0, 19.0, 3.0, 'dome'))
    p.append(part(s.circle(4.6, 17.4, 1.0, 12), 19.0, 22.0, 2.0, 'cone'))
    # Entrance pavilion on the street, its gable facing Mannerheimintie, and the low front before the tower.
    hip(-7.7, 3.1, 2.4, 19.7, 15.0, 24.0, 'gabled')
    p.append(part(s.box(-13.2, -7.7, 11.3, 19.6), 0, 12.0))
    # Cross range running back from the street to the apse-like west end.
    hip(-12.5, 3.1, -37.8, 2.4, 14.0, 24.0)
    hip(-12.4, 1.4, -47.1, -37.8, 10.0, 18.0)
    # South block: the church-like hall with its gable to the street, the ranges round the south court.
    hip(-33.9, -15.1, -12.7, 2.4, 14.0, 27.0, 'gabled', 1)
    hip(-33.9, -22.5, -34.0, -12.7, 13.0, 22.0)
    hip(-22.5, -12.5, -34.2, -28.0, 13.0, 21.0)
    p.append(part(s.box(-17.5, -13.7, -37.4, -34.0), 0, 10.0))
    # Round south-west corner tower with its copper dome and lantern.
    p.append(part(s.circle(-30.6, -30.6, 5.2, 24), 0, 21.0, 5.0, 'dome'))
    p.append(part(s.circle(-30.6, -30.6, 1.4, 12), 21.0, 25.0, 2.5, 'cone'))
    # The tower: granite shaft, copper hood, brick belfry, spire.
    p.append(part(s.box(-15.1, -7.7, 2.4, 11.3), 0, 36.0))
    p.append(part(s.box(-15.6, -7.2, 1.9, 11.8), 36.0, 40.5, 4.0, 'hipped'))
    p.append(part(s.box(-13.8, -9.0, 4.4, 9.3), 39.0, 46.5))
    p.append(part(s.box(-14.2, -8.6, 4.0, 9.7), 46.5, 58.0, 11.5, 'pyramidal'))

    mark = ['.....#.....',
            '.....#.....',
            '....###....',
            '....###....',
            '...#####...',
            '....###....',
            '.#..###..#.',
            '###.###.###',
            '###.###.###',
            '###########',
            '###########']
    return {'o': OUTLINE, 'p': p, 'v': 250, 'g': mark}
