"""Museo de Antioquia, Medellin: the former Palacio Municipal on Plaza Botero.

Designed by Martin Rodriguez H. (H. M. Rodriguez e Hijos), winner of the Concejo de Medellin's competition of 1932,
built 1932-1937 and opened on 12 October 1937; Art Deco. The museum moved in from its older seat by the Veracruz church
(now its Ala Experimental) in 2000. It fills the whole block between Carreras 52 (Carabobo) and 53 (Cundinamarca),
Avenida de Greiff and Calle 52; its long front faces east onto Plaza Botero. It is a block of three storeys over a
semi-basement round two square courtyards: brick ranges between stone piers, a flat-topped front range on the plaza,
clay-tile hipped roofs round the courtyards, and in the middle of the front a stone tower over the marble portal,
flanked by two lower stone pylons carrying bronze figures, with an eagle on the tower's attic.

Sources: OpenStreetMap relation 2144703 (the block with both courtyards as inner rings) and way 437323692 (the strip
along Carrera 53 that completes the rectangle), both untagged buildings, one flat height; way 28770080 tags the museum
(wikidata Q2377645). Esri World Imagery (tile hips round both courtyards, a pale flat strip along the plaza front, the
pale tower top between the courtyards, a dark flat roof along most of the west side). Wikimedia Commons photographs:
"2018 Medellin Museo de Antioquia" (the portal, tower and pylons straight on), "Pano Plazo Botero" and
"Plaza Botero-Medellin" (the whole front seen from the metro viaduct). Wikipedia (es) gives the dates, the storeys,
a front of about 84.5 m and a lot of 4,504 m2. The OSM block measures 78.5 by 58 m. No heights are published: parapet
17.5 m, tile ridges 21 m, pylons 19 m, tower 26 m and attic 29 m are estimated from the photographs (the brick
front is about 3.5 times the portal's height; the tower rises about half as high again above it).

Frame: origin at the pin, between the two courtyards; `along` runs north-north-east up the plaza front (bearing 25.5),
`out` runs east-south-east, from Carrera 53 (out -30.7) to the plaza front (out 27.5).
"""


def draw(h):
    s = h.site(25.5)
    P = h.part
    A0, A1 = -38.9, 39.6       # south and north ends
    W, F = -30.7, 27.5         # west side and plaza front
    E, R = 17.5, 21.0          # parapet / eaves, tile ridge (estimates)
    p = []
    # The plaza front: a flat-topped range with its two corners cut.
    p.append(P(s.ring([(A0, 21.0), (39.5, 21.0), (39.5, 25.2), (37.0, F), (-36.2, F), (A0, 25.2)]), 0, E))
    # The west range along Carrera 53, flat and dark in the aerial view.
    p.append(P(s.box(A0, A1, W, -15.3), 0, 16.0))
    # Tile-roofed ranges round the two courtyards (south: along -26.8..-8, north: 8.6..26.6; out -2..14.8).
    for a0, a1, o0, o1 in [
        (A0, -26.8, -15.3, 21.0),      # south range
        (-8.0, 8.6, -15.3, 21.0),      # middle range, between the courtyards
        (26.6, A1, -15.3, 21.0),       # north range
        (-26.8, -8.0, -15.3, -2.2),    # behind the south courtyard
        (8.6, 26.6, -15.3, -2.0),      # behind the north courtyard
        (-26.8, -8.0, 14.8, 21.0),     # in front of the south courtyard
        (8.6, 26.6, 15.0, 21.0),       # in front of the north courtyard
    ]:
        p.append(P(s.box(a0, a1, o0, o1), 0, R, R - E, 'hipped'))
    # The central tower over the portal, and its attic with the eagle.
    p.append(P(s.box(-9.0, 9.0, 12.0, F), 0, 26.0))
    p.append(P(s.box(-6.5, 6.5, 14.5, 25.5), 26.0, 29.0))
    # The two stone pylons either side of it, a little proud of the front.
    for a0, a1 in ((-13.0, -9.0), (9.0, 13.0)):
        p.append(P(s.box(a0, a1, 19.0, F + 0.8), 0, 19.0))
    # The marble portal and its steps.
    p.append(P(s.box(-5.5, 5.5, F, F + 1.2), 0, 6.5))
    p.append(P(s.box(-7.5, 7.5, F, F + 4.0), 0, 1.2))

    o = s.ring([(A0, W), (A1, W), (A1, 21.0), (39.5, 25.2), (37.0, F), (-36.2, F), (A0, 25.2)])
    mark = [
        '....###....',
        '...#####...',
        '...#.#.#...',
        '...#.#.#...',
        '##.#####.##',
        '###########',
        '#.##.#.##.#',
        '###########',
        '#.##.#.##.#',
        '####...####',
        '###########',
    ]
    return {'o': [o], 'p': p, 'v': 295.5, 'g': mark}
