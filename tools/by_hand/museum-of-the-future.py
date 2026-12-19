"""Museum of the Future, Sheikh Zayed Road, Dubai (Killa Design, Shaun Killa; engineers Buro Happold; opened 22 February 2022).

A stainless-steel torus, its ring standing upright, set on a green hill that covers a three-storey podium (lobby,
auditorium, parking) and lifts it above the metro viaduct. Published: the height, 77 to 78 m (CNN, ArchDaily, Designboom),
seven floors, 30,000 m2. The ring runs north-east to south-west beside Sheikh Zayed Road, so drivers see its void
face-on and people walking along the road see it end-on (Wikimedia Commons, "Museum of the Future 8.jpg" and "9.jpg",
taken along the road, and "11.jpg" at night under the ring). Its place, its direction and its plan width, 38 m, come
from OpenStreetMap's outline (way 1054289435, height 77) and Esri's aerial view; the outline's south-western tail tapers
like a teardrop where the photographs show a rounded end, so the ring here is symmetrical, 130 m long. Estimated: the
hill, 10 m at the building's foot, its extent from the aerial view; the void, about 86 by 40 m with its middle at 40 m, which leaves an 18 m band over it
and 22 m at each end; the tube's cross-section, an ellipse 38 m across.
The ring is drawn as 4 m horizontal slices: in each, the plan of the tube where it passes that height, two rounded
pieces at the ends and one long piece through the top and bottom bands.
`along` runs north-east along Sheikh Zayed Road from the ring's middle; `out` runs south-east, away from the road.
"""
import math


def draw(h):
    s = h.site(39.4, 25.21915, 55.28187)
    part = h.part
    ca = -7.0                    # the ring's middle, in along from the pin
    hill = 10.0
    top = 78.0
    Ao, Bo, zo = 65.0, (top - hill) / 2, (top + hill) / 2      # outer ellipse, upright: 130 m by 68 m above the hill
    Ai, Bi, zi = 43.0, 20.0, 40.0                               # the void
    to = 19.0                    # half the tube's width in plan

    def half_width(a, z):
        """How far the tube reaches out to either side at (along from the middle, height), or 0 outside it."""
        ro = math.hypot(a / Ao, (z - zo) / Bo)
        ri = math.hypot(a / Ai, (z - zi) / Bi)
        if ro > 1 or ri < 1:
            return 0.0
        f = (ri - 1) / ((ri - 1) + (1 - ro) + 1e-9)            # 0 at the void, 1 at the outer face
        c = 2 * f - 1
        return to * math.sqrt(max(0.0, 1 - c * c)) ** 0.8

    p = []
    # The hill over the podium: a low broad mound and its crown under the ring.
    def oval(ra, ro, shift):
        return s.ring([(ca + ra * math.cos(t), shift + ro * math.sin(t)) for t in [2 * math.pi * i / 36 for i in range(36)]])
    p.append(part(oval(82, 40, 6), 0, 5.0))
    p.append(part(oval(70, 27, 4), 5.0, hill))
    # The ring, slice by slice.
    step = 4.0
    z = hill
    while z < top - 0.01:
        z1 = min(top, z + step)
        zm = (z + z1) / 2
        xs = [i * 0.5 - Ao for i in range(int(2 * Ao * 2) + 1)]
        w = [max(half_width(a, z + 0.3), half_width(a, zm), half_width(a, z1 - 0.3)) for a in xs]
        runs, cur = [], []
        for a, hw in zip(xs, w):
            if hw > 0.8:
                cur.append((a, hw))
            elif cur:
                runs.append(cur); cur = []
        if cur:
            runs.append(cur)
        for r in runs:
            if len(r) < 3:
                continue
            r = r[::2] if len(r) > 60 else r
            pts = [(ca + a, -hw) for a, hw in r] + [(ca + a, hw) for a, hw in reversed(r)]
            p.append(part(s.ring(pts), z, z1))
        z = z1
    # The ground the building and its hill cover.
    o = oval(82, 40, 6)
    # Its mark: the ring with its void, face-on, on the hill.
    mark = ['...#####...',
            '.##.....##.',
            '#.........#',
            '#.........#',
            '.##.....##.',
            '...#####...',
            '###########']
    # Seen from Sheikh Zayed Road, as drivers see it: the camera looks south-east through the void.
    return {'o': [o], 'p': p, 'v': 129, 'g': mark}
