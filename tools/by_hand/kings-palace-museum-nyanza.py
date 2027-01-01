"""King's Palace Museum, Nyanza (Rukari): the palace built in 1932 for King Mutara III Rudahigwa, a white one-storey
house on a red plinth, U-shaped round a walled garden, under red hipped roofs, with a veranda along the north front
and a taller flat-topped entrance block with blue piers in the middle of it; and, 60 m to its east, the rebuilt
thatched royal house, a great dome of reed.

The plan of the palace is traced from an Esri aerial picture at zoom 18: OpenStreetMap maps it only as a square that
takes in the garden (way 1125485897, "Nyanza Palace"). The thatched house is OpenStreetMap's circle, 16.6 m across
(way 1243456972); the aerial picture shows the red half-round step before its door, as the photographs do.
Photographs (image search: Dreamstime, Alamy, Getty/Xinhua, captioned King's Palace Museum or Rukari; one from the
air shows both together) give the fronts. No height is published. From a square-on picture of the palace scaled to
its 38 m: eaves about 3.6 m, ridge about 5.3 m, the entrance block about 7.8 m. The thatched house is about half as
high as it is wide: 8.5 m. The garden side of the palace was seen only from the air. The smaller huts are left out.
`along` runs east with the palace front (88 degrees), `out` runs south, to the garden.
"""


def draw(h):
    s = h.site(88, -2.36022, 29.73936)
    part, box = h.part, s.box
    p = [
        # The front wing and the two wings back to the garden.
        part(box(-10, 28, -24.5, -14), 0, 5.3, 1.7, 'hipped'),
        part(box(-10, -5, -16, -4), 0, 5.1, 1.5, 'hipped'),
        part(box(21, 28, -16, 1), 0, 5.3, 1.7, 'hipped'),
        # The entrance block and its steps.
        part(box(3, 11, -28, -21), 0, 7.8),
        part(box(4.5, 9.5, -30, -28), 0, 0.8),
        # The thatched royal house.
        part(s.circle(65.7, 9.3, 8.3), 0, 8.5, 8, 'dome'),
    ]
    mark = ['...........',
            '....###....',
            '....#.#....',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    o = [s.ring([(-10, -24.5), (3, -24.5), (3, -28), (11, -28), (11, -24.5), (28, -24.5), (28, 1), (21, 1), (21, -14),
                 (-5, -14), (-5, -4), (-10, -4)]), s.circle(65.7, 9.3, 8.3)]
    return {'o': o, 'p': p, 'v': 178, 'g': mark}
