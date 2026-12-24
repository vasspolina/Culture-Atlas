"""Fundación Casa Wabi, Carretera Federal 200 km 113, west of Puerto Escondido, Oaxaca (Tadao Ando, 2014).

Founded by the artist Bosco Sodi; associate architects BAAQ'. Not mapped in OpenStreetMap (no building there, nothing
named Wabi), so it is laid out from Esri World Imagery (zoom 18, about 0.57 m a pixel) and placed by the Apple Maps
point for Casa Wabi (15.939034, -97.269987), which falls on the long wall, next to Hotel Escondido (same km 113 address).
Photographs: Dezeen, 14 Jan 2016 (Edmund Sumner and others): the bare wall from the land side, the row of square guest
houses with pyramidal palapa roofs on the sea side, the big hipped palapa over the central pavilion seen up the pool
axis from the beach, the raised concrete gallery with its long window.
Published: the wall, 312 m long and 3.6 m high, parallel to the beach (Ando's text, Dezeen and ArchEyes).
Estimated from the aerial view: every plan position and size (to a metre or two); estimated from the photographs: the
guest houses' 3.2 m walls and 7.5 m palapa peaks, the central palapa's eaves at 3.6 m and ridge at 9 m, the gallery's
top at 7 m. The pool, the brick-grid installation to the east and the later pavilions (Siza, Kuma) are left out.
`along` runs with the wall, east-south-east from its west end (bearing 103); `out` runs toward the sea (south-south-west).
"""


def draw(h):
    s = h.site(103, 15.939522, -97.271447)    # the west end of the wall
    part = h.part
    p = []
    # The wall: 312 m by 3.6 m, about 0.6 m thick, the spine of the whole place.
    p.append(part(s.box(0, 312, -5.6, -5.0), 0, 3.6))
    # The guest houses on the sea side at the west end: square concrete rooms under pyramidal palapas.
    for a in (9, 21, 33, 45, 57, 69, 105):
        p.append(part(s.box(a, a + 8, 6, 14), 0, 3.2))
        p.append(part(s.box(a - 1, a + 9, 5, 15), 3.2, 7.5, 4.3, 'pyramidal'))
    # The central pavilion: an open room under a long hipped palapa, where the pool axis meets the wall.
    p.append(part(s.box(136, 186, 0, 17), 0, 3.6))
    p.append(part(s.box(134, 188, -1.5, 18.5), 3.6, 9.0, 5.4, 'hipped'))
    # The gallery wing east of it, on the land side of the axis: a long flat concrete volume raised on piers.
    p.append(part(s.box(205, 296, -4.4, 9.5), 0, 2.6))
    p.append(part(s.box(204, 296, -4.4, 10.0), 2.6, 7.0))
    # The house at the east end: a square pavilion under a broad hipped palapa.
    p.append(part(s.box(302, 332, 9, 32), 0, 3.6))
    p.append(part(s.box(300, 334, 7.5, 33.5), 3.6, 9.0, 5.4, 'hipped'))
    # Two low buildings standing behind the wall on the land side (library and studio, as the aerial view shows them).
    p.append(part(s.box(28, 62, -46, -37), 0, 4.0))
    p.append(part(s.box(178, 200, -48, -33), 0, 4.5))
    # The ground it covers: the strip of the wall and the pavilions along it.
    o = s.ring([(0, -5.6), (312, -5.6), (312, 7.5), (334, 7.5), (334, 33.5), (300, 33.5), (300, 10), (188, 10),
                (188, 18.5), (134, 18.5), (134, -1.5), (115, -1.5), (115, 15), (0, 15)])
    # Its mark: the long wall with the palapa roofs standing over it.
    mark = ['...........',
            '...........',
            '...........',
            '......#....',
            '.#.#.###...',
            '###########',
            '###########',
            '...........']
    # Seen from the beach, as the pool-axis photographs are: the camera looks north-north-east over the palapas to the wall.
    return {'o': [o], 'p': p, 'v': 13, 'g': mark}
