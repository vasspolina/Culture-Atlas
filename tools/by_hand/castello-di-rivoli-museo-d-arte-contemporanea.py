"""Castello di Rivoli, Museo d'Arte Contemporanea, Piazzale Mafalda di Savoia, Rivoli (Turin). The castle as it stands
is Filippo Juvarra's unfinished rebuilding of the Savoy residence (from 1716), with the Manica Lunga, the 17th-century
gallery wing by Carlo and Amedeo di Castellamonte, to its south-west; Andrea Bruno restored both for the museum (castle
opened 1984, Manica Lunga from 1986) and added the steel and glass viewpoint at the top of the castle's bare west wall.

What stands here: the castle is a block 30 m wide that runs 66 m east-north-east from its raw brick west end (the wall
left where Juvarra's work stopped) to a cross range 62 m long on the east, the side towards Turin, with short steps
between the two on the north and south. The main block has a pitched roof whose ridge runs along it and ends in a tall
gable at the west end; the cross range has hipped roofs, and its two ends and the two steps show as four hips on the
aerial view. Between the castle's west wall and the end of the Manica Lunga lies the open atrium, closed on the north
and west by the brick arcades of Juvarra's unbuilt hall. The Manica Lunga is a long narrow wing under a pitched roof,
with a lower part along its south side (a green roof terrace on the aerial view) and a taller block at its east end.

Sources: OpenStreetMap ways 59175305 (Castello di Rivoli, wikidata Q19844), 59175313 (tagged Museo d'arte
contemporanea: the Manica Lunga), 240813320 and 240813319 (the arcades); Esri World Imagery and Bing aerial tiles at
zoom 19; photographs on Wikimedia Commons (Castellorivoli1.jpg, the west wall from the atrium; Castellorivoli2.jpg and
Castellorivoli5.jpg, the arcades; "Rivoli - castello di Rivoli - 2026-09-28 12-05-15 001.JPG" to "005", the north
side and west gable with the viewpoint and the atrium; "Piazzale Mafalda di Savoia @ Castello di Rivoli ..." and
"Rivoli - castello di Rivoli - 2026-09-28 12-09-52 001", the south front and the Manica Lunga from the square; the
"Glass viewpoint @ Castello di Rivoli ..." set). The footprints follow OpenStreetMap, which agrees with the Esri
view; the Bing view shows the roofs some 10 to 15 m east-north-east of it, leaning as an oblique view does, and was
used only for the shape of the roofs.

Published: the Manica Lunga, 147 m long and 6 m wide (the gallery, castellodirivoli.org); OpenStreetMap maps the
building as 139 m by 18 m and that is kept. Measured from the outlines: the castle 66 m by 62 m, the main block 30 m
wide, the cross range 16 m deep. Estimated from the photographs (storeys, people, the gable against the cornice):
the castle's eaves at 23 m above the square, the main ridge 32 m, the cross range's hips 28.5 m; the viewpoint box
2.5 m wide standing 4 m out from the west wall at 24.5 to 27.5 m; the arcades 13 m; the Manica Lunga's eaves 13 m and
ridge 16.5 m, its east block 20 m, its south part 6 m. The ground is taken as level.

`along` runs east-north-east (bearing 54.6) from the north-west corner of the castle's west wall to the east front;
`out` runs south-south-east, across the castle, from its north side (0) to its south side (30). The Manica Lunga has
its own frame: `along` east-north-east (bearing 71.2) ending at its north-east corner (0), `out` across it to the
south (0 to 18.4).
"""


def draw(h):
    # The north-west corner of the castle's west wall, as OpenStreetMap maps it.
    s = h.site(54.6, 45.0696521, 7.5099512)
    part = h.part
    p = []
    # The main block, its gable to the west; its ridge runs on into the cross range.
    p.append(part(s.box(0, 58, 0, 30), 0, 32.0, 9.0, 'gabled'))
    # The cross range on the east front, hipped at both ends.
    p.append(part(s.box(49.8, 66, -15.2, 46.6), 0, 28.5, 5.5, 'hipped'))
    # The steps between the two on the north and the south.
    p.append(part(s.box(42.7, 49.8, -7.5, 0), 0, 27.0, 4.0, 'hipped'))
    p.append(part(s.box(43.3, 50.5, 30, 37.8), 0, 27.0, 4.0, 'hipped'))
    # Bruno's viewpoint: a glass box standing out from the top of the west wall, south of the middle.
    p.append(part(s.box(-4, 0, 19, 21.5), 24.5, 27.5))
    # Juvarra's arcades round the atrium: the north range, from the castle's north side west, and the west range
    # down to the end of the Manica Lunga.
    p.append(part(s.box(-31, 18.8, -16, -14), 0, 13.0))
    p.append(part(s.box(-15.3, -13.3, -14, 10), 0, 13.0))

    # The Manica Lunga.
    m = h.site(71.2, 45.0694929, 7.5098561)
    # The long gallery range along its north side.
    p.append(part(m.box(-139.1, -12, 0, 9.5), 0, 16.5, 3.5, 'gabled'))
    # The lower part along its south side, with its roof terrace.
    p.append(part(m.box(-139.1, -12, 9.5, 18.4), 0, 6.0))
    # The taller block at its east end, facing the atrium, and the low part beside it.
    p.append(part(m.box(-12, 0, 0, 10), 0, 20.0, 3.0, 'gabled'))
    p.append(part(m.box(-12, 1.2, 10, 18.4), 0, 6.0))

    castle = [[7.510355, 45.0700228], [7.5105234, 45.0701071], [7.5109785, 45.0696538], [7.5108182, 45.0695735],
              [7.5107534, 45.0696381], [7.510679, 45.0696008], [7.510622, 45.0696577], [7.5102247, 45.0694587],
              [7.5101719, 45.0694323], [7.5099512, 45.0696521], [7.5101435, 45.0697484], [7.5102904, 45.0698219],
              [7.5103941, 45.0698738], [7.5103385, 45.0699292], [7.510412, 45.069966], [7.510355, 45.0700228]]
    manica = [[7.508181, 45.0690904], [7.5098561, 45.0694929], [7.5099456, 45.0693399], [7.5082573, 45.0689328],
              [7.508181, 45.0690904]]
    arcade_n = [[7.5100354, 45.0698597], [7.5101435, 45.0697484], [7.5099512, 45.0696521], [7.5098832, 45.069733],
                [7.5098242, 45.0697041], [7.509781, 45.0697442], [7.5100354, 45.0698597]]
    arcade_w = [[7.5098038, 45.0695613], [7.509638, 45.0694827], [7.5095153, 45.0696095], [7.5096766, 45.0696929],
                [7.5097106, 45.0697089], [7.509747, 45.06968], [7.5097106, 45.0696608], [7.5098038, 45.0695613]]
    # Its mark: the tall west gable with the glass box at its top, over the arches of the atrium.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..######.##',
            '.########..',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#.##.#.##.#']
    # From the north-west, across the atrium arcades to the west gable and the north side.
    return {'o': [castle, manica, arcade_n, arcade_w], 'p': p, 'v': 120, 'g': mark}
