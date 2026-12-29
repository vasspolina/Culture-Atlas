"""Galleri F 15, Alby manor, Jeløy, Moss: the white main house of 1866 (OpenStreetMap's date), two storeys under a low hipped roof, with a columned
porch and balcony to the garden and a small porch on the entrance side; a flat-roofed white link leads to
the low red wings with Alby Kafé, which are not drawn: the site's own map marks only the white house as the gallery.

Plan: OpenStreetMap's outline (way 519115034), which the lidar follows within about half a metre. Heights: Norway's national 1 m lidar, above the
ground at the house (17.9 m above sea): main house eaves 8.5 m, ridge 10.8; garden porch 4.3 to the top of its balustrade. Photographs of both fronts and from the air show the same roofs.
Estimated from photographs scaled on the house, as trees hide them from the lidar: the link (6.6 m) and the entrance porch (4.4 m). Left out: chimneys, the separate barns and workshop.

`along` runs north-east (bearing 51.5) with the garden front, `out` south-east, towards the garden.
"""
import math

B = 51.5


def draw(h):
    s = h.site(B, 59.42436, 10.6101)
    p = []

    def wall(ring, top, base=0):
        p.append(h.part(s.ring(ring), base, top))

    def plane(ring, low, high, a, o):
        """A roof slope from `low` up to `high`, falling towards (a, o)."""
        q = h.part(s.ring(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    def box(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]
    # main house
    wall(box(.1, 22, 17.4, 30), 8.5)
    r0, r1 = (6.3, 23.7), (15.8, 23.7)
    plane([(.1, 17.4), (22, 17.4), r1, r0], 8.5, 10.8, 0, -1)
    plane([(.1, 30), r0, r1, (22, 30)], 8.5, 10.8, 0, 1)
    plane([(.1, 17.4), r0, (.1, 30)], 8.5, 10.8, -1, 0)
    plane([(22, 17.4), (22, 30), r1], 8.5, 10.8, 1, 0)
    # garden porch on paired columns, entrance porch, link
    wall(box(4.9, 17.2, 30, 32.5), 4.3, 3.1)
    for a in (5.3, 5.95, 8.6, 9.25, 12.85, 13.5, 16.15, 16.8):
        p.append(h.part(s.circle(a, 32.1, .2, 8), 0, 3.1))
    wall(box(8.4, 13.7, 15.2, 17.4), 4.4)
    wall(box(-3.1, .1, 17, 25.9), 6.6)
    o = [(.1, 17.4), (.1, 17), (-3.1, 17), (-3.1, 25.9), (.1, 25.9), (.1, 30), (4.9, 30), (4.9, 32.5), (17.2, 32.5), (17.2, 30), (22, 30),
         (22, 17.4), (13.7, 17.4), (13.7, 15.2), (8.4, 15.2), (8.4, 17.4)]
    return {'o': [s.ring(o)], 'p': p, 'v': 340,
            'g': ['...#####...',
                  '.#########.',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#']}
