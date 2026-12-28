"""Museo Archeologico Nazionale di Paestum, Via Magna Grecia 919: the travertine-fronted block by Marcello De Vita, opened on 27 November 1952
(P. C. Sestieri, Il nuovo museo di Paestum), its middle hall raised above the galleries round it, and behind it low hip-roofed ranges round a planted
court.

Plan: OpenStreetMap's outline, which the Esri aerial confirms to about 1 m; roof lines from the same aerial. Heights are not published and no open height
data was reached: the front, 11.3 m from the doorstep to the top of the cornice, is scaled from a square-on photograph by its 24 m width, with 1.1 m of
steps below; the galleries (12 m), the raised hall (14 m) and the rear ranges (eaves 6.8, ridges 8.5) are estimated from the shadows and visible
walls in Esri pictures of 2022 and 2025, good to about 1.5 m. Seen from the ground: the entrance front only. Left out: roof plant, trees, area walls.

`along` runs a little north of east (bearing 86.1), from the front into the building; `out` runs south.
"""


def draw(h):
    s = h.site(86.1, 40.42339, 15.00734)
    part, b = h.part, s.box
    m, f = 3.35, 1.1                                     # middle of the front; the doorstep
    p = [part(b(-34.2, -30.6, -8.7, 15.4), 0, 11.6),     # front block, behind the recess
         part(b(-35.9, -34.2, -8.7, m - 4.9), 0, 11.6), part(b(-35.9, -34.2, m + 4.9, 15.4), 0, 11.6),
         part(b(-35.9, -34.2, m - 4.9, m + 4.9), 0, f), part(b(-35.9, -34.2, m - 4.9, m + 4.9), f + 9.1, 11.6),
         part(b(-35.9, -34.8, m - 2.9, m - 1.9), f, f + 9.1), part(b(-35.9, -34.8, m + 1.9, m + 2.9), f, f + 9.1),
         part(b(-36.6, -30.6, -9.4, 16.1), 11.6, 12.4)]  # cornice
    for i in range(4):
        p.append(part(b(-37.1 - 0.5 * i, -35.9, m - 7.5 - 0.5 * i, m + 7.5 + 0.5 * i), 0, round(f - 0.27 * i, 2)))
    p += [part(b(-30.6, 10.0, -10.9, 17.0), 0, 12.0), part(b(-23.6, 6.0, -4.0, 13.4), 12.0, 14.0),     # galleries; raised hall
          part(b(10.0, 22.0, -12.2, 12.6), 0, 7.6),                                                    # link
          part(b(17.0, 30.0, -38.3, -15.2), 0, 8.8, 2.0, 'hipped'), part(b(17.0, 27.2, -25.0, 12.6), 0, 8.5, 1.7, 'hipped'), part(b(17.0, 48.9, -25.1, -15.2), 0, 8.5, 1.7, 'hipped'),
          part(b(41.8, 48.9, -28.3, 17.7), 0, 8.5, 1.7, 'hipped'), part(b(17.0, 48.9, 3.6, 12.6), 0, 8.5, 1.7, 'hipped'),
          part(b(37.7, 48.9, 11.0, 17.7), 0, 6.8), part(b(21.5, 37.8, 12.0, 29.2), 0, 8.8, 2.0, 'hipped')]
    o = [s.ring([(-35.9, -8.7), (-30.6, -8.7), (-30.6, -10.9), (10.0, -10.9), (10.0, -12.2), (17.0, -12.2), (17.0, -38.3), (30.0, -38.3), (30.0, -25.1),
                 (41.8, -25.1), (41.8, -28.3), (48.9, -28.3), (48.9, 17.7), (37.8, 17.7), (37.8, 29.2), (21.5, 29.2), (21.5, 12.6), (10.0, 12.6),
                 (10.0, 17.0), (-30.6, 17.0), (-30.6, 15.4), (-35.9, 15.4)]),
         s.ring([(27.2, -15.2), (41.8, -15.2), (41.8, 3.6), (27.2, 3.6)])]
    mark = ['###########',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###########',
            '.#########.']
    # From the road, a little to the south of square on: the travertine front with its two pillars.
    return {'o': o, 'p': p, 'v': 70, 'g': mark}
