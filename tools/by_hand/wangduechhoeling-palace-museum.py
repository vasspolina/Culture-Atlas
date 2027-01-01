"""Wangduechhoeling Palace Museum, Jakar, Bumthang: the palace built in 1857 for Trongsa Penlop Jigme Namgyel, restored
by the Bhutan Foundation and opened as a museum in 2024. A two-storey range round a court (the shabkhor), its corners
raised a little, and the tall utse standing in the middle of the court.

The place and the plan are OpenStreetMap's (way 971126249, named for the palace: 51 by 43 m, long sides on bearing 62);
Esri World Imagery is too coarse here to add anything. The massing comes from photographs: a drone view from the south
corner and a front view (Rubin Museum partnership page, Daily Bhutan), a view from the east (Rinchenling resort page)
and the utse from the court (The Bhutanese). Nothing is published for the heights. Read from the photographs by
counting storeys against doors: range eaves 6.6 m (two storeys), corner pavilions 8.2, utse eaves 13.2 (four storeys)
with a small raised roof above. Estimated: the size of the utse (13 by 11 m, from the court left round it in the
drone view; OpenStreetMap draws it 19 by 15, joined to the front range, which the photographs do not show), and the
fourth (west) corner pavilion, drawn like the three that are seen. The ranges are 11.5 m deep, as mapped.

`along` runs with the front (bearing 62, east-north-east), `out` runs to the front, south-south-east, from the pin.
"""


def draw(h):
    s = h.site(62)
    p = []

    def add(a0, a1, o0, o1, z0, z1, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), z0, z1, roof, shape))

    A0, A1, O0, O1, d = -26.8, 24.5, -23.1, 19.9, 11.5
    # The four ranges: white ground floor and timber upper floor under low roofs with wide eaves.
    for a0, a1, o0, o1 in ((A0, A1, O1 - d, O1), (A0, A1, O0, O0 + d), (A0, A0 + d, O0, O1), (A1 - d, A1, O0, O1)):
        add(a0, a1, o0, o1, 0, 6.6)
        add(a0 - 1, a1 + 1, o0 - 1, o1 + 1, 6.6, 8.1, 1.5, 'hipped')
    # The corners, half a storey higher.
    for a in (A0, A1 - d - 1):
        for o in (O0, O1 - d - 1):
            add(a, a + d + 1, o, o + d + 1, 0, 8.2)
            add(a - 1.1, a + d + 2.1, o - 1.1, o + d + 2.1, 8.2, 9.8, 1.6, 'hipped')
    # The utse in the court, its walls drawing in as they rise, and the raised roof on top.
    add(-7.7, 5.3, -7.1, 3.9, 0, 5)
    add(-7.4, 5, -6.8, 3.6, 5, 13.2)
    add(-9.2, 6.8, -8.6, 5.4, 13.2, 14.7, 1.5, 'hipped')
    add(-4.2, 1.8, -4.1, .9, 14.2, 15.3)
    add(-5.7, 3.3, -5.6, 2.4, 15.3, 16.5, 1.2, 'hipped')

    outline = [s.box(A0, A1, O0, O1)]
    # The utse with its two roofs above the long front and its raised corners.
    mark = ['....###....',
            '..#######..',
            '...#####...',
            '...#####...',
            '###.###.###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '####.######']
    return {'o': outline, 'p': p, 'v': 332, 'g': mark}
