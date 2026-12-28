"""kunsthalle weishaupt, Hans-und-Sophie-Scholl-Platz 1, Ulm: a white box of galleries over a recessed glass ground floor, open to the
square with one great window, a glass stair wing laid askew along its south side, a taller block at the east end and a glass bridge
to the Museum Ulm. Wöhr Heugenhauser Architekten; 91 m long, the glass front on the square 16 m high (baunetzwissen.de); built
2005 to 2007 (structurae.net).

Measured: plan, OpenStreetMap's outlines, which agree with the state aerial; every roof height, from Baden-Württemberg's open 1 m lidar:
box 19.2 m, stair wing 17.4, roof terrace 10.7, east block 23.7 and 24.4, bridge roof 14.3.
Seen: the west front, the south side and the view from the south-west (baunetzwissen.de), the roofs from above (state aerial).
Estimated from the photographs: the underside of the box (3.9 m), how far the glass below it stands back (3.4 m on the west and
north, 1 m on the south) and the underside of the bridge. Whether the north side stands back along its whole length was not seen.
The ground falls 1.3 m from west to east; the drawing stands on the level of the square. The saw-tooth roof lights are left out.

`along` runs from the square to the east end (bearing 82), `out` runs south to the Museum Ulm.
"""


def draw(h):
    s = h.site(82, 48.39752, 9.99426)
    r, part = s.ring, h.part
    p = [part(r([(-45.0, -7.8), (-8.6, -5.7), (7.8, -4.7), (7.1, 9.6), (-35.2, 8.7), (-45.9, 8.0)]), 3.9, 19.2),       # the box
         part(r([(-41.9, -4.2), (7.5, -1.3), (7.1, 9.6), (-35.2, 8.7), (-35.2, 7.7), (-42.5, 7.2)]), 0, 3.9),          # glass below it
         part(r([(-35.2, 8.7), (7.1, 9.6), (7.4, 5.1), (39.3, 6.1), (39.1, 10.4), (-9.1, 14.0), (-35.6, 16.0)]), 0, 17.4),   # stair wing
         part(r([(7.8, -4.7), (23.2, -3.8), (22.8, 5.5), (7.4, 5.1)]), 0, 10.7),                                       # roof terrace
         part(r([(7.8, -4.7), (23.2, -3.8), (23.1, -2.6), (7.7, -3.5)]), 10.7, 13.0),                                  # its north wall
         part(r([(23.2, -3.8), (32.6, -3.2), (32.2, 5.8), (22.8, 5.5)]), 0, 23.7),                                     # east block
         part(r([(32.6, -3.2), (46.3, -2.3), (46.0, 6.4), (32.2, 5.8)]), 0, 24.4),
         part(r([(18.4, 12.0), (20.9, 11.8), (21.7, 27.3), (19.5, 27.6)]), 11.0, 14.3)]                                # bridge
    mark = ['########...',
            '#......#...',
            '#.#..#.####',
            '#.#..#.#.##',
            '#......#.##',
            '#.#..#.#.##',
            '#.#..#.#.##',
            '########.##',
            '..#.#.##.##',
            '..#.#.##.##']
    o = r([(-45.0, -7.8), (-8.6, -5.7), (46.3, -2.3), (46.0, 6.4), (39.3, 6.1), (39.1, 10.4), (-9.1, 14.0), (-35.6, 16.0), (-35.2, 8.7), (-45.9, 8.0)])
    # From the square, south-west of it.
    return {'o': [o], 'p': p, 'v': 48, 'g': mark}
