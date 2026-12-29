"""National Rail Museum, Chanakyapuri, New Delhi (opened 1 February 1977): the octagonal indoor gallery.

The museum is a yard of locomotives in the open; its own building is the octagon at the west end of the site, under a
pleated red roof with a segmented dome in the middle. Sources: a photograph of the entrance front (mainlymuseums.com,
"National Rail Museum, Delhi"), the museum's guide map (Wikimedia Commons) and Esri World Imagery from above.

Measured: the octagon (OpenStreetMap, about 39 m across) and the dome's width (17.5 m, from the aerial view).
Estimated, from the entrance photograph scaled by the people in it: the front walls 3.5 m, the eaves 3.7 to 4.9 m, the
foot of the dome 7 m, its top 13.5 m. The sides away from the entrance were seen from above only and are taken as the
same. The sheds, the cafeteria and the auditorium elsewhere on the site are left out. The frame is centred on the
octagon; `out` runs toward the entrance court (114 degrees), `along` runs across the front.
"""
import math


def draw(h):
    s = h.site(24, 28.585716, 77.179749)
    part = h.part
    apothem = 18.9
    folds = 32

    def edge(deg):
        """The octagon's radius in this direction; a side faces `out`."""
        d = (deg + 22.5) % 45 - 22.5
        return apothem / math.cos(math.radians(d))

    def pleats(z):
        """The roof cut at height z: a ridge reaches farther out than the valley beside it."""
        pts = []
        for i in range(folds * 2):
            deg = i * 180 / folds
            lo, hi = (4.9, 7.3) if i % 2 == 0 else (3.7, 6.6)
            t = min(1, max(0, (z - lo) / (hi - lo)))
            r = edge(deg) * (1.03 if i % 2 == 0 else 1) * (1 - t) + 8.75 * t
            pts.append((r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg))))
        return s.ring(pts)

    octagon = s.ring([(edge(22.5) * math.cos(math.radians(22.5 + 45 * i)), edge(22.5) * math.sin(math.radians(22.5 + 45 * i)))
                      for i in range(8)])
    p = [part(octagon, 0, 3.7)]
    # The pleated skirt, in steps from the eaves to the foot of the dome.
    z, n = 3.7, 5
    step = (7.2 - z) / n
    for i in range(n):
        p.append(part(pleats(z + step * (i + 0.5)), round(z + step * i, 2), round(z + step * (i + 1), 2)))
    # The dome of eight segments, with a small cap over its vent.
    p.append(part(s.circle(0, 0, 8.75, 16), 7.2, 13.2, 6.0, 'dome'))
    p.append(part(s.circle(0, 0, 1.0, 12), 13.0, 13.5))
    # The entrance front: two white walls that lean at their outer ends, the doors set back between them under the sign.
    for side in (-1, 1):
        for i in range(3):
            a0, a1 = side * 3.9, side * (10.6 - i * 0.7)
            p.append(part(s.box(min(a0, a1), max(a0, a1), 18.0, 20.6 - i * 0.1), i * 1.2, (i + 1) * 1.2))
    p.append(part(s.box(-3.4, 3.4, 18.0, 20.0), 3.0, 4.2))
    mark = ['....###....',
            '..#######..',
            '.#########.',
            '.#########.',
            '...........',
            '#.#.#.#.#.#',
            '###########',
            '####...####',
            '####...####']
    return {'o': [octagon], 'p': p, 'v': 294, 'g': mark}
