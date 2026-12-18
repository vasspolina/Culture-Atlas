"""Sudan National Museum, El Neel Avenue, al-Mogran, Khartoum (exhibition hall and entrance pavilion; designed 1957-60,
Alexandre O. Petermuller with El Amin Muddathir, Friedrich Hinkel and Hans Asplund; opened as the national museum 1971).

Sources: the Wikipedia article (a two-storey building), the de Gruyter architecture guide's entry as quoted in search
results (a rectangular two-storey exhibition hall standing on the axis of the entrance), Wikimedia Commons photographs
("SUDAN NATIONAL MUSEUM.JPG" and "Sudan National Museum (8625532907).jpg": the entrance pavilion from Nile Street;
"Nasjonalmuseet i Khartoum (1) (33232788454).jpg" and "(2)": the hall's long north wall with the Tabo colossi), Esri
World Imagery over the site, and OpenStreetMap (way 406943397 for the hall, 406943404 for the pavilion, inside the
museum grounds, way 303334100). No dimension is published. Everything here is measured or estimated: the plan sizes
come from the aerial picture (hall 82 by 34 m, ten bays of about 7.6 m plus a narrower, lower end bay on the west;
a rear block 24 by 18 m on the south; pavilion 34.5 by 11 m with a raised middle 19.4 m wide that stands 3 m
forward). OpenStreetMap draws the hall smaller (72 by 27 m), so the aerial picture is followed and the whole is set
1.5 m south of it, where the pavilion agrees with OpenStreetMap's. Heights are estimated from people and doors in the
photographs: hall walls 11 m, the pilaster fins that rise above them and run across the roof 12.4 m, pavilion wings
4.6 m, its sign block and roof slab 8.2 m.

`along` runs east along Nile Street (bearing 91, the hall's long side); `out` runs south, away from the street. The pin
is 0, 0, about 3 m in front of the hall's north wall.
"""


def draw(h):
    s = h.site(91)
    part = h.part
    p = []
    # The exhibition hall: a plain two-storey box, its west end bay narrower and lower.
    a0, a1, o0, o1 = -25.85, 49.85, 3.25, 37.25
    p.append(part(s.box(a0, a1, o0, o1), 0, 11.0))
    p.append(part(s.box(-31.85, a0, o0, o1), 0, 10.0))
    # The pilaster fins: eleven, one at each bay line, standing out from the long walls and running over the roof.
    bay = (a1 - a0) / 10
    for i in range(11):
        a = a0 + i * bay
        p.append(part(s.box(a - 0.45, a + 0.45, o0 - 0.8, o1 + 0.8), 0, 12.4))
    # The rear block on the south side.
    p.append(part(s.box(-18.7, 5.2, o1, 55.1), 0, 7.0))
    # The entrance pavilion on Nile Street: low brick wings with clerestory windows ...
    p.append(part(s.box(-9.45, 25.05, -59.05, -48.25), 0, 4.6))
    # ... a platform and steps in front of the portico ...
    p.append(part(s.box(0.65, 20.05, -63.5, -59.05), 0, 0.6))
    # ... six columns carrying the raised middle ...
    for i in range(6):
        a = 1.4 + i * (18.0 / 5)
        p.append(part(s.box(a - 0.3, a + 0.3, -61.6, -61.0), 0.6, 4.2))
    # ... the beam over them, the box above with the name on its front, and its overhanging flat roof.
    p.append(part(s.box(0.65, 20.05, -62.0, -48.0), 4.2, 4.8))
    p.append(part(s.box(1.4, 19.3, -61.6, -48.6), 4.8, 7.6))
    p.append(part(s.box(0.65, 20.05, -62.0, -61.0), 4.8, 7.4))
    p.append(part(s.box(0.2, 20.5, -62.4, -47.6), 7.6, 8.2))
    # The ground: the hall with its rear block, and the pavilion.
    hall = s.ring([(-31.85, o0), (a1, o0), (a1, o1), (5.2, o1), (5.2, 55.1), (-18.7, 55.1), (-18.7, o1), (-31.85, o1)])
    pav = s.ring([(-9.45, -48.25), (0.65, -48.25), (0.65, -48.0), (20.05, -48.0), (20.05, -48.25), (25.05, -48.25),
                  (25.05, -59.05), (20.05, -59.05), (20.05, -63.5), (0.65, -63.5), (0.65, -59.05), (-9.45, -59.05)])
    # Its mark: the pavilion from Nile Street, the roof slab over the name, the columns between the low wings.
    mark = ['.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#########.',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # Seen from Nile Street: the camera looks south over the pavilion to the hall.
    return {'o': [hall, pav], 'p': p, 'v': 181, 'g': mark}
