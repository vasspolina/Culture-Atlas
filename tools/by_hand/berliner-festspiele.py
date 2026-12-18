"""Haus der Berliner Festspiele, Schaperstraße 24, Wilmersdorf (Fritz Bornemann, 1960-63, built as the Theater der
Freien Volksbühne; the Berliner Festspiele's house since 2001; a listed monument).

The record is the festival organisation; its house is this theatre (OpenStreetMap way 26640235, named "Haus der Berliner
Festspiele", operator Berliner Festspiele; Wikipedia's coordinates fall inside it). Sources: the Commons photographs of
the Schaperstraße side ("Haus der Berliner Festspiele 02-2014.jpg", "2016-057-HausDerBerlinerFestspiele HDR.jpg",
"Wilmersdorf Berliner Festspiele-001/-002/-003.jpg", "WilmersdorfSchaperstraßeFestspiele.JPG", Bundesarchiv B 145
Bild-P087704) and Esri aerial imagery. The building is a broad flat block, 42 by 62 m, its north end the two-storey glass
foyer set back behind a lawn; a single-storey pebble-faced entrance block with skylights stands forward of it on the
west; on the roof a slightly raised middle (auditorium and stage) and, over the stage, a square fly tower; a lower hall
on the east side. The footprint and the rings of the block, the fly tower, the entrance block and the east hall are
OpenStreetMap's, which the aerial view confirms. No height is published: OpenStreetMap's (levels times 3.2 m) were
replaced by estimates. The block's 13 m from the foyer's storeys against people in the photographs; the raised middle,
about 1.7 m higher, and the fly tower, about 22 m, from the shadows in the aerial view and from the tower just hiding
behind the foyer from the forecourt but showing over it from across Schaperstraße; the entrance block 4.5 m from its
doors; the east hall 8 m. The roof boxes, duct run, plant row and skylights are placed from the aerial view, their
heights guessed at about a metre. `along` runs east along the foyer front from the block's north-west corner; `out` runs south
into the block.
"""


def draw(h):
    # North-west corner of the main block (OpenStreetMap), the foyer front running a little north of east.
    s = h.site(89.1, 52.498721, 13.328392)
    part = h.part
    block = [[13.328392, 52.498721], [13.329017, 52.498727], [13.329028, 52.498171], [13.328405, 52.498166], [13.328392, 52.498721]]
    tower = [[13.328553, 52.498462], [13.328873, 52.498463], [13.328873, 52.498274], [13.328554, 52.498273], [13.328553, 52.498462]]
    entrance = [[13.328472, 52.498722], [13.328566, 52.498723], [13.328564, 52.498801], [13.328612, 52.498801], [13.328609, 52.498914],
                [13.328563, 52.498914], [13.328563, 52.49891], [13.328467, 52.498909], [13.328466, 52.498913], [13.328171, 52.49891],
                [13.328174, 52.498797], [13.32847, 52.4988], [13.328472, 52.498722]]
    east_hall = [[13.329022, 52.498436], [13.329025, 52.498317], [13.329051, 52.498317], [13.329051, 52.498306], [13.329202, 52.498307],
                 [13.329198, 52.498448], [13.329047, 52.498447], [13.329047, 52.498436], [13.329022, 52.498436]]
    p = []
    # The block: glass foyer at the north end, auditorium, stage and workshops behind, one roof line all round.
    p.append(part(block, 0, 13.0))
    # The raised middle of the roof over the auditorium and stage, inset about 4.5 m from the edges.
    p.append(part(s.box(4.5, 37.9, 4.2, 49.7), 13.0, 14.7))
    # The fly tower over the stage, at the south end of the raised middle.
    p.append(part(tower, 14.7, 22.0))
    # On the ring of roof, as the aerial view shows: four small boxes along the north edge of the raised middle, the
    # duct run down its west side and the row of plant south of the fly tower.
    for a in (7.5, 15.5, 25.5, 33.5):
        p.append(part(s.box(a - 1.2, a + 1.2, 2.6, 4.2), 13.0, 14.0))
    p.append(part(s.box(1.6, 3.8, 26.0, 44.0), 13.0, 14.0))
    p.append(part(s.box(6.0, 36.0, 50.5, 55.0), 13.0, 14.6))
    # The single-storey entrance block, pebble-faced, forward of the foyer on the west, with a row of skylights.
    p.append(part(entrance, 0, 4.5))
    for lon in (13.328191, 13.328263, 13.328325, 13.328379, 13.328438):
        a, o = s.of([lon, 52.498823])
        p.append(part(s.box(a - 0.6, a + 0.6, o - 0.6, o + 0.6), 4.5, 5.1))
    # The lower hall on the east side.
    p.append(part(east_hall, 0, 8.0))
    o = [[13.328467, 52.498909], [13.328466, 52.498913], [13.328171, 52.49891], [13.328174, 52.498797], [13.32847, 52.4988],
         [13.328472, 52.498722], [13.328392, 52.498721], [13.328405, 52.498166], [13.329028, 52.498171], [13.329025, 52.498317],
         [13.329051, 52.498317], [13.329051, 52.498306], [13.329202, 52.498307], [13.329198, 52.498448], [13.329047, 52.498447],
         [13.329047, 52.498436], [13.329022, 52.498436], [13.329017, 52.498727], [13.328566, 52.498723], [13.328564, 52.498801],
         [13.328612, 52.498801], [13.328609, 52.498914], [13.328563, 52.498914], [13.328563, 52.49891], [13.328467, 52.498909]]
    # Its mark: the two-storey glass foyer, and the low pebble entrance block in front of it on the right.
    mark = ['########...',
            '#..#...#...',
            '#..#...#...',
            '########...',
            '#..#.######',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '###########']
    # Seen from Schaperstraße, as in the photographs: the camera looks south, a little west, at the foyer.
    return {'o': [o], 'p': p, 'v': 190, 'g': mark}
