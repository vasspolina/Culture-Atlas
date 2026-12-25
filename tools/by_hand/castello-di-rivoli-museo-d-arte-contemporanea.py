"""Castello di Rivoli, Museo d'Arte Contemporanea, Piazzale Mafalda di Savoia, Rivoli (Turin). The castle as it stands
is Filippo Juvarra's unfinished rebuilding of the Savoy residence (from 1716), with the Manica Lunga, the 17th-century
gallery wing by Carlo and Amedeo di Castellamonte, to its south-west; Andrea Bruno restored both for the museum (castle
opened 1984) and added the glass viewpoint high on the castle's bare west wall and the glazed stairs of the wing.

What stands here: the castle is a block 30 m wide that runs 66 m east-north-east from its raw brick west end (the wall
left where Juvarra's work stopped) to a cross range 62 m long on the east, the side towards Turin, with short steps
between the two on the north and south. One cornice runs round it all. The main roof has its ridge along the block: it
ends in a hip towards Turin, between the hipped roofs of the two end pavilions, and at the west end it is cut off by
the bare wall. There the first 12 m of the north side stand higher, the roof climbing over a glazed gap to a point at
the north-west corner as high as the ridge. Between the castle's west wall and the end of the Manica Lunga lies the open
atrium, closed on the north and west by the brick arcades of Juvarra's unbuilt hall. The Manica Lunga is one long narrow
wing under one straight pitched roof, with a garden terrace along its south side and glazed stairs on its north side.

Plan: OpenStreetMap ways 59175305 (Castello di Rivoli, wikidata Q19844), 59175313 (tagged Museo d'arte contemporanea:
the Manica Lunga), 240813320 and 240813319 (the arcades). They sit on the walls in the aerial photographs of the
Regione Piemonte (2010) and AGEA (2018, opengis.csi.it), once the lean of the roofs is allowed for; the lines of the
roofs are taken from the same two views.
Photographs (Wikimedia Commons): "Castello di Rivoli Museo d'Arte Contemporanea @ Rivoli - 49281404037.jpg",
Castellorivoli5.jpg and CastelloRivoli.JPG (north side, west gable, arcades and viewpoint), Castellorivoli1.jpg (the
west wall), "Rivoli - castello di Rivoli - 2026-09-28 12-05-15 001.JPG" (the end and the south side of the Manica
Lunga), "Castelo di rivali 45.JPG" (its north side with the stair), "Piazzale Mafalda di Savoia @ Castello di Rivoli
Museo d'Arte Contemporanea @ Rivoli.jpg" (the south front).

Heights: none is published. They were worked out from the first three photographs together, the camera of each placed
by the plan, and are good to about 1.5 m, above the ground at the arcades: the castle's cornice 27.7 m, ridge and
north-west point 34 m, the viewpoint 23.5 to 26.5 m, the arcades 7.8 m with a taller piece of 10.5 m against the castle,
the Manica Lunga's eaves 19.6 m and ridge 22.3 m. Published: the Manica Lunga's gallery, 147 m long and 6 m wide
(castellodirivoli.org); OpenStreetMap maps the wing as 139 m long and that is kept.
Estimated: the pavilions' ridges at 31 m, from the slope of the main roof; the strip between the pavilions on the east
front, lower than the roof on the aerial views, at 24 m; the garden terrace at 6 m; the two western stairs, seen only
from the air, as high as the eastern one. The ground is taken as level. The long low buildings south of the terrace
are left out.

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
    # The main block: a gable at the bare west wall, a hip towards Turin.
    p.append(part(s.box(0, 48, 0, 30), 0, 34.0, 6.3, 'gabled'))
    p.append(part(s.box(33, 63, 0, 30), 0, 34.0, 6.3, 'hipped'))
    # The west end of its north side: the roof falls eastwards from the corner to the cornice.
    corner = part(s.ring([(0, 0), (12, 0), (0, 15)]), 0, 34.0, 6.3, 'skillion')
    corner[5] = 54.6
    p.append(corner)
    # The two pavilions of the east front and the lower strip between them.
    p.append(part(s.box(49.8, 66, -15.2, 2.8), 0, 31.0, 3.3, 'hipped'))
    p.append(part(s.box(49.8, 66, 28.6, 46.6), 0, 31.0, 3.3, 'hipped'))
    p.append(part(s.box(63, 66, 2.8, 28.6), 0, 24.0))
    # The steps between the block and the pavilions on the north and the south.
    p.append(part(s.box(42.7, 49.8, -7.5, 0), 0, 29.2, 1.5, 'hipped'))
    p.append(part(s.box(43.3, 50.5, 30, 37.8), 0, 29.2, 1.5, 'hipped'))
    # Bruno's viewpoint: a glass box standing out from the west wall, near its north corner.
    p.append(part(s.box(-3.5, 0, 2.5, 5.5), 23.5, 26.5))
    # Juvarra's arcades round the atrium: the north range, highest against the castle and lowest at its west end, and
    # the west range down to the end of the Manica Lunga.
    p.append(part(s.box(0, 18.8, -16, -14), 0, 10.5))
    p.append(part(s.box(-19, 0, -16, -14), 0, 7.8))
    p.append(part(s.box(-31, -19, -16, -14), 0, 5.5))
    p.append(part(s.box(-15.3, -13.3, -14, 10), 0, 7.8))

    # The Manica Lunga: the long gallery range, the garden terrace along its south side, the stairs on its north side.
    m = h.site(71.2, 45.0694929, 7.5098561)
    p.append(part(m.box(-139.1, 0, 0, 9.5), 0, 22.3, 2.7, 'gabled'))
    p.append(part(m.box(-139.1, 1.2, 9.5, 18.4), 0, 6.0))
    for a in (-12.5, -63, -107.5):
        p.append(part(m.box(a - 4.5, a + 4.5, -3.5, 0), 0, 20.5))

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
