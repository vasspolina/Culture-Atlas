"""Khama III Memorial Museum, Serowe: the Red House, built about 1910 for the Khama family at the foot of Serowe
(Thataganyane) Hill and opened as the museum in 1985. One floor under red sheet roofs: a long hipped block running
north to south, a hipped wing standing out on the west side, and lean-to verandahs on posts along the south end and
the southern part of the west side.

The ground is OpenStreetMap's way 484175960, which carries the museum's name and holds the pin, squared here; Esri
World Imagery has only a coarse picture (zoom 17), which shows the long roof in that place. The massing comes from a
drone view captioned as the museum, "formerly called Red House" (Shutterstock), and ground views from the museum's
partners and visitors (University of Toronto Libraries, prodafrica.com, Lusaka Times). Nothing is published for the
heights. Read from the ground views: eaves 3.6 m, verandah roofs 2.6 to 3.2 m (piers and doors). Estimated: the
ridges (6.6 m, the wing 5.8 m) and how the west strip divides between wing and verandah (at 8 m), read from the one
drone view. The canted bay at the north end is as mapped, under a low roof of its own; no photograph found shows it. Chimneys are left out.

`along` runs with the long block (bearing 174.7, south), `out` runs west; both from the block's north-east corner.
"""


def draw(h):
    lat, lon = h.pin
    s = h.site(174.7, lat + 13.3 / 111320, lon + 9.8 / 102930)
    p = []

    def add(a0, a1, o0, o1, z0, z1, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), z0, z1, roof, shape))

    # The long block.
    add(0, 22.5, 0, 11.4, 0, 3.6)
    add(-.4, 22.9, -.4, 11.8, 3.6, 6.6, 3.0, 'hipped')
    # The west wing and the bay at the north end.
    add(-3.2, 8, 11.4, 17.2, 0, 3.6)
    add(-3.6, 8.4, 9, 17.6, 3.6, 5.8, 2.2, 'hipped')
    p.append(h.part(s.ring([(0, 5.2), (-3.2, 5.2), (-5.8, 9.3), (-5.6, 15.1), (-3.2, 17.2), (0, 17.2)]), 0, 3.6))
    p.append(h.part(s.ring([(0, 5.2), (-3.2, 5.2), (-5.8, 9.3), (-5.6, 15.1), (-3.2, 17.2), (0, 17.2)]), 3.6, 5.0, 1.4,
                    'pyramidal'))
    # Verandahs: across the south end, and along the west side south of the wing.
    p.append(s.slope(((25, 0), (25, 11.4)), ((22.5, 0), (22.5, 11.4)), 2.6, 3.2))
    p.append(s.slope(((8, 17.2), (17.4, 17.2)), ((8, 11.4), (17.4, 11.4)), 2.6, 3.2))
    for o in (.1, 3.8, 7.5, 11.1):
        add(24.7, 24.9, o, o + .2, 0, 2.6)
    for a in (11.1, 14.2, 17.2):
        add(a - .2, a, 16.9, 17.1, 0, 2.6)

    outline = [s.ring([(0, 0), (25, 0), (25, 11.4), (17.4, 11.4), (17.4, 17.2), (-3.2, 17.2), (-5.6, 15.1),
                       (-5.8, 9.3), (-3.2, 5.2), (0, 5.2)])]
    # The long hipped roof, the wing on the left, the verandah on posts on the right.
    mark = ['..######...',
            '.########..',
            '###########',
            '###########',
            '####.#.#.#.',
            '####.#.#.#.']
    return {'o': outline, 'p': p, 'v': 60, 'g': mark}
