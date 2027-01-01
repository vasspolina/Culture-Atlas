"""August Wilson African American Cultural Center, 980 Liberty Avenue, Pittsburgh, Pennsylvania.

Allison G. Williams, architect; opened in 2009 (Wikipedia): a two-storey building of glass and metal filling
a three-cornered block downtown. A long glazed bar follows Liberty Avenue; at its east end, on the corner of William Penn
Place, stands the curved metal shell shaped like a sail that the building is known by. The theatre's tall box is set
askew in the middle of the block, and lower roofs fill the corners behind.

Sources: the 2019 laser survey of western Pennsylvania (USGS 3DEP): every height, and the wall lines of the theatre box
and the roofs, above the Liberty Avenue pavement (225.3 m above sea). OpenStreetMap way 173167309 (named for the centre)
is the outline; the survey agrees with it. Esri aerial. Photographs of the sail and the Liberty Avenue front (Pittsburgh
Cultural Trust, Green Building Alliance, Pittsburgh Beautiful, Structurae, Alamy), tied by the centre's name on the glass.
Measured: main roof 14.1; theatre box 21.5; roofs toward William Penn Place 16.5; the sail 21.5.
The sail is measured too: 11.8 m wide across the end, its top edge level at 21.5 beside the roof, falling in a curve to
15.3 at 5.8 m out (drawn in five steps).
Left out: the curved screen on the roof, roof machinery, canopies.

`along` runs east-north-east with Liberty Avenue (bearing 72) from the pin; `out` runs away from the avenue, into the block.
"""

def draw(h):
    s = h.site(72)
    m = h.site(90)      # the mapped outline was read in a frame pointing east
    p = []
    mapped = [(24.7, -5.7), (29.8, 2.3), (27.6, 3.0), (27.8, 3.8), (28.2, 3.7), (19.5, 21.2), (10.9, 38.6), (9.5, 37.9),
              (1.8, 34.1), (-0.8, 39.3), (-3.8, 45.3), (-36.2, 29.4), (-34.3, 25.7), (-58.9, 13.3), (-48.3, 10.2),
              (-48.7, 9.1), (-51.1, 9.9), (-51.5, 8.8), (-49.1, 7.9), (-49.7, 6.5), (-50.3, 4.9), (-31.5, -1.8),
              (-31.2, -0.7), (-30.9, 0.4), (4.7, -12.0), (4.0, -14.2), (10.3, -16.5), (11.1, -14.1), (27.6, -19.7)]
    body = m.ring(mapped)
    p.append(h.part(body, 0, 14.1))
    # theatre box, askew
    p.append(h.part(s.ring([(-30.4, 4.6), (-21, 4.6), (-6.4, 19.9), (-16.9, 30.3), (-34.6, 12.3)]), 0, 21.5))
    # higher roofs toward William Penn Place
    p.append(h.part(s.ring([(3, 8), (21, 8), (-3, 31), (-9.5, 24), (-5, 19.5), (-6.4, 18)]), 0, 16.5))
    # the sail: a shell across the whole east end of the bar, leaning back to the roof as it rises
    for reach, base, top in ((35.6, 0, 15.3), (34.6, 15.3, 17.4), (33.6, 17.4, 19), (32.6, 19, 20.5), (31.6, 20.5, 21.5)):
        p.append(h.part(s.box(29.8, reach, -10.3, 1.5), base, top))
    o = body[:1] + [s.at(29.8, -10.3), s.at(35.6, -10.3), s.at(35.6, 1.5), s.at(29.8, 1.5)] + body[1:]
    return {'o': [o], 'p': p, 'v': 200, 'g': [
        '.#.........',
        '.##........',
        '.###.......',
        '####.......',
        '###########',
        '#####.#.#.#',
        '#####.#.#.#',
        '###########']}
