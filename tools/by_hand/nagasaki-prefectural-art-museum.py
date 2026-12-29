"""Nagasaki Prefectural Art Museum: two buildings on either side of a canal joined by a glazed bridge, by Nihon Sekkei with
Kengo Kuma (built 2003 to 2004, opened April 2005).

The museum building stands east of the canal, the gallery building west of it, with a glass entrance hall under a wide
louvred roof on posts. The heights are published by the museum: museum building 15.6 m, its third storey 22.7 m, gallery
building 15.0 m. The architects' own ground plan and elevation (kkaa.co.jp) give the bridge (underside about 7 m), the
roof over the hall and the lower wings (about 8 m); the outline is OpenStreetMap's, checked against two aerial pictures
(the Geospatial Information Authority of Japan and Esri), which give the upper storeys. The architects' photographs show
the hall from the road, the canal from the north and the south. The exact edges of the third storey and of the terraces are
read from the aerial pictures. The pierced stone screens, the footbridge, the stairs and the roof planting are left out.
`along` runs south (178 degrees), `out` runs west.
"""


def draw(h):
    s = h.site(178, 32.741679, 129.871057)
    p = [
        # East of the canal: the museum building, its third storey half glass, half stone.
        h.part(s.ring([(-49.5, -20.1), (48.2, -20.1), (48.1, 11.7), (40.3, 11.6), (40.4, 15.4), (-33.7, 15.9), (-33.9, 9.8), (-49.3, 10)]), 0, 15.6),
        h.part(s.box(-18, 0, -20.1, -1), 15.6, 22.2),
        h.part(s.box(0, 24, -20.1, -5), 15.6, 22.7),
        # The bridge.
        h.part(s.box(-11, -1.3, 15, 41), 7.2, 15),
        # West of the canal: the gallery building, with lower wings to the west and the south.
        h.part(s.box(-10, 33, 40.4, 59.5), 0, 15),
        h.part(s.box(-10, 33, 59.5, 71.5), 0, 8),
        h.part(s.box(33, 47, 40.4, 71.7), 0, 8),
        # The entrance hall: a glass box under the louvred roof, which reaches beyond it on posts.
        h.part(s.box(-28, -10, 42, 60), 0, 13.9),
        h.part(s.box(-32.5, -10, 40.5, 71), 13.9, 15),
        h.part(s.box(-31.2, -30.6, 69, 69.6), 0, 13.9),
        h.part(s.box(-21.3, -20.7, 69, 69.6), 0, 13.9),
        h.part(s.box(-11.6, -11, 69, 69.6), 8, 13.9),
        h.part(s.box(-31.2, -30.6, 55, 55.6), 0, 13.9),
        h.part(s.box(-31.2, -30.6, 41.5, 42.1), 0, 13.9),
    ]
    east = s.ring([(-49.5, -20.1), (48.2, -20.1), (48.1, 11.7), (40.3, 11.6), (40.4, 15.4), (-1.3, 15.6), (-1.3, 40.4), (47, 40.4), (47, 71.7), (33, 71.5),
                   (-32.5, 71), (-32.5, 40.5), (-11, 40.5), (-11, 15.7), (-33.7, 15.9), (-33.9, 9.8), (-49.3, 10)])
    mark = ['###........',
            '###........',
            '###.#######',
            '###########',
            '###########',
            '####...##.#',
            '####...##.#',
            '####...##.#',
            '####...##.#']
    return {'o': [east], 'p': p, 'v': 145, 'g': mark}
