"""Musee d'art moderne et contemporain de Saint-Etienne Metropole, rue Fernand Leger, Saint-Priest-en-Jarez: by Didier Guichard, 1987, a long
low block faced in square panels of black ceramic (europe1.fr; lightzoomlumiere.fr).

A tall flat-roofed hall with a field of 64 pyramid rooflights, and lower flat blocks round it on three sides, their corners cut in steps.
Plan: OpenStreetMap's outlines (the cadastre), which the IGN aerial confirms; the rooflights, 8 by 8 on a 5 m grid, are placed from the aerial.
Measured (IGN LiDAR HD, surface less terrain): hall 9.7 m, lower blocks 5.9 m, rooflights up to 11.3 m. The stair hood on the front strip
is 9.7 m. Nothing is estimated but the rooflights' exact shape.
`along` runs north-east on the entrance front (bearing 33.5), `out` south-east, away from the entrance, from 45.4695 N, 4.37395 E.
"""


def draw(h):
    s = h.site(33.5, 45.4695, 4.37395)
    r = s.ring
    hall = [(-32.1, -15.2), (-11.4, -14.6), (43.8, -13.7), (43.3, 7), (28.2, 7), (27.4, 41.7), (7.6, 41.5), (7.4, 51.5), (-33.3, 50.8)]
    front = [(-32, -19.8), (35.5, -18.8), (48.7, -18.6), (48.7, -16.1), (51.1, -16), (51.1, -13.5), (43.8, -13.7), (-32.1, -15.2)]
    side = [(43.8, -13.7), (53.7, -13.5), (53.3, 2.1), (50.9, 2), (50.8, 4.7), (48.4, 4.7), (47.9, 21.4), (47.9, 23.7), (50.5, 23.8), (50.4, 26.2),
            (53, 26.3), (52.7, 39.6), (50.2, 39.5), (50.1, 42.1), (47.7, 42), (47.4, 52.2), (17.4, 51.7), (17.2, 58), (3.1, 57.7), (2.8, 67.9),
            (-17.9, 67.4), (-18.2, 51.1), (7.4, 51.5), (7.6, 41.5), (27.4, 41.7), (28.2, 7), (43.3, 7)]
    p = [h.part(r(hall), 0, 9.7), h.part(r(front), 0, 5.9), h.part(r(side), 0, 5.9), h.part(s.box(-17, -11.6, -18.5, -14.5), 5.9, 9.7)]
    p += [h.part(s.box(-12.2 + 5 * i, -7.7 + 5 * i, .9 + 5 * j, 5.4 + 5 * j), 9.7, 11.3, 1.6, 'pyramidal') for i in range(8) for j in range(8)]
    # The black block of square panels, stepped, with its row of windows.
    mark = ['...........',
            '..#########',
            '..#########',
            '..#.#.#.###',
            '..#########',
            '###########',
            '###########',
            '#..########',
            '#..########']
    o = front[:5] + side[1:21] + [(-18.2, 51.1), (-33.3, 50.8)]
    return {'o': [r(o)], 'p': p, 'v': 85, 'g': mark}
