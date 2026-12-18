"""Staatsoper Unter den Linden, Berlin (Georg Wenzeslaus von Knobelsdorff, 1741 to 1743; rebuilt by Carl Ferdinand
Langhans after the fire of 1843; rebuilt by Richard Paulick, 1951 to 1955; renovated by HG Merz, 2010 to 2017, the
exterior kept as it was).

OpenStreetMap outlines the house well (way 15976892, tagged with its name): the long block on Bebelplatz, 97 m from
the north portico to the south end, 34 m wide, with side wings 50 m wide in its southern half, and splits it into six
parts, but gives them levels only, no heights. Here the outline is kept and the volumes are stood up from photographs
(Wikimedia Commons: from the north on Unter den Linden; from Bebelplatz to the west and north-west; the west side
square on; the south end), measured against the outline's own widths. No height is published; all heights are
estimates from those photographs: cornice 15.5 m and the balustraded attic 17.3 m; the north portico's pediment
21.6 m; the hipped roof over the Apollosaal and auditorium 24.5 m; the tall balustraded block rising over the
stage, behind the west side's six half-columns, 28.5 m; the south end's pediment 20.6 m and the low roof behind it
21.5 m. The portico's six Corinthian columns stand on a low podium.

`along` runs north (bearing 354.5) from the south end to the portico on Unter den Linden; `out` runs east, from
Bebelplatz (out < 0) to the Prinzessinnengarten. The pin sits on the building.
"""


def draw(h):
    s = h.site(354.5, 52.5167, 13.39474)
    part = h.part
    p = []
    # The long block to the attic, its small south step, the side wings and the west and east central projections.
    p.append(part(s.box(-48.6, 44.3, -16.8, 16.2), 0, 17.3))
    p.append(part(s.box(-49.2, -48.6, -9.2, 9.0), 0, 15.5))
    p.append(part(s.box(-40.0, 7.4, -25.3, -16.8), 0, 17.3))
    p.append(part(s.box(-40.0, 7.2, 16.2, 25.3), 0, 17.3))
    p.append(part(s.box(-25.6, -7.0, -27.6, -25.3), 0, 17.3))
    p.append(part(s.box(-25.7, -7.0, 25.3, 28.0), 0, 17.3))
    # The north portico: podium, six columns, entablature, and the pediment with its ridge running north-south.
    p.append(part(s.box(44.3, 47.8, -9.5, 8.4), 0, 3.0))
    for i in range(6):
        p.append(part(s.circle(46.6, -8.3 + i * 3.16, 0.8, 12), 3.0, 13.5))
    p.append(part(s.box(44.3, 47.8, -9.5, 8.4), 13.5, 15.5))
    q = part(s.box(40.0, 47.8, -9.5, 8.4), 15.5, 21.6, 6.1, 'gabled')
    q[6] = 1
    p.append(q)
    # The hipped roof over the Apollosaal and the auditorium.
    p.append(part(s.box(1.0, 43.5, -15.8, 15.2), 17.3, 24.5, 7.2, 'hipped'))
    # The tall block over the stage.
    p.append(part(s.box(-27.0, -3.0, -16.0, 15.4), 17.3, 28.5))
    # The south end: low roof and the pediment over its six pilasters.
    p.append(part(s.box(-48.0, -27.0, -15.8, 15.2), 17.3, 21.5, 4.2, 'hipped'))
    q = part(s.box(-49.0, -41.0, -10.0, 9.4), 15.5, 20.6, 5.1, 'gabled')
    q[6] = 1
    p.append(q)
    outline = [s.ring([(-49.2, -9.2), (-48.6, -9.2), (-48.6, -16.7), (-40.0, -16.8), (-40.0, -25.2), (-25.6, -25.3),
                       (-25.6, -27.6), (-7.0, -27.6), (-7.0, -25.3), (7.4, -25.4), (7.4, -16.9), (44.2, -17.0),
                       (44.3, -9.5), (47.8, -9.5), (47.8, 8.4), (44.3, 8.4), (44.3, 16.1), (7.1, 16.2), (7.1, 25.2),
                       (-7.0, 25.2), (-7.0, 28.0), (-25.7, 28.1), (-25.7, 25.3), (-40.1, 25.3), (-40.1, 16.4),
                       (-48.5, 16.4), (-48.5, 9.0), (-49.2, 9.0)])]
    # Its mark: the temple front on Unter den Linden, pediment over six columns.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the corner of Unter den Linden and Bebelplatz: the portico and the long west side.
    return {'o': outline, 'p': p, 'v': 150, 'g': mark}
