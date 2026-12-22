"""Belarusian State Museum of the History of the Great Patriotic War, praspiekt Pieramožcaŭ 8, Minsk (V. V. Kramarenko,
opened 2 July 2014). The obelisk "Minsk Hero City" (1985, 45 m) stands in the court its front wraps around; it is a
separate monument and is not drawn here.

The building lies on a rise in a half circle around the obelisk; ruwiki says the two form one ensemble. Its front is a
ring of tilted steel and glass blades, the "Victory salute", leaning out around the obelisk; low angular wings close it
west and east, and the glass dome of the Victory Hall rises behind the east half. Sources: OpenStreetMap way 127103385
(the museum outline, height 12 m), part 346360734 (the dome: 21 m, 9 m glass dome roof);
Commons photographs from the south ("Minsk Kriegsmuseum.JPG", "Museum of the Great Patriotic War - Minsk -
Belarus (27248715740).jpg") and of the Victory Hall inside. Published: architect, date, more than 15,000 m2 on four
floors. Estimated from the photographs: the blades rising to about 18 m, the wings at 8 to 10 m,
the body behind the front at 11 m (OSM gives 12), the 2 m drum under the dome. The mound in front of the building is ground,
not drawn; the podium stands for the storeys set into it.

Frame: e(east, north) in metres from the pin, through a site with along = north and out = east. The pin falls in the
forecourt between the obelisk and the front, about 17 m short of the building.
"""
import math

OUTLINE = [(-21.5, -6.0), (-63.1, 4.1), (-60.5, 19.7), (-49.9, 33.8), (-44.1, 52.1), (-33.5, 59.0), (-21.5, 69.7),
           (-5.2, 75.5), (-1.9, 79.0), (14.1, 80.3), (23.9, 78.9), (27.1, 74.0), (28.9, 76.7), (39.0, 75.9), (41.3, 73.7),
           (46.8, 71.1), (40.3, 59.2), (48.7, 55.5), (41.8, 44.9), (37.6, 38.9), (27.2, 21.0), (29.2, 19.2), (21.3, 7.9),
           (16.7, 12.1), (11.3, 15.4), (0.5, 16.9), (-7.9, 14.7), (-15.1, 9.2), (-19.3, 2.0)]
STELE = (5.0, -10.0)      # centre of the court the front curves round (the obelisk)
R0 = 27.0                 # radius of the front


def draw(h):
    s = h.site(0)

    def P(e, n):
        return s.at(n, e)

    def ring(pts):
        r = [P(e, n) for e, n in pts]
        return r + [r[0]]

    def court(theta, r):
        # a point by angle (degrees from east, counter-clockwise) and radius round the obelisk
        t = math.radians(theta)
        return (STELE[0] + r * math.cos(t), STELE[1] + r * math.sin(t))

    def sector(t0, t1, r0, r1, n=6):
        outer = [court(t0 + (t1 - t0) * i / n, r1) for i in range(n + 1)]
        inner = [court(t1 - (t1 - t0) * i / n, r0) for i in range(n + 1)]
        return ring(outer + inner)

    parts = []
    # the storeys set into the rise, under the whole outline
    parts.append(h.part(ring(OUTLINE), 0, 6))
    # the body behind the front (OSM: 12 m; drawn a little under, so the blades read above it)
    body = [court(t, R0 + 9) for t in range(171, 43, -8)] + [(37.6, 38.9), (41.8, 44.9), (48.7, 55.5), (40.3, 59.2),
            (46.8, 71.1), (41.3, 73.7), (39.0, 75.9), (28.9, 76.7), (27.1, 74.0), (23.9, 78.9), (14.1, 80.3),
            (-1.9, 79.0), (-5.2, 75.5), (-21.5, 69.7), (-33.5, 59.0), (-44.1, 52.1), (-38.0, 30.0)]
    parts.append(h.part(ring(body), 0, 11))
    # west wing: a low angular block, stepping up toward the centre
    parts.append(h.part(ring([(-21.5, -6.0), (-63.1, 4.1), (-60.5, 19.7), (-49.9, 33.8), (-38.0, 30.0),
                              court(171, R0 + 9), court(171, R0)]), 0, 8))
    parts.append(h.part(ring([(-40.0, 0.0), court(171, R0), court(171, R0 + 9), (-38.0, 30.0), (-44.0, 26.0)]), 8, 10))
    # east wing, beside the dome
    parts.append(h.part(ring([(21.3, 7.9), (29.2, 19.2), (27.2, 21.0), (37.6, 38.9), court(44, R0 + 9),
                              court(48, R0)]), 0, 10))
    # glass between the blades, along the front
    parts.append(h.part(sector(48, 171, R0, R0 + 3, n=16), 6, 10))
    # the salute: ten tilted blades in the arc, leaning out round the obelisk
    for i in range(10):
        c = 52 + i * 12.6
        if abs(c - 99) < 5:
            continue      # the gap behind the obelisk, where the stair comes up
        parts.append(h.part(sector(c - 3.2, c + 3.2, R0 - 5, R0 + 3, n=2), 6, 18, 7, 'skillion'))
    # Victory Hall: drum and glass dome (OSM: 21 m, 9 m dome)
    parts.append(h.part(s.circle(61.7, 10.3, 11.6), 6, 14))
    parts.append(h.part(s.circle(61.7, 10.3, 11.6), 14, 23, 9, 'dome'))

    return {
        'o': [ring(OUTLINE)],
        'p': parts,
        'v': 0,
        'g': [
            '...........',
            '...........',
            '........##.',
            '.......####',
            '.......####',
            '#.#.#.#.#.#',
            '##.#.#.#.##',
            '###########',
            '###########',
            '...........',
            '...........',
        ],
    }
