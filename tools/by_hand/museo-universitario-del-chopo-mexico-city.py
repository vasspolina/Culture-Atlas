"""Museo Universitario del Chopo, Calle Dr. Enrique González Martínez 10, Santa María la Ribera, Mexico City.

A prefabricated iron, pressed-brick and glass hall in Jugendstil by Bruno Möhring, made by the Gutehoffnungshütte in
Oberhausen for the Düsseldorf exhibition of 1902, raised here in 1903-1905; a museum of UNAM since 1975, rebuilt inside
by Enrique Norten (TEN Arquitectos) and reopened in 2010.

Sources: OpenStreetMap's outline (way 130819482, tagged with the museum's name), which matches the Esri aerial view
closely; the aerial view (a cross plan: two gabled halls running north-south with their ridges along them, and a taller
transverse nave between them running east-west, with dormers on both slopes, and two tower shadows cast from its east
end); the street photograph on Wikimedia Commons ("Museo Universitario del Chopo.jpeg": the east gable with its great
arched window between two open lattice towers capped by green domes, lower brick halls to either side). Published
(Spanish Wikipedia): side naves 19 m, central nave 32 m, towers 47 m. Estimated: the eaves (13 m on the halls, 22 m on
the nave), the tower sections and the porch, from the photograph's proportions. Only two towers show in the photograph
and in the aerial view (the east pair), so only those are drawn.

`along` runs north (bearing 9.9) up the west wall from the building's south-west corner; `out` runs east, towards the
street; the street front is at out = 22.5, the porch between the towers out to 26.2.
"""


def draw(h):
    s = h.site(9.9, 19.4416203, -99.1568737)
    part = h.part
    p = []
    # The two side halls, north and south, ridges running north-south: 19 m.
    p.append(part(s.box(0, 28.8, 0, 22.7), 0, 19.0, 6.0, 'gabled'))
    p.append(part(s.box(46.7, 78.0, -0.1, 22.4), 0, 19.0, 6.0, 'gabled'))
    # The central nave across them, east to west, its glazed gable on the street: 32 m.
    p.append(part(s.box(28.8, 46.7, -10.3, 22.6), 0, 32.0, 10.0, 'gabled'))
    # The entrance porch between the towers.
    p.append(part(s.box(31.6, 41.1, 22.6, 26.2), 0, 6.5))
    # The two lattice towers at the nave's east corners: shaft, gallery, lantern, green dome, to 47 m.
    for a in (30.2, 42.5):
        o = 24.4
        p.append(part(s.box(a - 1.6, a + 1.6, o - 1.6, o + 1.6), 0, 37.5))
        p.append(part(s.box(a - 2.1, a + 2.1, o - 2.1, o + 2.1), 37.5, 39.5))
        p.append(part(s.circle(a, o, 1.5, 12), 39.5, 42.5))
        p.append(part(s.circle(a, o, 1.9, 16), 42.5, 47.0, 4.5, 'onion'))
    outline = [(0.0, 0.0), (0.1, 22.7), (31.6, 22.5), (31.7, 26.2), (41.1, 26.2), (41.1, 22.6), (78.0, 22.4),
               (77.9, -0.2), (46.7, -0.1), (46.7, -10.4), (28.8, -10.3), (28.8, -0.1)]
    o = s.ring(outline)
    # Its mark: the east front, the arched gable between two domed towers.
    mark = ['#.......#',
            '#...#...#',
            '#..###..#',
            '#.#####.#',
            '#.#...#.#',
            '#.#.#.#.#',
            '#.#.#.#.#',
            '#########',
            '#########']
    # Seen from the street, as in the photograph: the camera looks west at the east gable.
    return {'o': [o], 'p': p, 'v': 280, 'g': mark}
