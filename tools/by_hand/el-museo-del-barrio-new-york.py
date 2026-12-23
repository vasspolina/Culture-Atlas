"""El Museo del Barrio, 1230 Fifth Avenue, New York: the Heckscher Foundation for Children building (Maynicke &
Franke, 1921-22, built for August and Anna Heckscher; El Museo's home since 1977, alongside other tenants).

The record is a museum organisation and El Museo is one tenant of the building, though the main one, with its own
front, galleries and El Teatro (the old Heckscher Theater); by the organisation rule the whole building it stands in
is drawn, as for the American Folk Art Museum. It fills the Fifth Avenue block front from 104th to 105th Street,
across 104th Street from the Museum of the City of New York (drawn separately; the two do not touch).

A U of brown brick on a pale rusticated ground storey, open to the avenue: two wings run out to the avenue, a paved
forecourt lies between them, and the glazed museum entrance is set into the ground storey of the main block behind.
Seven storeys, the top one with arched windows under the main cornice. On the roofs of the wings and along the front
of the main block stand the barrel-vaulted steel cages of the old rooftop playgrounds. Behind the main block, two
taller brick penthouse blocks with a water tank and chimneys rise above the cornice; the rear wings are cut by two
light courts open to the east.

Sources: OpenStreetMap way 271274003 ('El Museo Del Barrio', 1230 5th Avenue, height 38.0 m), kept as the outline;
Wikimedia Commons "El Museo del Barrio's exterior.jpg" (a raised view from Fifth Avenue: storeys, wings, forecourt,
cages, the penthouses behind); Esri World Imagery (the cages on the wing roofs, the penthouse blocks, the light courts);
6tocelebrate.org (architects and date); Commercial Observer (theater of 1922). Published: the outline and the 38 m
maximum (taken as the water tank on the taller penthouse). Estimated from the photograph: the ground storey 5.5 m,
the main cornice 27 m and parapet 28 m, the playground cages to 31.5 m, the penthouses 35 and 33.5 m, the low rear
section (over the theater) 20 m, the forecourt 1 m; the penthouses' plan is read from the aerial view only roughly.

Frame: the site sits at the corner of Fifth Avenue and 104th Street; `along` runs up the avenue (bearing 28.6, as in
museum-of-the-city-of-new-york.py), `out` runs east, away from the avenue. 105th Street is at along = 61.8.
"""


def draw(h):
    s = h.site(28.6, 40.7929857, -73.9518624)
    part = h.part
    p = []
    # The pale ground storey under the whole U, and the brick storeys above it.
    for a0, a1, o0, o1 in ((0, 19.0, 0, 20.0), (43.0, 61.8, 0, 20.0),          # the wings out to the avenue
                           (0, 61.8, 20.0, 37.2),                              # the main block
                           (0, 15.1, 37.2, 56.0), (46.0, 61.5, 37.3, 56.4)):    # the rear wings by the light courts
        p.append(part(s.box(a0, a1, o0, o1), 0, 5.5))
        p.append(part(s.box(a0, a1, o0, o1), 5.5, 27.0))
        p.append(part(s.box(a0 + 0.3, a1 - 0.3, o0 + 0.3, o1 - 0.3), 27.0, 28.0))   # cornice and parapet
    # The rear centre between the light courts: lower, over the theater.
    p.append(part(s.box(20.2, 40.9, 37.2, 61.2), 0, 20.0))
    # The forecourt between the wings, a step up from the pavement, and the glazed entrance in the main block's front.
    p.append(part(s.box(19.0, 43.0, 0.5, 20.0), 0, 1.0))
    p.append(part(s.box(22.0, 40.0, 18.5, 20.0), 1.0, 5.0))
    # The rooftop playground cages: barrel vaults over the two wings, and along the main block's front.
    p.append(part(s.box(1.0, 18.0, 1.0, 54.0), 28.0, 31.5, 3.0, 'round'))
    p.append(part(s.box(44.0, 60.8, 1.0, 54.0), 28.0, 31.5, 3.0, 'round'))
    q = part(s.box(18.0, 44.0, 21.0, 29.0), 28.0, 31.0, 2.5, 'round')
    q[6] = 1
    p.append(q)
    # The brick penthouse blocks behind, a water tank on the taller one, a chimney on the other.
    p.append(part(s.box(20.5, 31.5, 29.0, 47.0), 20.0, 35.0))
    p.append(part(s.box(33.5, 41.0, 37.5, 52.0), 20.0, 33.5))
    p.append(part(s.circle(25.0, 40.0, 1.8, 12), 35.0, 38.0, 1.0, 'cone'))
    p.append(part(s.box(38.5, 40.0, 49.0, 50.5), 33.5, 36.0))
    # The ground it covers, as OpenStreetMap outlines it (the forecourt left open).
    o = [(-73.9511119, 40.7928813), (-73.9513594, 40.7929858), (-73.9513889, 40.7929453), (-73.9511929, 40.7928626),
         (-73.951282, 40.7927408), (-73.9518624, 40.7929857), (-73.9517529, 40.7931356), (-73.9515477, 40.793049),
         (-73.9514102, 40.7932372), (-73.9516154, 40.7933238), (-73.9515072, 40.7934717), (-73.9509268, 40.7932268),
         (-73.9510151, 40.793106), (-73.9512111, 40.7931887), (-73.9512405, 40.7931485), (-73.9509932, 40.7930441),
         (-73.9510758, 40.7929303)]
    o = [[x, y] for x, y in o]
    # Its mark: the U from the avenue, the cages on the wings, the penthouse behind, the entrance in the forecourt.
    mark = ['....###....',
            '.###.#.###.',
            '###########',
            '###.....###',
            '###.###.###',
            '###.###.###',
            '###.###.###',
            '###.#.#.###',
            '###########']
    # Seen from Fifth Avenue, as in the photograph: the camera looks east-south-east into the forecourt.
    return {'o': [o + [o[0]]], 'p': p, 'v': 119, 'g': mark}
