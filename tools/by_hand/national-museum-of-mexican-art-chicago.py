"""National Museum of Mexican Art, 1852 West 19th Street, Chicago, in Harrison Park: three low brick pavilions with wide hipped roofs along
the street, the entrance in the narrower gap between the second and third, and a tall flat-roofed block behind them all.

Plan: OpenStreetMap (way 202372249), corrected with the USGS laser scan of 2017 (IL_4County_Cook_2017), which shows the tall block's west
end about 2 m shorter than the map; the scan was moved 1.4 m west to meet the map.
Heights, all from the scan, in metres above the pavement: tall block 11.6; pavilions 4.9 to 5.2 at the eaves, ridges 8.3, 8.4 and 9.4;
low roof between the western pavilions 6.9 and 4.6; entrance 4.7 with its canopy 5.4. The canopy's width and underside (3.65) are read from a
photograph straight on, against the people and the scanned gap.
Photographs of the 19th Street front with the name over the door: chicagotribune.com, explore.com, whichmuseum.com, alamy.com.
Left out: roof machines, the friezes, the leaning panes beside the doors. Seen: the street front; sides and back from the air and in the scan.

`along` runs east along 19th Street (bearing 89.2), `out` runs south to the street; 0, 0 is 41.8562, -87.673.
"""


def draw(h):
    b = 89.2
    s = h.site(b, 41.8562, -87.673)
    part, box = h.part, s.box

    def plane(pts, low, high, turn):
        q = part(s.ring(pts), low, high, round(high - low, 2), 'skillion')
        q[5] = round((b + turn) % 360, 1)
        return q

    def pavilion(a0, a1, back, front, eave, ridge, lift, half, top, end, rear=None):
        """Walls, a roof hipped to the street (and to the back from `rear`), and the raised middle of the roof."""
        c, r, i = (a0 + a1) / 2, (a1 - a0) / 2, .7
        q = [part(box(a0 + i, a1 - i, back, front - i), 0, eave + .1)]
        k = back if rear is None else rear
        q += [plane([(a0, back), (c, k), (c, front - r), (a0, front)], eave, ridge, 180),
              plane([(a1, back), (c, k), (c, front - r), (a1, front)], eave, ridge, 0),
              plane([(a0, front), (a1, front), (c, front - r)], eave, ridge, 90)]
        if rear is not None:
            q.append(plane([(a0, back), (a1, back), (c, k)], eave, ridge, 270))
        q += [plane([(c - half, k), (c, k), (c, end), (c - half, end)], lift, top, 180),
              plane([(c + half, k), (c, k), (c, end), (c + half, end)], lift, top, 0)]
        return q

    p = [part(box(-33.2, 36.2, -19.8, -3.7), 0, 11.6),
         part(box(13.9, 36.2, -3.7, 3.2), 0, 11.6),
         part(box(6.8, 13.9, -3.7, 8.7), 0, 11.6)]
    p += pavilion(-33.7, -16.3, -1.5, 27.0, 4.9, 8.1, 7.4, 2.8, 8.4, 17.5, 4.0)
    p += pavilion(-8.4, 8.5, -1.5, 27.0, 4.9, 8.1, 7.4, 2.8, 8.4, 17.5, 4.0)
    p += pavilion(13.0, 37.0, 3.2, 26.7, 5.1, 9.0, 8.4, 3.9, 9.4, 17.3)
    p += [part(box(-33.2, 6.8, -3.7, -1.5), 0, 6.2),
          part(box(-20.5, -4.0, -1.5, 8.0), 0, 6.9), part(box(-18.0, -7.6, 8.0, 13.3), 0, 6.9),
          part(box(-17.0, -7.7, 13.3, 22.7), 0, 4.6),
          plane([(-17.0, 22.7), (-7.7, 22.7), (-7.7, 25.7), (-17.0, 25.7)], 3.4, 4.3, 90),
          part(box(-17.0, -7.7, 22.7, 25.7), 0, 3.4),
          part(box(7.8, 13.7, 8.7, 23.8), 0, 4.7),
          part(box(9.25, 12.2, 23.8, 25.6), 3.65, 5.4),
          part(box(9.25, 9.7, 24.9, 25.6), 0, 3.65), part(box(11.75, 12.2, 24.9, 25.6), 0, 3.65)]
    o = [s.ring([(-33.2, -19.8), (36.2, -19.8), (36.3, 26.0), (13.7, 26.0), (13.7, 23.8), (7.8, 23.8), (7.8, 26.3), (-7.7, 26.3), (-7.7, 25.7),
                 (-17.0, 25.7), (-17.0, 26.3), (-33.2, 26.3)])]
    # The entrance: the tall block behind, two pavilion roofs, and the canopy over the doors between them.
    mark = ['...#####...',
            '...#####...',
            '...#####...',
            '##.......##',
            '###.###.###',
            '###.###.###',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###']
    return {'o': o, 'p': p, 'v': 340, 'g': mark}
