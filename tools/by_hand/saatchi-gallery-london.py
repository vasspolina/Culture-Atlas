"""Saatchi Gallery, Chelsea, London: the main building of the Duke of York's Headquarters (John Sanders, completed 1801; gallery since 2008).

Measured: the plan is OpenStreetMap's; heights are read from the Environment Agency's 1 m lidar surface model, which agrees
with it to about 1 m, and count from the green in front. Shapes are from photographs on Geograph (the front across the
green, the portico close up, the north end) and the Esri satellite view. Estimated: the thickness of the columns and
their base, and the entablature's depth. The gallery fills the central block and the wing behind it; the low arcades that
tie it to the other blocks of the Headquarters, and those blocks, are left out. Architect, dates: Wikipedia. `along` runs
with the front to the south-east; `out` runs south-west to the green.
"""


def draw(h):
    s = h.site(142.2, 51.4906, -0.1589)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))
    # The main block, three storeys: two parallel slate roofs with a gutter between, broken at the back by a rooflight.
    box(-32.6, 32.8, -10.6, 0.8, 0, 18.0, 2.9, 'hipped')
    box(-32.6, -6.0, -20.8, -10.6, 0, 17.8, 2.7, 'hipped')
    box(6.4, 32.8, -20.8, -10.6, 0, 17.8, 2.7, 'hipped')
    box(-6.0, 6.4, -20.8, -10.6, 0, 15.4)
    box(-26.0, 26.0, -13.6, -7.6, 15.0, 17.2)
    for a in (-21.6, -14.0, 17.0, 24.6):
        box(a - 1.8, a + 1.8, -11.2, -9.8, 16.5, 20.0)
    # The portico: four great columns on a stepped base, under a pediment whose roof runs back to the main one.
    box(-9.4, 9.2, 0.8, 7.6, 0, 1.0)
    for a in (-7.8, -2.7, 2.5, 7.6):
        p.append(part(s.circle(a, 5.9, 0.85, 14), 1.0, 12.4))
    box(-8.9, 8.7, 0.8, 6.9, 12.4, 14.9)
    p.append([[s.box(-8.9, 8.7, -3.5, 6.9)], 14.9, 17.5, 2.6, 'gabled', 142.2, 0])
    # The wing behind, two storeys, joined by a neck.
    box(-2.8, 9.4, -23.4, -20.8, 0, 14.2)
    box(-9.1, 9.5, -43.2, -23.2, 0, 15.7, 2.8, 'hipped')
    outline = [(-32.6, 0.8), (-9.4, 0.8), (-9.4, 7.6), (9.2, 7.6), (9.2, 0.8), (32.8, 0.8), (32.8, -20.8), (9.5, -20.8), (9.5, -43.2),
               (-9.1, -43.2), (-9.1, -23.2), (-2.8, -23.2), (-2.8, -20.8), (-32.6, -20.8)]
    # Its mark: the pediment on four columns, with the long plain front on each side.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '###########']
    # Seen from the green: the camera looks north-east.
    return {'o': [s.ring(outline)], 'p': p, 'v': 52, 'g': mark}
