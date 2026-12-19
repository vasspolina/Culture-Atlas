"""Deichtorhallen Hamburg, Deichtorstraße 1-2: the two former market halls of 1911-1914, iron and glass behind brick
end walls, made exhibition halls in 1989 (north hall, Halle für aktuelle Kunst) and the Haus der Photographie (south
hall, converted 2004-2005 by Jan Störmer; closed for renovation, its programme meanwhile in the temporary PHOXXI
pavilion, which is not drawn).

Sources: the German Wikipedia article (a three-nave long hall of 3,800 m² to the north; a central-plan hall with a
lantern of 1,800 m² to the south: the only published figures) and Wikimedia Commons photographs: "DTH_Nordhalle.jpg"
(the north hall's south gable, a broken arch of glass between brick shoulders), "DTH_Suedhalle.jpg" and
"Projekt_Heißluftballon_-_Highflyer_-IMG-1402.jpg" (the south hall from the north-west and from above: two crossed
naves with glazed gables, low hipped corner blocks, a timber lantern with a pyramid roof at the crossing) and
"DeichtorhallenHamburgAusstellungshallen.jpg" (both halls from above). Footprints are OpenStreetMap's (ways 23191265
and 23191264 and their building parts 800391419-800391432), which match the photographs; the positions here are its
corners in metres east and north of the pin. Heights are estimates: OpenStreetMap's 20 m for the north hall's nave
and 17 m for the south hall's naves, checked against the photographs (the north gable's shoulders at about a third of
its height, the side aisles about as high as the shoulders); the lantern (to about 25 m) is read from the photographs.

The north hall's nave runs about 5 degrees east of north; the south hall's long nave runs at bearing 116 and its
short nave at 26, crossing about 110 m south-west of the pin. `along`/`out` in the south hall's frame run with its
long nave and square to it, from the crossing.
"""


def draw(h):
    lat, lon = h.pin
    n = h.site(90)                    # along = metres east of the pin, out = metres south
    def ring(pts):
        r = [n.at(e, -nn) for e, nn in pts]
        return r + [r[0]]
    part = h.part
    p = []

    # North hall (Halle für aktuelle Kunst): a long three-nave hall.
    north = [(-30.2, -37.4), (-19.8, -38.3), (-8.4, -39.3), (-3.0, -39.8), (22.9, -42.0), (23.9, -31.5), (24.9, -19.6),
             (27.8, 14.1), (28.8, 25.9), (30.2, 41.2), (20.0, 42.0), (-12.5, 44.7), (-22.8, 45.6), (-24.1, 30.4),
             (-25.2, 18.6), (-28.2, -15.0), (-29.2, -26.9)]
    # The side aisles, under one low slope.
    p.append(part(ring(north), 0, 9.0, 2.5, 'hipped'))
    # The cross aisles near each end, a little higher, gabled across the hall.
    p.append(part(ring([(-29.2, -26.9), (-28.2, -15.0), (24.9, -19.6), (23.9, -31.5)]), 0, 12.0, 4.0, 'gabled'))
    p.append(part(ring([(-25.2, 18.6), (-24.1, 30.4), (28.8, 25.9), (27.8, 14.1)]), 0, 12.0, 4.0, 'gabled'))
    # The clerestory strips either side of the nave.
    p.append(part(ring([(-9.9, 44.5), (-17.1, -38.5), (-19.8, -38.3), (-12.5, 44.7)]), 0, 11.0))
    p.append(part(ring([(17.4, 42.2), (20.0, 42.0), (12.8, -41.0), (10.2, -40.8)]), 0, 11.0))
    # The nave, its gable ends glazed in a broken arch, to about 20 m.
    nave = ring([(10.2, -40.8), (-17.1, -38.5), (-9.9, 44.5), (17.4, 42.2)])
    p.append(part(nave, 0, 20.0, 9.0, 'gabled'))

    # South hall (Haus der Photographie): two crossed naves, four low corner blocks, a lantern at the crossing.
    c = n.at(-37.3, 103.1)
    s = h.site(116, c[1], c[0])
    def local(pts):
        return [s.of(n.at(e, -nn)) for e, nn in pts]
    long_nave = local([(-62.9, -103.3), (-52.7, -82.7), (-11.8, -102.9), (-22.0, -123.5)])
    short_nave = local([(-50.3, -114.2), (-36.3, -86.1), (-24.3, -92.1), (-38.3, -120.1)])
    hall = local([(-46.6, -69.9), (-69.2, -115.9), (-28.0, -136.6), (-10.0, -99.8)])
    la = (min(a for a, o in long_nave), max(a for a, o in long_nave))
    lo = (min(o for a, o in long_nave), max(o for a, o in long_nave))
    sa = (min(a for a, o in short_nave), max(a for a, o in short_nave))
    so = (min(o for a, o in short_nave), max(o for a, o in short_nave))
    ha = (min(a for a, o in hall), max(a for a, o in hall))
    ho = (min(o for a, o in hall), max(o for a, o in hall))
    # The corner blocks: brick, eaves at about 6 m, hipped.
    for a0, a1 in ((ha[0], sa[0]), (sa[1], ha[1])):
        for o0, o1 in ((ho[0], lo[0]), (lo[1], ho[1])):
            p.append(part(s.box(a0, a1, o0, o1), 0, 11.0, 5.0, 'hipped'))
    # The long nave, wall to wall, its glazed gables to north-west and south-east.
    p.append(part(s.box(ha[0], ha[1], lo[0], lo[1]), 0, 17.0, 7.0, 'gabled'))
    # The short nave, across it, to the same ridge, its glazed gables to north-east and south-west.
    p.append(part(s.box(sa[0], sa[1], ho[0], ho[1]), 0, 17.0, 7.0, 'gabled'))
    # The lantern at the crossing: a timber box with windows and a pyramid roof.
    p.append(part(s.box(-3.8, 3.8, -3.8, 3.8), 14.0, 21.5))
    p.append(part(s.box(-4.6, 4.6, -4.6, 4.6), 21.5, 25.5, 4.0, 'pyramidal'))
    # The low entrance annex at the east corner.
    p.append(part(ring([(-10.7, -99.5), (-6.0, -90.3), (2.0, -94.4), (-2.7, -103.5)]), 0, 7.0, 2.0, 'pyramidal'))

    south = ring([(-46.6, -69.9), (-69.2, -115.9), (-28.0, -136.6), (-10.0, -99.8), (-2.7, -103.5), (2.0, -94.4)])
    # The mark: the north hall's gable, a broken arch of glass between brick shoulders.
    mark = ['.....#.....',
            '....###....',
            '...##.##...',
            '..##...##..',
            '.##.....##.',
            '##.......##',
            '##.......##',
            '###.###.###',
            '###########']
    # Seen from the south-west, across the forecourt: the south hall in front, the north hall's gable behind it.
    return {'o': [ring(north), south], 'p': p, 'v': 30, 'g': mark}
