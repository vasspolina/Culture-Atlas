"""International Mountain Museum, Ratopairo, Pokhara (Nepal Mountaineering Association; opened 2004).

One long stone-walled hall, leaf-shaped in plan, under four green metal roofs that lie side by side along its length.
Each roof climbs from the low west tip to a sharp raised end, and the ends stand one behind another like peaks, the
tallest over the entrance at the south-east.

Sources: Esri's aerial (zoom 18; nothing closer is offered here) for the plan, the four roofs and where each ends.
OpenStreetMap maps the grounds by name (way 419608190) but not the building. Photographs: the entrance end with the
yak statue and the museum's name on the wall (alamy.com, dreamstime.com, altitudehimalaya.com, throughmylens.com) and
the long north side across the lawn with three raised ends in a row (trippokhara.com).
Heights: none published. Read from the photographs: the stone walls have two storeys of windows (about 7 m at the
entrance), the tallest roof end stands about twice that (16 m), the others step down behind it (14, 12.5, 10); the low
west ends (5 to 6 m) are estimated. The plan can be 5 m out.

`along` runs east from the middle of the hall, 28.18924, 83.97956; `out` runs south.
"""


def draw(h):
    s = h.site(90, 28.18924, 83.97956)

    def roof(pts, low, high):
        q = h.part(s.ring(pts), 0, high, high - low, 'skillion')
        q[5] = 280          # falls to the west
        return q

    p = [roof([(-32, -15), (12, -25), (12, -12), (-10, -9.5), (-10, -1), (-33, -6)], 5, 10),
         roof([(-10, -9.5), (12, -12), (12, -24.5), (35, -20), (35, -5), (-10, -1)], 6, 12.5),
         roof([(-10, -1), (35, -5), (35, -20), (57, -15), (57, 11), (-8, 0)], 6, 14),
         roof([(-10, 0), (57, 11), (60, 10), (58, 28), (35, 23), (-10, 14)], 6, 16)]
    o = [(-33, -6), (-32, -15), (12, -25), (35, -20), (57, -15), (60, 10), (58, 28), (35, 23), (-10, 14), (-10, -1)]
    return {'o': [s.ring(o)], 'p': p, 'v': 280, 'g': [
        '#..........',
        '##.........',
        '###...#....',
        '####..##...',
        '#####.###..',
        '###########',
        '###########',
        '#.#.#.#.#.#']}
