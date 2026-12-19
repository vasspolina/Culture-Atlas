"""GES-2 House of Culture, Bolotnaya Embankment 15, Moscow (the tram power station GES-2, Vasily Bashkirov, 1904 to
1910; converted by Renzo Piano Building Workshop for the V-A-C Foundation, 2015 to 2021, opened December 2021).

There is no mapped file for this record, and its pin lies about 290 m west of the building, by the Patriarshy Bridge.
The outline is OpenStreetMap's multipolygon 'ГЭС-2' (relation 13573685), which is the two buildings 15 к1 (the hall,
52 m deep) and 15 к2 (a 13 m strip along the garden side) together; the positions of the four chimneys are OSM's
chimney nodes. Published figures (rpbw.com, e-architect, designboom, ru.wikipedia): four steel chimneys 70 m high,
standing where the four brick chimneys stood; a central nave 23 m high; a glass and photovoltaic roof. From the outline:
the building is 102 m along the Vodootvodny Canal and 65 m deep. Measured from RPBW's cross and long sections and the
frontal photographs of the canal and garden fronts (designboom, December 2021), all estimates: the canal front and the
garden front about 14 m to the cornice, with a round-topped gable over the middle bay and over a bay near each end;
the two corner blocks on the canal about 14 m with hipped roofs to about 19 m; the canal hall about 14 m deep behind the
front; the nave 20 m wide, walls 17 m, ridge 23 m, the whole length; the aisles either side at about 15.5 m; the
rebuilt clock tower on the north-east corner block, about 6 m square, to 30 m, with a spire to about 43 m. The OSM
chimney nodes sit some 7 m south-west of the middle of the fronts, where the photographs and sections put the
chimneys; they are drawn on the middle line, 4 m apart in each pair, the pairs 22 m apart across the nave as mapped.
The low auditorium box outside the garden front at its north-east end is left out (not mapped).
`along` runs north-east along the canal front from the south corner (bearing 39.4); `out` runs south-east, towards
the canal, so the building lies at negative `out`.
"""


def draw(h):
    part = h.part
    s = h.site(39.4, 55.7422058, 37.6127401)
    L = 102.0
    p = []
    # The canal front: the corner blocks project to the building line; the hall between them stands 6 m back.
    p.append(part(s.box(0, 13.6, -20, 0), 0, 19.0, 5.0, 'hipped'))
    p.append(part(s.box(86.9, L, -25, 0), 0, 19.0, 5.0, 'hipped'))
    p.append(part(s.box(13.6, 86.9, -20, -6.2), 0, 17.0, 3.0, 'gabled'))
    # Round-topped gables over the middle bay and a bay near each end.
    for a in (27.6, 50.6, 73.6):
        p.append(part(s.box(a - 4, a + 4, -7.2, -6.2), 13.5, 16.0, 2.0, 'round'))
    # The boiler hall: the nave down the middle, the whole length, with an aisle either side.
    p.append(part(s.box(0, L, -35, -20), 0, 15.5))
    p.append(part(s.box(0, L, -65, -55), 0, 15.5))
    p.append(part(s.box(0, L, -55, -35), 0, 23.0, 6.0, 'gabled'))
    # The gables over the middle of the garden front, as on the canal.
    for a in (27.6, 50.6, 73.6):
        p.append(part(s.box(a - 4, a + 4, -65, -64), 13.5, 16.0, 2.0, 'round'))
    # The clock tower on the north-east corner block, and its spire.
    p.append(part(s.box(89.0, 95.0, -20, -14), 0, 30.0))
    p.append(part(s.box(89.5, 94.5, -19.5, -14.5), 30.0, 43.0, 13.0, 'pyramidal'))
    # The four blue chimneys, in two pairs either side of the nave.
    for a in (49.0, 53.0):
        for o in (-33.6, -56.0):
            p.append(part(s.circle(a, o, 1.2, 16), 0, 70.0))
    # The outline: OpenStreetMap's 'ГЭС-2' multipolygon (relation 13573685).
    o = [[[37.613116, 55.743203], [37.613124, 55.743208], [37.61378, 55.742917], [37.613679, 55.742844],
          [37.613668, 55.742849], [37.613615, 55.742812], [37.613547, 55.742842], [37.613597, 55.742878],
          [37.613578, 55.742886], [37.61313, 55.742565], [37.612805, 55.742333], [37.612874, 55.742302],
          [37.61274, 55.742206], [37.612285, 55.742407], [37.612277, 55.742401], [37.612244, 55.742415],
          [37.612263, 55.742429], [37.612153, 55.742478], [37.612134, 55.742465], [37.612105, 55.742478],
          [37.612121, 55.74249], [37.611959, 55.742561], [37.612952, 55.743275], [37.613116, 55.743203]]]
    # Its mark: the canal front with its three gables, the two chimney pipes in the middle, the spired tower at right.
    mark = ['....##.....',
            '....##.....',
            '....##.....',
            '....##...#.',
            '....##...#.',
            '....##..###',
            '....##..###',
            '.#########.',
            '###########',
            '#.#.###.#.#',
            '###########']
    # Seen from across the Vodootvodny Canal: the camera looks north-west, square to the canal front.
    return {'o': o, 'p': p, 'v': 309, 'g': mark}
