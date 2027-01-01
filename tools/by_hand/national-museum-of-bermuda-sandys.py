"""National Museum of Bermuda, the Keep, Royal Naval Dockyard, Sandys: the museum fills the Keep fort; the pin
stands on Commissioner's House (Edward Holl, 1823-27, the cast-iron-framed house on the fort's highest ground,
restored by the museum and reopened in 2000), and that house with its service ranges is what is drawn. The house is
a block of three floors, stone below and two floors of verandahs on iron posts above, under one low hipped roof with
wide eaves; two lower ranges stand behind it round a narrow court. The other museum buildings in the Keep yard
(Queen's Exhibition Hall, Shifting House, Boatloft) and the ramparts are left to the map.

The ground is OpenStreetMap's way 183597764 ("Commisioner's House"), squared; Esri World Imagery shows the same
plan about 8 m further east, which is within what that picture can be off. The house comes from aerial and harbour
photographs captioned as the museum and Commissioner's House (Alamy, Dreamstime, thevendry.com). Nothing was found
published for the heights. Read from the photographs: three floors to the eaves, 12.5 m, the verandah floors at 3.8
and 8.2 m. Estimated: the roof's rise (3 m), the depth of the verandahs (3 m), and the two ranges behind (7 m to the
eaves under gables on the west, 8.5 m on the north), each seen in one distant view only.

`along` runs with the house's south-west front (bearing 118.8, east-south-east), `out` runs out from that front,
south-south-west; both from the front's west corner.
"""


def draw(h):
    lat, lon = h.pin
    s = h.site(118.8, lat + 6.7 / 111320, lon - 13.4 / 94070)
    p = []

    def add(a0, a1, o0, o1, z0, z1, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), z0, z1, roof, shape))

    A, D, V = 32.5, -30.1, 3.0
    # The house: the stone floor, the core behind the verandahs, the upper verandah floor, the roof over all.
    add(0, A, D, 0, 0, 3.8)
    add(V, A - V, D + V, -V, 3.8, 12.5)
    add(0, A, D, 0, 8.0, 8.3)
    add(-.6, A + .6, D - .6, .6, 12.5, 15.5, 3.0, 'hipped')
    n = 7
    posts = [(A * i / n, 0) for i in range(n + 1)] + [(A * i / n, D) for i in range(n + 1)]
    posts += [(a, D * i / n) for a in (0, A) for i in range(1, n)]
    for a, o in posts:
        a, o = min(max(a, .15), A - .15), min(max(o, D + .15), -.15)
        add(a - .15, a + .15, o - .15, o + .15, 3.8, 12.5)
    # The ranges behind: the west one under a gabled roof, the north one joining the house.
    add(-20.6, -11.0, -44.3, -4.6, 0, 9.5, 2.5, 'gabled')
    add(-11.0, 8.6, -44.3, -31.0, 0, 8.5)
    add(8.6 - 8.6, 8.6, -31.0, D, 0, 8.5)

    outline = [s.ring([(0, 0), (A, 0), (A, D), (8.6, D), (8.6, -44.3), (-20.6, -44.3), (-20.6, -4.6), (-11.0, -4.6),
                       (-11.0, -31.0), (0, -31.0)])]
    # The low hipped roof with wide eaves over two floors of verandah posts on a stone base.
    mark = ['...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    return {'o': outline, 'p': p, 'v': 340, 'g': mark}
