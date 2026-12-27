"""Museo de Arte Espanol Enrique Larreta, Juramento 2291, Belgrano, Buenos Aires (Ernesto Bunge, about 1886; altered about 1916).

The writer's white house: a long single-storey front on Juramento under a hipped tile roof, cut corner, with a scrolled
Spanish pediment over the gate; behind it a glazed hall, then two storeys round a small patio, and on the garden side a
loggia of three horseshoe-like arches with deep eaves. (Architect and dates: the city's page on the museum's history.)

Measured: the outline, from OpenStreetMap (ways 417416619 and 430245942); roofs, terraces, patio and glass pyramid, from
Esri's aerial view turned to the house's axes.
Estimated: all heights, from people and doors in the photographs: front eaves 6.6 m, its ridge 8.1 m, pediment 9.6 m,
loggia eaves 7.2 m and ridge 9.2 m, two-storey blocks 9.4 m, the tiled ring round the patio 10.6 m.
Less sure: the wing at the north-west end (eaves 8 m), seen only from the air and far along the street.
Left out: the garden, its walls, and the open-air theatre at the far corner of the block.
Seen: the Juramento front twice, the loggia from three sides, the two-storey block from the garden, the aerial view.

`along` runs north-west up Vuelta de Obligado, `out` runs north-east along Juramento.
"""


def draw(h):
    s = h.site(323.7, -34.5614 + 12.6 / 111320, -58.4556 - 8.7 / 91680)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape='hipped'):
        p.append([[ring], base, top, rise, shape, None, 0])
    # The front on Juramento: one storey, corner cut, one long tiled roof.
    front = [(0, 0), (-2.7, 2.1), (-3.1, 9.5), (-3.9, 24.2), (2, 24.2), (2, 0)]
    p.append(part(s.ring(front), 0, 6.6))
    roof(s.ring([(.3, -.4), (-3, 1.8), (-3.5, 9.5), (-4.3, 24.6), (2, 24.6), (2, -.4)]), 6.6, 8.1, 1.4)
    # The gate's pediment, stepping up.
    for w, z0, z1 in ((3, 0, 7.4), (2.2, 7.4, 8.3), (1.3, 8.3, 9.2), (.5, 9.2, 9.8)):
        p.append(part(box(-3.8, -2.6, 13.2 - w, 13.2 + w), z0, z1))
    for o in (10.7, 15.7):
        p.append(part(box(-3.5, -2.9, o - .3, o + .3), 7.4, 8.9))
    # The terraces round the glazed hall, and its pyramid of glass.
    p.append(part(box(2, 16.4, 0, 4.5), 0, 6.4))
    p.append(part(box(2, 5.2, 4.5, 21.6), 0, 6.4))
    p.append(part(box(5.2, 20, 15.9, 21.6), 0, 6.4))
    p.append(part(box(3.8, 16.3, 4.5, 15.9), 0, 7.4))
    roof(box(7.6, 16.3, 4.8, 14.9), 7.4, 9.6, 2.1, 'pyramidal')
    # Two storeys: the flat block on the street, the flat block on the garden, each with a tiled coping.
    p.append(part(box(16.7, 35, 0, 5.4), 0, 9.4))
    p.append(part(box(19.8, 34.6, 17.3, 24.1), 0, 9.4))
    for a0, a1, o0, o1 in ((16.7, 35, 0, .5), (19.8, 34.6, 22.6, 24.4), (19.8, 20.6, 17.3, 22.6), (33.9, 34.9, 17.3, 22.6)):
        p.append(part(box(a0, a1, o0, o1), 9.4, 9.9))
    p.append(part(box(16.2, 19.8, 17.3, 24.1), 0, 6.8))
    # The ring round the patio: four tiled ranges, each a ridge between two eaves.
    for a0, a1, o0, o1 in ((30.5, 34.2, 5.4, 17.3), (16.2, 19.9, 5.4, 17.3), (19.9, 30.5, 5.4, 8.4), (19.9, 30.5, 14.6, 17.3)):
        roof(box(a0, a1, o0, o1), 0, 10.6, 1.5, 'gabled')
    # The wing at the north-west end.
    p.append(part(box(35, 51, .4, 9.4), 0, 8))
    roof(box(34.8, 51.4, -.2, 10), 8, 9.9, 1.8)
    # The garden loggia: platform, rooms behind, piers and columns under the arches, deep eaves.
    p.append(part(box(2.6, 16, 21.6, 28), 0, .9))
    p.append(part(box(2.6, 16, 21.6, 25), .9, 7))
    for a0, a1 in ((2.6, 4.2), (14.4, 16)):
        p.append(part(box(a0, a1, 27.4, 28), .9, 5))
    for a in (7.6, 11):
        p.append(part(box(a - .2, a + .2, 27.5, 27.9), .9, 5))
    p.append(part(box(2.6, 16, 27.4, 28), 5, 7))
    for a in (2.6, 15.5):
        p.append(part(box(a, a + .5, 25, 27.4), 5.6, 7))
    p.append(part(box(7, 11.6, 28, 29.6), 0, .5))
    roof(box(1.7, 16.9, 21.2, 29), 7, 9.2, 2)

    outline = s.ring([(0, 0), (51, 0), (51, 10), (34.7, 10), (34.5, 24.1), (16.2, 24.1), (15.9, 28), (2.6, 28), (2, 24.2), (-3.9, 24.2), (-3.1, 9.5), (-2.7, 2.1)])
    # The Juramento front: the scrolled pediment over the gate, tiled roofs either side.
    mark = ['.....#.....',
            '...#.#.#...',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####',
            '#####.#####']
    return {'o': [outline], 'p': p, 'v': 350, 'g': mark}
