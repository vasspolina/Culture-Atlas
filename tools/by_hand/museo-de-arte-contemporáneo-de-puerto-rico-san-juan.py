"""Museo de Arte Contemporáneo de Puerto Rico, Avenida Juan Ponce de León at Avenida Roberto H. Todd, Santurce,
San Juan. The museum fills the Rafael M. de Labra building, built about 1916-18 as a public high school (architect
Adrian C. Finlayson, for the Paul G. Miller programme of urban schools; Georgian revival; National Register 1987) and
restored for the museum by Otto Reyes Casanova, 1995-2002, when its open courtyard was roofed in glass.

The building is red brick with white trim, built round a square courtyard under low hipped roofs of green metal. The
front faces north-east onto Ponce de León: a one-storey arcade between two end pavilions of two storeys, each with a
temple front of four columns under a pediment. The side and rear ranges are two storeys, with arcaded galleries of
round arches on both floors facing the courtyard. Over the courtyard a glass roof on a steel space frame stands on
round columns, above the roofs of the ranges.

Sources: OpenStreetMap way 60472481 "Museo de Arte Contemporáneo de Puerto Rico" (a plain 43 by 37.5 m rectangle,
tagged one level, 9 m; used as the outline and the frame). The Esri World Imagery aerial (z19) shows the green hipped
ranges, the narrow front range, the pavilion corners standing slightly forward, and the glass roof's flat top over
the court. Photographs seen: Wikimedia Commons "Mac-puertorico-min.jpg" (the front, the east pavilion's portico and
the arcade, the glass roof above it) and "Museo de Arte Contemporáneo de Puerto Rico.jpg" (the courtyard under the
space frame, the one-storey front range and a two-storey side range). Published: the plan size (from OpenStreetMap).
Estimated: every height and range depth. Two storeys on a raised base give eaves of 10.5 m and roofs of 13 m; the
front arcade 6 m eaves; the pediments 14 m; the glass roof 14.5 to 17.5 m, from how high it stands over the
two-storey gallery in the courtyard photograph. Range depths are read off the aerial: front 7 m, the others 10 m.

Frame: h.site(129) at the north corner of the outline (18.4503089, -66.0744437): `along` runs south-east along the
front on Ponce de León, from the north corner (along 0) to the east corner (along 43); `out` runs south-west into
the building, from the front (out 0) to the rear (out 37.5), in metres.
"""

LAT, LON = 18.4503089, -66.0744437


def draw(h):
    s = h.site(129, LAT, LON)
    part = h.part
    p = []
    # The end pavilions on the front: two storeys, gabled so the pediment faces the avenue, standing 1.5 m forward.
    for a0, a1 in ((0, 10), (33, 43)):
        p.append(part(s.box(a0, a1, -1.5, 11), 0, 14.0, 3.5, 'gabled'))
    # Their porticoes: four columns each, under the pediment.
    for a0 in (0, 33):
        for i in range(4):
            p.append(part(s.circle(a0 + 1.2 + i * 2.53, -2.6, 0.45, 12), 0, 10.5))
    # The front range between them: a one-storey arcade.
    p.append(part(s.box(10, 33, 0, 7), 0, 7.5, 1.5, 'hipped'))
    # The side ranges, behind the pavilions, and the rear range: two storeys under hipped roofs.
    p.append(part(s.box(0, 10, 11, 37.5), 0, 13.0, 2.5, 'hipped'))
    p.append(part(s.box(33, 43, 11, 37.5), 0, 13.0, 2.5, 'hipped'))
    p.append(part(s.box(10, 33, 27.5, 37.5), 0, 13.0, 2.5, 'hipped'))
    # The courtyard floor, a step above the street, and the glass roof's columns.
    p.append(part(s.box(10, 33, 7, 27.5), 0, 1.0))
    for a, o in ((12.5, 9.5), (30.5, 9.5), (12.5, 25), (30.5, 25)):
        p.append(part(s.circle(a, o, 0.35, 12), 1.0, 14.5))
    # The glass roof on its space frame, over the court and the inner slopes of the ranges.
    p.append(part(s.box(8, 35, 5, 29.5), 14.5, 17.5, 2.0, 'hipped'))
    # The ground the building covers: OpenStreetMap's outline, with the pavilions' fronts.
    o = s.ring([(0, -1.5), (10, -1.5), (10, 0), (33, 0), (33, -1.5), (43, -1.5), (43, 37.5), (0, 37.5)])
    # Its mark: the front, two pedimented pavilions and the arcade between, the glass roof above.
    mark = ['....###....',
            '.#.#####.#.',
            '###.....###',
            '#.#.....#.#',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Ponce de León: the front faces north-east, so the camera looks south-west.
    return {'o': [o], 'p': p, 'v': 219, 'g': mark}
