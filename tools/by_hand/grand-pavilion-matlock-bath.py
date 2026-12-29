"""The Grand Pavilion, South Parade, Matlock Bath (1910): a pleasure pavilion between the road and the river. A three-storey front
block carries a tall lead dome on a glazed drum; low links join it to two wings under rounded roofs; behind it runs the hall, its
hipped roof topped by a long glazed lantern, with two small domed blocks at its far end.

Date: the pavilion's encyclopedia entry, as quoted by a web search.
Measured: walls, roofs, lantern and dome, from the Environment Agency's open 1 m laser survey (first return), moved 2 m north-west
and 0.4 m back to fit OpenStreetMap's outline (way 80581311). The two do not agree to better than about 2 m, and the plan here is
the survey's. Heights are above South Parade at the front (90 m above sea level); the ground falls 1.2 m behind the hall and then to
the river, and the drawing is level.
Estimated: the height of the drum under the dome and of the wings' eaves, from the front photograph.
Left out: chimneys, clocks and scrolls on the dome, cornices, the bus shelter.

`along` runs along the front to the south-east (bearing 138.2), `out` runs towards the road, metres from h.site's point.
"""


def draw(h):
    s = h.site(138.2, 53.119311, -1.562424)
    part, box = h.part, s.box

    def dome(r, base, top):
        return part(r, base, top, round(top - base, 2), 'dome')
    p = [
        # the hall
        [[box(-10.9, 4.9, -15, 14.5)], 0, 16.6, 4.1, 'hipped', 48.2, 0],
        [[box(-5.1, -.5, -11.8, 11.4)], 13.5, 17.6, 1.1, 'gabled', 48.2, 0],       # lantern along the ridge
        # small domed blocks at the far end
        part(box(-14, -10.9, -12.7, -2.8), 0, 10.5),
        part(box(4.9, 9.2, -13.7, -2.8), 0, 10.5),
        dome(box(-14, -10, -8.3, -4.2), 10.5, 12.5),
        dome(box(5, 9.2, -7.6, -3.8), 10.5, 12.5),
        part(box(9.2, 18.6, -13.8, -2.6), 0, 2.2),                                  # single storey beside the hall
        # the front block and its dome
        part(box(-11.6, 4.9, 12, 22.3), 0, 12.6),
        part(s.circle(-3, 18.5, 4, 24), 12.6, 14.9),
        dome(s.circle(-3, 18.5, 4.2, 24), 14.9, 20.3),
        # links and wings
        part(box(-16.4, -11.6, 11.6, 19.6), 0, 9.6),
        part(box(4.9, 8.3, 11.6, 19.6), 0, 9.6),
        part(box(-25.2, -16.4, 10.9, 20.7), 0, 10.1),
        part(box(8.3, 18, 11.9, 21.7), 0, 10.1),
        dome(box(-25, -16.6, 11.1, 20.5), 10.1, 13.3),
        dome(box(8.5, 17.8, 12.1, 21.5), 10.1, 13.3),
    ]
    outline = s.ring([(-25.2, 10.9), (-16.4, 10.9), (-16.4, 11.6), (-10.9, 11.6), (-10.9, -2.8), (-14, -2.8), (-14, -12.7), (-10.9, -12.7),
                      (-10.9, -15), (4.9, -15), (4.9, -13.8), (18.6, -13.8), (18.6, -2.6), (4.9, -2.6), (4.9, 11.6), (8.3, 11.6), (8.3, 11.9),
                      (18, 11.9), (18, 21.7), (8.3, 21.7), (8.3, 19.6), (4.9, 19.6), (4.9, 22.3), (-11.6, 22.3), (-11.6, 19.6), (-16.4, 19.6),
                      (-16.4, 20.7), (-25.2, 20.7)])
    # The front: the dome on its drum over the tall middle block, the two round-roofed wings.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#.#.#...',
            '..#######..',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '###########',
            '#.###.###.#',
            '#.#.#.#.#.#']
    return {'o': [outline], 'p': p, 'v': 40, 'g': mark}
