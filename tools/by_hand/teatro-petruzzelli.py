"""Teatro Petruzzelli, Bari (Angelo Cicciomessere, later Messeni, 1898 to 1903; burnt 1991, rebuilt and reopened 2009).

The theatre fills a whole block of the Murat grid: the main front, with its arched pediment, the name and the group of
Apollo crowning Music, faces west onto Corso Cavour; behind it the foyer block under a tiled hipped roof, then the
auditorium under a grey ribbed dome on a low drum with a lantern, then the stage house with a gabled tiled roof and a
pediment on its east end over Via Fiume. OpenStreetMap (way 418005660, named Teatro Petruzzelli) outlines the block
well, with the side porches on Via Alberto Sordi and Via Cognetti and the projection at the back, but gives no heights;
the outline is kept as it is mapped and stands to the main cornice.

Sources: the OpenStreetMap outline; Esri satellite imagery (plan positions of the hipped roof, the dome, about 31 m
across over the drum, and the stage house, about 23 m wide); Wikimedia Commons photographs: the west front square on
(Bari - Teatro Petruzzelli - Facade), two views from above to the north-west, an aerial view from the west, and the
south and east sides from the corner of Via Cognetti and Via Fiume. No heights are published: all are estimated from
the photographs, the 42 m width of the west front (from the outline) giving the scale: main cornice about 15 m, the
pediment about 20 m, the statue group about 23 m; the auditorium's upper walls about 20 m, the dome rising from about
22.5 m to 30 m, its lantern to about 33 m; the stage house walls about 23 m, its ridge about 30.5 m.

`along` runs east from Corso Cavour, along the theatre's axis (bearing 85.6); `out` runs south, towards Via Cognetti.
The west front stands at along = -37.8 (its middle bay at -38.9), the east end at 33.3; the axis is at out = -0.5.
"""


def draw(h):
    s = h.site(85.6)
    part = h.part
    outline = h.mapped['o'] if h.mapped else [[
        [16.873536, 41.1237735], [16.8735454, 41.1236747], [16.8736163, 41.1236785], [16.8736328, 41.1235036],
        [16.8735635, 41.1234999], [16.8735729, 41.1234001], [16.8732495, 41.1233828], [16.8732525, 41.123351],
        [16.8732564, 41.1233098], [16.8730639, 41.1232995], [16.8730573, 41.1233691], [16.8729121, 41.1233613],
        [16.8727293, 41.1233515], [16.8727201, 41.1234495], [16.8727063, 41.1234488], [16.8726896, 41.123626],
        [16.8727013, 41.1236266], [16.8726919, 41.1237259], [16.8730228, 41.1237437], [16.8730164, 41.1238119],
        [16.8732058, 41.1238221], [16.873212, 41.1237561], [16.873536, 41.1237735]]]
    c = -0.5   # the axis, in out
    # The block to the main cornice: front, side porches, the wings beside the stage and the back.
    p = [[outline, 0, 15.0, 0, '', None, 0]]
    # The middle bay of the west front, a little higher, with the arched pediment carrying the name.
    p.append(part(s.box(-38.9, -33.0, c - 9.9, c + 9.9), 0, 16.5))
    p.append(part(s.box(-38.6, -36.0, c - 7.5, c + 7.5), 16.5, 20.5, 4.0, 'round'))
    # The pedestals with the winged statues either side of the pediment, and the group of Apollo on top.
    for o in (c - 9.0, c + 9.0):
        p.append(part(s.box(-38.6, -36.6, o - 1.0, o + 1.0), 16.5, 19.5))
    p.append(part(s.box(-38.2, -35.8, c - 2.2, c + 2.2), 20.5, 23.0))
    # The foyer block's tiled hipped roof, behind the pediment.
    p.append(part(s.box(-37.5, -27.5, c - 9.5, c + 9.5), 15.0, 19.0, 4.0, 'hipped'))
    # The auditorium: its upper walls round the dome, the drum, the dome, the lantern and its finial.
    p.append(part(s.box(-25.0, 6.5, c - 17.0, c + 17.0), 15.0, 20.0))
    a0 = -8.5
    p.append(part(s.circle(a0, c, 15.0, 40), 20.0, 22.5))
    p.append(part(s.circle(a0, c, 14.6, 40), 22.5, 30.0, 7.5, 'dome'))
    p.append(part(s.circle(a0, c, 4.0, 20), 30.0, 33.0, 1.2, 'cone'))
    p.append(part(s.circle(a0, c, 0.5, 8), 33.0, 36.5, 3.5, 'cone'))
    # The stage house, its gabled roof running east and west, pediment on the east end.
    p.append(part(s.box(6.5, 30.5, c - 11.5, c + 11.5), 15.0, 30.5, 7.5, 'gabled'))
    # Its mark: the west front with its arched pediment and statues, the dome behind.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '.#.#####.#.',
            '.#.#####.#.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.##...##.#',
            '###########']
    # Seen from Corso Cavour, looking east at the west front.
    return {'o': outline, 'p': p, 'v': 86, 'g': mark}
