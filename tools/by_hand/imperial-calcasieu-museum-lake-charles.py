"""Imperial Calcasieu Museum, 204 West Sallier Street, Lake Charles: a one-storey red brick house of the museum's own under
one large hipped roof, with a colonnaded porch along the west front, and its smaller Annex Gallery behind.

Measured, from the USGS laser scan of 2018 (LA_Sabine_River_Lidar_A3), in metres above the ground at the west front
(5.0 m above sea): the edges of the roofs (within about 0.3 m), the eaves 3.25 and ridge 9, the lower roof at the north-east
corner 5.1, the annex 3.2 and 6. The laser's roof planes give the ridge line to within 0.1 m; the photographs of the front
agree with the slope. OpenStreetMap's two outlines (relation 12602647) lie about 2 m to the west.
Estimated from photographs of the front: the six columns and their spacing, with the entrance path of the aerial as a check;
the porch 2.4 m deep; the walls 0.8 m inside the eaves. The annex is seen only from the air, so its walls are assumed alike.
Left out: shutters, plants, signs, machines and fences.
Seen: the west front in photographs; everything from the air.

`along` runs east (bearing 90), `out` runs south to West Sallier Street.
"""


def draw(h):
    s = h.site(90, 30.2133801, -93.2221646)
    part, box = h.part, s.box

    def roof(ring, base, top, rise):
        return [[ring], base, top, rise, 'hipped', None, 0]

    p = [
        # The walls: the porch is cut out of the south-west corner, the north end stands flush with its columns.
        part(s.ring([(-9.2, -12.1), (7.1, -12.1), (7.1, -14.9), (13, -14.9), (13, 13.8), (-6.6, 13.8), (-6.6, -3.2), (-9.2, -3.2)]), 0, 3.1),
        part(box(-9.4, -6.6, -3.2, 13.8), 0, .15),
        part(box(-9.2, -8.8, -3.2, 13.6), 2.7, 3.1),
        part(box(-8.8, -6.6, 13.2, 13.6), 2.7, 3.1),
        roof(box(-10, 13.8, -12.9, 14.6), 3.1, 9, 5.75),
        roof(box(6.3, 13.8, -15.7, -4), 3.1, 5.1, 1.85),
        # The annex gallery.
        part(box(7.4, 20.5, -39.3, -27.9), 0, 3.05),
        roof(box(6.6, 21.3, -40.1, -27.1), 3.05, 6, 2.8),
    ]
    for i in range(6):
        p.append(part(s.circle(-9, 13.3 - i * 3.2, .2, 12), .15, 2.7))
    outline = s.ring([(-10, -12.9), (6.3, -12.9), (6.3, -15.7), (13.8, -15.7), (13.8, 14.6), (-10, 14.6)])
    annex = box(6.6, 21.3, -40.1, -27.1)
    # The west front: the wide roof over the porch columns.
    mark = ['....###....',
            '..#######..',
            '###########',
            '###########',
            '###.#.#.#.#',
            '###.#.#.#.#',
            '###########']
    return {'o': [outline, annex], 'p': p, 'v': 65, 'g': mark}
