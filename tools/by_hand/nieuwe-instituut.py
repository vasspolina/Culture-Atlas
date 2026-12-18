"""Nieuwe Instituut, Rotterdam (former Netherlands Architecture Institute; Jo Coenen, competition 1988, opened 1993).

OpenStreetMap maps the building as two BAG outlines with no heights: the main block (way 54078248, start 1993: the
glass study and office block, its concrete plinth, the auditorium wedge and the brick exhibition hall) and the long
curved archive wing beside Rochussenstraat (way 255340902, start 1993), joined by a small 2014 glass link (way
510270882). Both outlines match an aerial photograph (Esri World Imagery) and are kept here as the ground outline;
the parts are laid out from them. The pin stands on the glass block.

Sources: about twenty photographs on Wikimedia Commons (Category:Het Nieuwe Instituut and Netherlands Architecture
Institute): the glass block and its steel pergola on slender columns seen across the pond from Museumpark (south and
south-east), the brick exhibition hall with its NIEUW lettering beside it, the block seen from Rochussenstraat over the
archive wing, and the archive wing seen along its length from the north-east, its park-side wall leaning out over a
row of columns. No published heights or plan dimensions were found; plan sizes come from the mapped outlines and the
aerial view, and every height is an estimate from the photographs: plinth 7 m, glass block raised from 8 to 27 m
(five glazed floors over the plinth), pergola about 33 m on fourteen columns, exhibition hall 15 m, archive wing 12 m.
The pergola is an open steel grid; it is drawn as three long beams and eight cross beams.

`along` runs east-north-east (bearing 69) along the hall's long south facade; `out` runs south-south-east, toward the
pond and Museumpark. The glass block's long side runs with `out`, from out = -22 (the archive end) to out = 18.
"""


def draw(h):
    s = h.site(69)
    part = h.part
    main = s.ring([(51.3, 11.6), (16.4, 11.6), (16.4, 10.0), (9.7, 13.4), (12.7, 19.6), (8.5, 21.7), (8.4, 26.3),
                   (4.0, 28.5), (4.0, 16.3), (-0.6, 18.6), (-0.6, 20.4), (-5.4, 20.7), (-16.0, 0.1), (-20.4, -8.7),
                   (-18.3, -9.7), (-5.1, -16.3), (-1.3, -8.6), (-1.2, -21.9), (9.9, -21.9), (9.9, -11.5),
                   (11.4, -11.5), (11.4, -20.6), (15.3, -20.6), (15.3, -15.8), (16.4, -15.8), (16.5, -21.1),
                   (52.9, -21.1), (52.9, 11.5)])
    # The archive wing: its north-west edge (on Rochussenstraat) and its south-east edge, from the north-east end
    # to the pointed south-west end, the "bow".
    nw = [(97.2, -74.0), (83.4, -70.1), (75.4, -67.8), (59.0, -62.5), (34.5, -53.9), (10.0, -44.3), (2.1, -40.9),
          (-5.5, -37.6), (-13.3, -34.1), (-21.5, -30.2), (-29.3, -26.4), (-37.0, -22.5), (-44.3, -18.7),
          (-52.3, -14.4), (-59.9, -10.2), (-76.7, -0.7), (-92.1, 8.8)]
    se = [(91.5, -61.6), (86.3, -59.5), (71.9, -55.2), (58.1, -50.6), (46.3, -46.6), (22.4, -37.6), (8.8, -31.6),
          (2.0, -28.7), (-2.5, -26.7), (-16.5, -20.5), (-46.8, -5.1), (-68.9, 7.6), (-73.2, 8.7), (-82.2, 8.7)]
    archive = s.ring(nw + list(reversed(se)))
    link = s.box(3.4, 5.3, -30.1, -21.9)
    outline = [main, archive, link]
    p = []
    # The plinth under the block (concrete, glass and glass brick), with the auditorium wedge to the west.
    p.append(part(main, 0, 7.0))
    # The brick exhibition hall, a closed box on a glazed ground floor.
    p.append(part(s.box(16.4, 52.9, -21.1, 11.6), 0, 15.0))
    # The glass study and office block, raised above the plinth, and its stair and service core at the archive end.
    p.append(part(s.box(-4.0, 12.0, -22.0, 18.0), 7.0, 27.0))
    p.append(part(s.box(-1.2, 9.9, -24.0, -21.9), 0, 27.0))
    # The steel pergola over the block on fourteen columns standing clear of its long sides.
    for a in (-7.0, 15.0):
        for o in (-22.0, -14.0, -6.0, 2.0, 10.0, 18.0, 26.0):
            p.append(part(s.box(a - 0.5, a + 0.5, o - 0.5, o + 0.5), 0, 32.0))
    for a in (-7.0, 4.0, 15.0):
        p.append(part(s.box(a - 0.6, a + 0.6, -27.0, 31.0), 32.0, 33.5))
    for o in (-27.0, -18.0, -10.0, -2.0, 6.0, 14.0, 22.0, 31.0):
        p.append(part(s.box(-9.0, 17.0, o - 0.4, o + 0.4), 32.0, 33.5))
    # The archive wing: a row of columns carries a wall that leans out over the park side, so the ground floor is
    # narrower than the top. Drawn in three bands, each reaching further toward the south-east edge.
    def band(f):
        inner = []
        for (a0, o0) in se:
            # the nearest point of the north-west edge, then a point a fraction f of the way across
            a1, o1 = min(nw, key=lambda q: (q[0] - a0) ** 2 + (q[1] - o0) ** 2)
            inner.append((a1 + (a0 - a1) * f, o1 + (o0 - o1) * f))
        return s.ring(nw + list(reversed(inner)))
    p.append(part(band(0.6), 0, 5.0))
    p.append(part(band(0.85), 5.0, 8.5))
    p.append(part(archive, 8.5, 12.0))
    # The glass link between the archive and the main building (2014).
    p.append(part(link, 0, 10.0))
    # Its mark: the glass block under its pergola on columns, the brick hall to its right.
    mark = ['##########.',
            '.#..#..#...',
            '.#######...',
            '.#######...',
            '.#######...',
            '.#..#..####',
            '.#..#..####',
            '###########']
    # Seen from Museumpark across the pond, looking north-north-west at the block's end and the hall's long facade.
    return {'o': outline, 'p': p, 'v': 330, 'g': mark}
