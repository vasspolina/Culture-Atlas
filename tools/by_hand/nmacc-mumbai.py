"""Nita Mukesh Ambani Cultural Centre, Jio World Centre, Bandra Kurla Complex, Mumbai (TVS Design, opened 31 March 2023).

The centre's public face on Dhirubhai Ambani Square, the round plaza with the Fountain of Joy at the north end of the
Jio World Centre: a glazed three-storey lobby under a canopy of two metal lotus petals on tall columns, a taller glass
block to its west with a gold lattice ring leaning in front of it, and a low curved wing that wraps the plaza's west
side. Sources: the TVS Design project page (192,500 sf; three-storey lobby with an 80-foot curved wall; the canopy of
overlapping lotus petals over the entry) and its photograph from the square at dusk; the BD+C photographs "NMACC Facade"
and "NMACC illuminated facade"; Wikimedia Commons "2023-0329-nmacc-night.jpg" and the Gate 10 and Gate 11 views; plan
positions traced from the Google and Bing aerial views, which agree with OpenStreetMap's fountain and with the curved
west face of its outline (way 1159113175). No heights are published: the lobby (22 m, set-back top storey to 25 m),
the glass block (32 m), the canopy (columns to 31 m, petals to 36 m), the wing (11 m) and the ring (about 6 to 30 m)
are scaled from the photographs against the three-storey lobby. The theatres sit in the podium of the Jio World Centre
behind and are not drawn; neither is the residential tower on that podium.
`along` runs east-south-east (bearing 100) along the lobby front; `out` runs south-south-west, away from the plaza;
the origin is the middle of the Fountain of Joy.
"""
import math


