"""Centro Cultural de Espana en Malabo, Carretera del Aeropuerto, Malabo (opened 15 February 2003: the centre's 2023 plan).

A red-roofed complex round a planted court. The north wing, two storeys of louvred windows, has a tall gabled porch of dark
trusses on four pairs of posts in its middle; a west wing turns down one side. On the side street, a low open pavilion is the
entrance, between two two-storey wings. Behind it are a small court with galleries and the big hall, with a hipped north
end and a cross gable at the south, that looks on the garden over a covered walk.

Measured: the plan from OpenStreetMap (relation 9491863, there under the name of UNED, which the map puts in this same building)
and from Esri's aerial view, whose roofs were shifted 3.7 m east and 2.5 m north to meet it.
Estimated from photographs, by people and fences: wings 6.8 m to the eaves and 8.8 m to the ridge, porch 11.2 m, pavilion 5.3 m,
hall 8.8 m, walks 4.6 m.
Seen: the north front, the entrance, the garden side of the hall, the walks, the aerial view. Not seen: the west and south sides.
Left out: the small roofs in the garden's south-west corner and the shed below the west wing.

`along` runs east and `out` runs south (bearing 90) from a point in the garden, 3.7522 N 8.7731526 E.
"""


def draw(h):
    s = h.site(90, 3.7522 + 2.5 / 111320, 8.7731526 + 3.7 / 111081)
    part = h.part

    def box(x0, x1, y0, y1):          # y counted to the north
        return s.box(x0, x1, -y1, -y0)

    def block(x0, x1, y0, y1, eave, ridge, shape, over=0.7):
        return [part(box(x0, x1, y0, y1), 0, eave), part(box(x0 - over, x1 + over, y0 - over, y1 + over), eave, ridge, ridge - eave, shape)]
    p = []
    # North wing in two lengths, west wing, and the wing on the side street.
    p += block(-38.3, -4, 20.2, 29.3, 6.8, 8.8, 'gabled')
    p += block(8, 33.3, 20.2, 29.3, 6.8, 8.8, 'gabled')
    p += block(-38.3, -29, 6.7, 29.3, 6.8, 8.8, 'gabled')
    p += block(24, 33.3, 8.6, 29.3, 6.8, 8.8, 'gabled')
    # The porch: its hall, the posts, the truss in the middle, the high gable.
    p.append(part(box(-3.6, 7.6, 18.3, 30.2), 0, 8.4))
    p.append(part(box(-4.8, 8.8, 17.6, 33.4), 8.4, 11.2, 2.8, 'gabled'))
    p.append(part(box(-3.6, 7.6, 31.9, 32.7), 6.3, 7.0))
    for x in (-3.6, 0, 3.2, 6.8):
        p.append(part(box(x, x + 0.8, 31.9, 32.7), 0, 8.4))
    # The entrance pavilion and the two-storey wing south of it.
    p.append(part(box(24, 32.6, -1.6, 7), 3.4, 3.9))
    p.append(part(box(23.2, 34.2, -2.6, 8), 3.9, 5.3, 1.4, 'hipped'))
    for x in (30.6, 31.8):
        for y in (-1.6, 1.2, 3.4, 6.2):
            p.append(part(box(x, x + 0.8, y, y + 0.8), 0, 3.4))
    p.append(part(box(24, 25, -1.6, 7), 0, 3.4))
    p += block(23.4, 32.4, -16.3, -3.8, 6.6, 8.6, 'hipped')
    # The covered walks round the small court and along the garden.
    for x0, x1, y0, y1 in ((4.6, 10, -26, 18.3), (18.8, 23.4, -16.3, 20.2), (10, 18.8, 0, 4.4)):
        p.append(part(box(x0, x1, y0, y1), 3.4, 4.4))
    for k in range(12):
        y = -25.4 + k * 3.75
        p.append(part(box(4.7, 5.3, y, y + 0.6), 0, 3.4))
    p.append(part(box(8.6, 9.6, 0, 18.3), 0, 3.4))
    p.append(part(box(19.6, 20.6, 0, 18.3), 0, 3.4))
    # The hall and the cross gable at its south end.
    p += block(8.6, 21.4, -26, -0.6, 6.4, 8.8, 'hipped')
    p += block(5.2, 23, -33.2, -25.2, 6.4, 8.8, 'gabled')
    outline = s.ring([(x, -y) for x, y in [
        (-38.3, 29.3), (-4, 29.3), (-4, 32.7), (8, 32.7), (8, 29.3), (33.3, 29.3), (33.3, -16.3), (23.4, -16.3), (23, -33.2),
        (5.2, -33.2), (4.6, -26), (4.6, 18.3), (-4, 20.2), (-29, 20.2), (-29, 6.7), (-38.3, 6.7)]])
    # Its mark: the trussed porch between the two wings.
    mark = ['.....#.....',
            '...##.##...',
            '..#.###.#..',
            '.#..#.#..#.',
            '###########',
            '##.#.#.#.##',
            '#..#.#.#..#',
            '##.#.#.#.##',
            '#..#.#.#..#',
            '###########']
    # From the airport road, a little to the left of the porch: the camera looks south and slightly west.
    return {'o': [outline], 'p': p, 'v': 200, 'g': mark}
