"""Supa Ngwao Museum, Francistown: a regional museum opened in 1986 in a red-brick house of the old Government Camp,
about a hundred years old. One floor under two hipped sheet roofs side by side, their ridges running front to back,
with a lean-to verandah on posts along the front, where the museum's name stands in cut letters.

The ground is OpenStreetMap's way 360092849, the 13.6 by 10.9 m block beside the map's museum point; Esri World
Imagery has only a coarse picture here (zoom 17), which shows a red roof in that place and the road to its south.
The front comes from photographs with the name on the verandah (privatetour.com, thebotswanasociety.net, Mmegi).
That the front is the south-south-west side is read from the light in the photographs (shadows fall towards the
viewer at midday, the west end lit at sunset) and from the road, not from a plan. Nothing is published for the
heights. Read from the photographs: the walls 3.8 m to the eaves, the verandah roof 2.5 to 3 m (doors, a man at the
gate). Estimated: the ridges, 6.3 m, and the depth of the verandah, 2.2 m. The small rooms added behind, seen in one
side view, are left out.

`along` runs with the front (bearing 111.5, east-south-east), `out` runs to the front, south-south-west; both from the
front's west corner.
"""


def draw(h):
    lat, lon = h.pin
    s = h.site(111.5, lat + 4.4 / 111320, lon - 15.8 / 103800)
    p = []

    def add(a0, a1, o0, o1, z0, z1, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), z0, z1, roof, shape))

    # The house, and its two roofs.
    add(0, 13.6, -10.9, -2.2, 0, 3.8)
    add(-.3, 6.8, -11.2, -1.9, 3.8, 6.3, 2.5, 'hipped')
    add(6.8, 13.9, -11.2, -1.9, 3.8, 6.3, 2.5, 'hipped')
    # The verandah: a lean-to roof on posts.
    p.append(s.slope(((0, 0), (13.6, 0)), ((0, -2.2), (13.6, -2.2)), 2.5, 3.0))
    for i in range(6):
        a = .1 + 13.2 * i / 5
        add(a, a + .2, -.3, -.1, 0, 2.5)

    outline = [s.box(0, 13.6, -10.9, 0)]
    # Two hipped roofs side by side over the verandah.
    mark = ['..#.....#..',
            '.###...###.',
            '#####.#####',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': outline, 'p': p, 'v': 20, 'g': mark}