def draw(h):
    s = h.site(100, 19.0655048, 72.8671271)
    part = h.part
    p = []

    def leaf(pts, f):
        """A copy of a ring of (along, out) points drawn in towards its middle by the factor f."""
        ca = sum(a for a, _ in pts) / len(pts)
        co = sum(o for _, o in pts) / len(pts)
        return [(ca + (a - ca) * f, co + (o - co) * f) for a, o in pts]

    # The low wing round the west side of the plaza: a curved glass front with a gold band, a roof terrace above.
    wing = [(-32.5, -23.5), (-13.8, -23.0), (-19.6, -16.6), (-23.8, -11.6), (-26.4, -5.4), (-27.9, 0.9), (-25.9, 10.3),
            (-32.0, 13.7), (-51.8, 5.1), (-44.8, -7.0)]
    p.append(part(s.ring(wing), 0, 11.0))
    # The glass block west of the lobby, the one the ring stands in front of, with its plant room on the roof.
    block = [(-31.6, 12.5), (-9.9, 8.9), (-6.0, 29.7), (-3.4, 40.7), (-29.2, 48.7), (-25.3, 24.2)]
    p.append(part(s.ring(block), 0, 32.0))
    p.append(part(s.ring([(-26.5, 30.0), (-8.5, 27.0), (-6.5, 38.0), (-24.5, 43.5)]), 32.0, 35.5))
    # The lobby: a glazed front to the plaza, the back curving round, a set-back top storey.
    lobby = [(-6.0, 23.5), (12.0, 25.0), (30.0, 26.5), (48.0, 27.5), (47.5, 29.0), (37.0, 35.6), (24.0, 40.0), (13.0, 40.4),
             (4.5, 38.4), (-1.5, 34.6), (-5.0, 29.5)]
    p.append(part(s.ring(lobby), 0, 22.0))
    p.append(part(s.ring(leaf(lobby, 0.86)), 22.0, 25.0))
    # The canopy's columns, standing in a row in front of the lobby glass.
    for a in (4.0, 13.0, 22.0, 31.0, 40.0):
        o = 21.0 + (a - 4.0) * 0.04
        p.append(part(s.box(a - 0.7, a + 0.7, o - 0.7, o + 0.7), 0, 31.0))
    # The two lotus petals, each a shallow dish whose rim rises to the tips: the larger one east, the other west,
    # reaching out over the fountain's basin.
    east = [(1.2, 33.0), (8.1, 26.3), (16.5, 22.0), (27.4, 18.8), (38.8, 18.4), (47.4, 22.0), (51.5, 25.5), (45.6, 30.9),
            (34.8, 34.9), (21.4, 36.9), (9.8, 36.1)]
    west = [(-7.9, 10.6), (-3.4, 10.1), (3.7, 14.3), (10.8, 20.8), (8.0, 26.1), (3.2, 31.3), (1.3, 33.2), (-2.6, 30.8),
            (-5.9, 26.3), (-8.2, 18.6)]
    for petal in (east, west):
        p.append(part(s.ring(leaf(petal, 0.55)), 30.5, 32.5))
        p.append(part(s.ring(leaf(petal, 0.85)), 32.5, 34.5))
        p.append(part(s.ring(petal), 34.5, 36.0))
    # The gold lattice ring: an oval about 31 m across, leaning about 38 degrees, its high end to the west, set a few metres in front of
    # the glass block's north face and parallel to it. Drawn as a chain of short pieces.
    th = math.atan2(8.9 - 12.5, -9.9 + 31.6)          # the direction of the block's north face
    ca, co, cz = -14.5, 6.5, 18.0
    big, small, tilt = 18.0, 7.5, math.radians(38)
    n = 24
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        hz = -big * math.cos(t) * math.cos(tilt) + small * math.sin(t) * math.sin(tilt)
        z = cz + big * math.cos(t) * math.sin(tilt) + small * math.sin(t) * math.cos(tilt)
        pts.append((ca + hz * math.cos(th), co + hz * math.sin(th), z))
    for i in range(n):
        (a0, o0, z0), (a1, o1, z1) = pts[i], pts[(i + 1) % n]
        am, om, zm = (a0 + a1) / 2, (o0 + o1) / 2, (z0 + z1) / 2
        half = max(1.0, math.hypot(a1 - a0, o1 - o0) / 2 + 0.3)
        up = max(1.0, abs(z1 - z0) / 2 + 0.3)
        da, do = math.cos(th), math.sin(th)
        ring = [(am - da * half + do * 0.8, om - do * half - da * 0.8), (am + da * half + do * 0.8, om + do * half - da * 0.8),
                (am + da * half - do * 0.8, om + do * half + da * 0.8), (am - da * half - do * 0.8, om - do * half + da * 0.8)]
        p.append(part(s.ring(ring), round(zm - up, 2), round(zm + up, 2)))
    # The ground the centre's front covers: the wing, the glass block and the lobby under the canopy, as one ring.
    outline = [(-32.5, -23.5), (-13.8, -23.0), (-19.6, -16.6), (-23.8, -11.6), (-26.4, -5.4), (-27.9, 0.9), (-25.9, 10.3),
               (-9.9, 8.9), (-7.9, 10.6), (-6.0, 23.5), (12.0, 25.0), (30.0, 26.5), (48.0, 27.5), (47.5, 29.0), (37.0, 35.6),
               (24.0, 40.0), (13.0, 40.4), (4.5, 38.4), (-1.5, 34.6), (-3.4, 40.7), (-29.2, 48.7), (-25.3, 24.2),
               (-32.0, 13.7), (-51.8, 5.1), (-44.8, -7.0)]
    # Its mark: the two upturned petals on their columns over the lobby, the leaning ring at the right.
    mark = ['##.......##',
            '.###...###.',
            '..#######..',
            '...#.#.#...',
            '...#.#.#.##',
            '.########.#',
            '.#.#.#.##.#',
            '.########.#',
            '.#.#.#.###.',
            '.########..']
    # Seen from the square, as in the photographs: the camera looks south-south-east across the fountain at the lobby.
    return {'o': [s.ring(outline)], 'p': p, 'v': 165, 'g': mark}
