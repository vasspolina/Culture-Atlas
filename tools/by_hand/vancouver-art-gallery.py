"""Vancouver Art Gallery, 750 Hornby Street: the former Provincial Courthouse on the block between West Georgia, Hornby,
Robson and Howe (Francis Rattenbury, 1906-1911; west annex Thomas Hooper, 1912-1914; turned into the gallery by Arthur
Erickson with Robson Square, 1983).

Sources: the view across the north plaza from West Georgia Street (Wikimedia Commons, "Vancouver Art Gallery
(29787380987).jpg"), the Robson Square side with Erickson's terrace and steps ("Vancouver art gallery from howe st.JPG")
and the Robson portico at night ("Vancouver Art Gallery from Robinson Street - panoramio.jpg"), Esri aerial imagery,
OpenStreetMap's outline and parts, and the Canadian Register of Historic Places: a three-storey rectangular block with a
flat roof and stone balustrades, a four-column portico on its two long fronts, a raised copper dome with four oculi, the
Hooper annex joined to it on the west by a two-storey corridor. No heights are published; all are estimated from the
Georgia Street photograph against the 62 m front (OpenStreetMap): balustrade of the wings about 14.5 m, the central block
about 19.5 m and its pediments about 20 m, the dome about 10 m across, its crown about 28 m. The copper hipped roofs over the halls of both wings and the
cross-shaped copper roof of the annex are from the aerial view, their heights estimated.

`along` runs from Robson Street towards West Georgia (bearing 45.6, square to both streets); `out` runs towards Howe
Street. The Georgia front is at along = 32, the Robson front at along = -2, Erickson's terrace reaches along = -14; the
building's axis is at out = 3.6. The annex stands on the Hornby half, behind the main block, along -53.5 to -14.5.
"""


def draw(h):
    s = h.site(45.6, 49.28285, -123.12062)
    part = h.part
    p = []
    ax = 3.6                                    # the axis, through the dome and both porticoes
    # The main block: two wings at the balustrade, 14.5 m, and the central block between the porticoes, 20 m.
    p.append(part(s.box(-1.5, 31.6, -26.6, -4.6), 0, 14.5))
    p.append(part(s.box(-1.5, 31.6, 12.8, 34.8), 0, 14.5))
    p.append(part(s.box(-2.0, 32.4, -4.6, 12.8), 0, 19.5))
    # The copper roofs over the middle hall of each wing, low hips standing above the balustrade.
    p.append(part(s.box(8.5, 22.5, -24.5, -6.0), 14.5, 17.0, 2.5, 'hipped'))
    p.append(part(s.box(8.5, 22.5, 14.2, 32.8), 14.5, 17.0, 2.5, 'hipped'))
    # The porticoes: four Ionic columns under a pediment, on West Georgia (on top of the steps) and on Robson Square.
    for a0, a1 in ((32.4, 36.7), (-6.0, -2.0)):
        q = part(s.box(a0, a1, ax - 8.1, ax + 8.1), 0, 20.2, 2.6, 'gabled')
        q[6] = 1                                # the ridge runs out from the front, so the pediment faces the street
        p.append(q)
    p.append(part(s.box(36.7, 43.5, ax - 14.8, ax + 14.8), 0, 1.4))          # the granite steps to the plaza
    p.append(part(s.box(36.7, 41.0, ax - 11.5, ax + 11.5), 1.4, 2.8))
    p.append(part(s.box(36.7, 38.6, ax - 9.5, ax + 9.5), 2.8, 4.2))
    # The dome: a square base on the central block, a drum with the four oculi, a low copper dome and its small lantern.
    p.append(part(s.box(9.9, 20.9, ax - 5.5, ax + 5.5), 19.5, 22.4))
    p.append(part(s.circle(15.4, ax, 5.3), 22.4, 24.2))
    p.append(part(s.circle(15.4, ax, 5.0), 24.2, 27.4, 3.2, 'dome'))
    p.append(part(s.circle(15.4, ax, 0.8, 12), 27.2, 28.2, 0.4, 'dome'))
    # Erickson's terrace on the Robson side, the entrance under it, with its rounded corner towards Howe Street.
    p.append(part(s.box(-14.0, -1.5, -21.1, 26.4), 0, 5.0))
    p.append(part(s.ring([(-10.4, 26.4), (-2.0, 26.4), (-2.0, 29.4), (-2.7, 30.7), (-4.8, 32.2), (-6.2, 32.4),
                          (-8.6, 31.3), (-10.2, 29.0)]), 0, 5.0))
    # The two-storey corridor to the annex.
    p.append(part(s.box(-14.5, -1.5, -26.6, -21.1), 0, 9.0))
    # The Hooper annex: a stone block with a balustrade, a pavilion towards Robson, and a cross of copper hipped roofs.
    p.append(part(s.box(-48.9, -14.5, -25.5, -1.2), 0, 14.5))
    p.append(part(s.box(-53.5, -48.9, -20.6, -6.4), 0, 14.5))
    p.append(part(s.box(-51.0, -16.5, -19.5, -7.2), 14.5, 18.5, 4.0, 'hipped'))
    p.append(part(s.box(-39.6, -24.3, -24.5, -2.2), 14.5, 18.5, 4.0, 'hipped'))
    # The ground the building covers, as OpenStreetMap outlines it (terrace, corridor and annex included).
    outline = [(-48.9, -1.0), (-48.9, -6.6), (-53.5, -6.4), (-53.5, -13.3), (-53.4, -20.6), (-48.9, -20.5), (-48.8, -25.5),
               (-14.6, -25.5), (-14.5, -21.1), (-1.5, -21.5), (-1.5, -26.6), (9.1, -26.6), (9.1, -25.9), (21.4, -25.9),
               (21.5, -26.6), (31.5, -26.5), (31.9, -5.4), (32.4, -5.4), (32.3, -4.5), (36.4, -4.5), (36.7, 11.8),
               (32.5, 11.9), (32.4, 12.8), (31.4, 13.0), (32.0, 34.7), (22.0, 34.9), (21.9, 34.3), (9.9, 34.8), (9.9, 35.4),
               (-0.4, 35.6), (-0.6, 28.0), (-2.0, 28.0), (-2.1, 29.4), (-2.7, 30.7), (-4.8, 32.2), (-6.2, 32.4),
               (-8.6, 31.3), (-10.2, 29.0), (-10.4, 26.4), (-13.0, 26.4), (-14.1, -1.9)]
    # Its mark: the Georgia Street front, the dome over the pediment, the balustraded wings, the columns and the steps.
    mark = ['....###....',
            '...#####...',
            '.....#.....',
            '...#####...',
            '..#######..',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '...#####...',
            '..#######..']
    # Seen from the north plaza on West Georgia, as in the photographs: the camera looks south-west at the portico.
    return {'o': [s.ring(outline)], 'p': p, 'v': 226, 'g': mark}
