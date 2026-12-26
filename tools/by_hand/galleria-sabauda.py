"""Galleria Sabauda, Turin: the Manica Nuova, the new wing of the Royal Palace by Emilio Stramucci (late 19th to early
20th century), the gallery's seat since 2014 (Italian Wikipedia). The wing only: the palace it joins at its south end is
another building and is not drawn here.

The plan, with its shallow projections, is OpenStreetMap's. The height is an estimate: 20 m to the eaves, scaled from the
17 m middle projection in a photograph taken square to the garden front (Galleria Sabauda dai Giardini Reali.jpg,
Wikimedia Commons); the garden front was also seen end to end in Torino - Palazzo Reale 0512.jpg. The hipped stone roof
is laid out from Esri's aerial photograph and its rise is an estimate. The west side was seen only from above.
`along` runs from the palace to the north-north-east (bearing 25.2), `out` runs towards the Royal Gardens.
"""


def draw(h):
    s = h.site(25.2, 45.0741, 7.6861)
    b, part = s.box, h.part
    p = [
        # The long body: stone ground floor, brick floors, cornice, roof.
        part(b(-56.0, 60.2, -8.4, 11.8), 0, 19.4),
        part(b(-56.6, 60.8, -8.5, 11.9), 0, 8.4),
        part(b(-56.9, 61.1, -9.2, 12.6), 19.4, 20.2),
        part(b(-56.6, 60.8, -9.0, 12.4), 20.2, 24.4, 4.2, 'hipped'),
        # The projections at both ends and in the middle, on the garden side and on the west.
        part(b(-51.0, -45.4, 11.6, 13.0), 0, 19.8),
        part(b(-56.0, -40.6, 11.6, 12.6), 0, 19.8),
        part(b(-56.4, -40.2, 11.4, 13.6), 19.8, 20.8),
        part(b(-6.5, 10.6, 11.6, 12.6), 0, 19.8),
        part(b(-5.5, 9.9, 12.4, 13.3), 0, 19.8),
        part(b(-7.0, 11.1, 11.4, 14.0), 19.8, 20.8),
        part(b(43.9, 59.8, 11.6, 12.4), 0, 19.8),
        part(b(43.5, 60.4, 11.4, 13.4), 19.8, 20.8),
        part(b(-56.0, -40.5, -9.0, -8.2), 0, 19.8),
        part(b(-56.4, -40.1, -9.8, -8.0), 19.8, 20.8),
        part(b(-5.8, 10.2, -9.6, -8.2), 0, 19.8),
        part(b(-6.2, 10.6, -10.2, -8.0), 19.8, 20.8),
        part(b(44.8, 60.2, -9.6, -8.2), 0, 19.8),
        part(b(44.4, 60.6, -10.2, -8.0), 19.8, 20.8),
        # The low roofs of the projections, running into the main one.
        part(b(-55.8, -41.0, 2.0, 13.0), 20.8, 23.0, 2.2, 'hipped'),
        part(b(-6.4, 10.4, 2.0, 13.4), 20.8, 23.0, 2.2, 'hipped'),
        part(b(44.0, 59.8, 2.0, 12.8), 20.8, 23.0, 2.2, 'hipped'),
        # The entrance on the gardens: the porch with a balcony over it. Small porch at the west middle.
        part(b(-0.8, 5.1, 13.2, 14.6), 0, 8.4),
        part(b(-0.8, 5.1, 14.4, 14.7), 8.4, 9.5),
        part(b(-0.9, 5.0, -10.6, -9.4), 0, 8.4),
        # The long glazed strip along the ridge, and chimneys on the garden side.
        part(b(-43.0, 36.0, 0.9, 2.3), 23.2, 24.6),
        part(b(-22.0, -20.0, 5.0, 6.2), 21.4, 24.2),
        part(b(26.0, 28.0, 5.0, 6.2), 21.4, 24.2),
        part(b(38.0, 40.0, 5.0, 6.2), 21.4, 24.2),
    ]
    outline = s.ring([(-56.0, -8.7), (-40.5, -8.8), (-40.5, -8.2), (-6.4, -8.3), (-5.8, -9.5), (-0.9, -9.5), (-0.9, -10.6), (5.0, -10.6),
                      (5.0, -9.6), (10.2, -9.6), (10.6, -8.3), (44.8, -8.5), (44.8, -9.6), (60.2, -9.1), (59.5, 12.2), (43.9, 12.2), (43.9, 11.8),
                      (10.6, 11.8), (9.9, 13.3), (5.1, 13.3), (5.1, 14.2), (-0.8, 14.2), (-0.8, 13.3), (-5.5, 13.3), (-6.5, 11.8), (-40.6, 11.7),
                      (-40.6, 12.6), (-56.0, 12.6)])
    # The garden front: three floors of windows, the arched door and window in the middle projection.
    mark = ['...#####...',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###.#.#.###']
    return {'o': [outline], 'p': p, 'v': 295, 'g': mark}
