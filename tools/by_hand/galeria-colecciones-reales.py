"""Galeria de las Colecciones Reales, Madrid (Mansilla + Tunon; begun in 2006, opened in 2023).

A stack of long granite and concrete bars built against the hill below the palace square: a low bar level with the
square to the north, a tall one beside the cathedral to the south, both faced with close-set pillars, over a terrace
and a brick ramp on the garden side.
Published: the levels written on the architects' section (afasiaarchzine.com), in metres above the sea: terrace 616.2,
square 640.35, porch 644.4, parapet 650.9. Scaled from that section: the widths, about 31.6 m for the tall bar and 19.5
for the low one, the roof light's top (654.4) and the brick block's (623.4). The lengths, about 82 m for the tall bar
and 137 for the two together, come from the plan and the state aerial photograph, to about 3 m; the place from the
cadastre (Calle de Bailen parcel). Estimated: the low bar's parapet, the brick block's edges and the porch's.
The model stands on the terrace, 616.2 m: from the garden side its heights are right; on the square's side only the
top 10.5 m of the tall bar stand above ground. The low storey under the terrace (6 m) and the terrace itself are left
out. OpenStreetMap maps the whole site as one outline without heights.

`along` runs south (bearing 184.2) with the bars; `out` runs west, down towards the Campo del Moro.
"""


def draw(h):
    s = h.site(184.2, 40.4157, -3.7155)
    part = h.part
    G = 616.2
    p = []

    def box(a0, a1, o0, o1, top, base=G):
        p.append(part(s.box(a0, a1, o0, o1), round(base - G, 1), round(top - G, 1)))

    box(-91.0, -36.0, -11.5, 8.0, 641.3)          # the low bar, its roof level with the square
    box(-36.0, 46.3, -11.5, 8.0, 649.3)           # the tall bar: the galleries
    box(-36.0, 46.3, -23.6, -11.5, 649.3)         # and the halls behind, on the square
    for a0, a1, o0, o1 in ((-36.0, 46.3, 7.3, 8.0), (-36.0, 46.3, -23.6, -22.9),
                           (-36.0, -35.3, -22.9, 7.3), (45.6, 46.3, -22.9, 7.3)):
        box(a0, a1, o0, o1, 650.9, 649.3)         # the parapet
    # The roof light, sloping up to the west.
    p.append([[s.box(-8.0, 38.0, -22.0, -11.2)], 33.1, 38.2, 4.6, 'skillion', 94.2, 0])
    box(-19.5, -8.5, -31.5, -23.6, 644.4)         # the entrance porch on the square
    box(-91.0, -27.0, 12.0, 24.5, 623.4)          # the brick block of the ramp
    outline = [s.ring([(-91, -11.5), (-36, -11.5), (-36, -23.6), (-19.5, -23.6), (-19.5, -31.5), (-8.5, -31.5),
                       (-8.5, -23.6), (46.3, -23.6), (46.3, 8), (-91, 8)]),
               s.box(-91, -27, 12, 24.5)]
    # The stepped bars and their rows of pillars, from the gardens.
    mark = ['...########',
            '...#.#.#.#.',
            '...#.#.#.#.',
            '...########',
            '####.#.#.#.',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # From the gardens to the north-west.
    return {'o': outline, 'p': p, 'v': 118, 'g': mark}
