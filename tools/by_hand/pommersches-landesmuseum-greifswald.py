"""Pommersches Landesmuseum, Greifswald: Johann Quistorp's former school round a glazed court, the long gallery building to
the north, the monastery's surviving range and gabled library to the east, and the glass "museum street" that joins them
(Sunder-Plassmann Architekten, 2005). Between range and gallery stands the metal-clad cube of the same office's Galerie der
Romantik, opened in December 2025 (Bauwelt 5.2026).

Measured: plans, eaves and ridges of all the older buildings and the glass hall from the state's open 3D building model
(LoD2, tile 33_394_5994, 2026 edition, CC BY 4.0), which agrees with OpenStreetMap's outline. The cube is in neither: its place is from the
site plan in Bauwelt, its height (9.5 m) scaled from the photograph there against the gap it fills. Estimated: the small
gables' projections, the court's rooflight and the lift of the hall's roof ends.
`along` runs north beside the front on the forecourt (bearing 10.15), `out` runs east; two more frames follow the
gallery and library (96.2) and the monastery range (6.4).
"""


def draw(h):
    lat, lon = 54.0947, 13.3825
    q, g, m, s = h.site(10.15, lat, lon), h.site(96.2, lat, lon), h.site(6.4, lat, lon), h.site(90, lat, lon)
    part = h.part
    ground = lambda pts: s.ring([(e, -n) for e, n in pts])     # metres east and north of the pin
    p = [
        # Quistorp's school: four wings, three storeys, hipped roofs, glass over the court.
        part(q.box(-12.1, 36.1, -11.6, -0.4), 0, 14.8, 4.1, 'hipped'),
        part(q.box(-12.1, 36.1, 5.5, 16.8), 0, 14.8, 4.1, 'hipped'),
        part(q.box(-12.1, -0.8, -6.2, 11.2), 0, 14.8, 4.1, 'gabled'),
        part(q.box(24.7, 36.1, -6.2, 11.2), 0, 14.8, 4.1, 'gabled'),
        part(q.box(-0.8, 24.7, -0.4, 5.5), 0, 10.7),
        part(q.box(0.5, 23.5, 0.8, 4.3), 10.7, 12.0, 1.2, 'gabled'),
        # The gallery to the north: a long range between two pavilions.
        part(g.box(5.4, 46.4, -76.0, -62.5), 0, 14.4, 3.9, 'gabled'),
        part(g.box(0.7, 10.2, -77.1, -61.9), 0, 14.4, 3.8, 'hipped'),
        part(g.box(41.6, 51.1, -77.1, -61.9), 0, 14.4, 3.8, 'hipped'),
        # The glass street, its roof lifting at the south end.
        part(ground([(15.1, -11.3), (25.8, -11.4), (26.0, 1.9), (27.7, 11.0), (31.7, 35.6), (32.3, 38.7), (35.8, 59.0), (27.4, 59.9), (22.8, 32.7),
                     (19.4, 13.6), (17.8, 4.4)]), 0, 10.2),
        part(ground([(20.6, -11.4), (22.8, -11.4), (24.6, 2.0), (28.9, 30.0), (33.0, 58.0), (30.8, 58.4), (26.6, 30.0), (22.4, 2.0)]), 10.2, 10.8),
        part(ground([(21.7, -13.0), (26.6, -13.0), (26.6, -0.5), (23.4, -0.5)]), 10.4, 11.2),
        # The library with its steep brick gable, and the monastery range.
        part(g.box(25.9, 40.6, -14.0, -5.0), 0, 16.8, 5.5, 'gabled'),
        part(m.box(26.8, 52.4, 29.4, 43.2), 0, 12.7, 8.0, 'gabled'),
        part(m.box(14.0, 26.8, 33.2, 43.2), 0, 11.6, 6.9, 'gabled'),
        # The Galerie der Romantik's cube.
        part(ground([(34.6, 49.2), (48.8, 47.9), (49.7, 56.4), (35.6, 58.2)]), 0, 9.5),
    ]
    # The small gables in the middle of each front.
    def gable(box, a0, a1, o0, o1, eave, top, n=3):
        p.append(part(box(a0, a1, o0, o1), 0, eave))
        for i in range(n):
            k = (a1 - a0) / 2 * (i + 0.5) / n
            p.append(part(box(a0 + k, a1 - k, o0, o1), eave + (top - eave) * i / n, eave + (top - eave) * (i + 1) / n))
    gable(q.box, 10.9, 18.1, -12.0, -9.0, 10.8, 13.0)
    gable(q.box, 7.4, 16.9, 14.0, 17.4, 10.8, 13.0)
    gable(lambda a, b, c, d: q.box(c, d, a, b), -1.9, 7.9, -12.5, -9.0, 10.8, 12.8)
    gable(lambda a, b, c, d: q.box(c, d, a, b), -2.6, 7.7, 33.0, 36.5, 10.8, 12.8)
    gable(g.box, 21.9, 30.4, -76.6, -73.0, 10.6, 12.8)
    outline = ground([(-13.6, -10.0), (-4.0, -11.7), (5.6, -13.3), (14.5, -14.8), (15.1, -11.3), (25.8, -11.4), (26.0, 1.9), (41.2, 1.0), (41.3, 9.4),
                      (44.6, 9.0), (46.4, 26.7), (48.8, 47.4), (49.7, 56.4), (57.2, 56.1), (59.1, 71.1), (49.9, 72.1), (49.8, 71.0), (38.5, 72.8),
                      (30.0, 73.7), (18.5, 74.4), (18.7, 75.5), (9.5, 76.5), (7.4, 61.5), (16.7, 60.5), (27.4, 59.9), (22.8, 32.7), (-5.1, 37.5),
                      (-9.5, 12.8)])
    # The front on the forecourt: the hipped roof, the small gable, three rows of windows, the dark portal.
    mark = ['.#########.',
            '####.#.####',
            '###.....###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 110, 'g': mark}
