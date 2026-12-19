"""Fine Arts Museums of San Francisco: the de Young Museum, 50 Hagiwara Tea Garden Drive, Golden Gate Park
(Herzog & de Meuron with Fong & Chan, opened October 2005). The record's pin and address are the de Young; the
Legion of Honor, the other museum, stands in Lincoln Park and is not drawn here.

Sources: OpenStreetMap's outline (relation 1652482, with its four open courts) and its tower parts (way 444230154 and
the stacked building:parts); Esri aerial imagery, against which the outline and the courts match; photographs on
Flickr (via Openverse): the long copper front and the tower seen from the California Academy of Sciences roof across
the Music Concourse, the tower from JFK Drive and from its foot, and the roof from the observation floor.
Published: the tower 144 ft (44 m), Wikipedia; the roof cantilever at the end opposite the tower, about 55 to 62 ft
long and 7 ft deep (Slate; Ruth Chek), sloping down (Icon). Estimated: the main roof at 13 m (OpenStreetMap), the
porch falling to about 9.5 m at its tip, the tower's twist (its base square to the hall, its top on the city grid,
about 30 degrees, taken from OpenStreetMap's top floor and the aerial view), and the observation floor's overhang.
OpenStreetMap stacks the tower to 51 m; it is brought down here to the published 44 m.

`along` runs north-east up the long front facing the Music Concourse, from the porch end (along = 0) to the tower
end (about 145); `out` runs south-east from the north-west side (out = 0) to the concourse front (out = 76).
"""
import math


def draw(h):
    s = h.site(48, 37.771289, -122.46962)
    # The ground the building covers, as OpenStreetMap outlines it (along, out): the outer ring and four open courts.
    rings_ao = [
        [(0.0, 0.0), (135.7, 0.3), (154.3, 0.2), (144.8, 16.4), (144.9, 28.2), (139.2, 28.2), (142.1, 34.7),
         (144.9, 34.8), (144.9, 75.6), (91.8, 76.2), (0.3, 76.4)],
        [(3.2, 43.3), (3.2, 58.8), (46.9, 50.9)],                                            # the triangle court on the concourse side
        [(135.8, 28.2), (124.9, 27.5), (74.2, 27.8), (107.0, 33.9), (135.3, 33.9)],          # the slit beside the tower
        [(107.2, 43.0), (91.3, 45.6), (91.4, 56.3), (107.0, 59.0), (129.1, 50.8)],           # the cut over the entrance court
        [(65.9, 28.0), (50.7, 22.3), (7.5, 22.6), (7.0, 23.0), (7.2, 23.7), (15.8, 28.5)],  # the long slit at the porch end
    ]

    def clip(ring, a0, a1):
        """The piece of a ring between along = a0 and along = a1 (Sutherland-Hodgman, two half-planes)."""
        def cut(pts, keep, edge):
            out = []
            for i in range(len(pts)):
                p, q = pts[i], pts[(i + 1) % len(pts)]
                if keep(p):
                    out.append(p)
                if keep(p) != keep(q):
                    t = (edge - p[0]) / (q[0] - p[0])
                    out.append((edge, p[1] + t * (q[1] - p[1])))
            return out
        pts = cut(ring, lambda p: p[0] >= a0, a0)
        return cut(pts, lambda p: p[0] <= a1, a1) if pts else []

    def piece(a0, a1, base, top):
        rings = []
        for i, r in enumerate(rings_ao):
            c = clip(r, a0, a1)
            if len(c) >= 3:
                rings.append(s.ring(c))
            elif i == 0:
                return None
        return [rings, base, top, 0, '', None, 0]

    p = []
    # The hall: three galleries under one flat copper roof, the courts cut through it.
    p.append(piece(17.0, 160.0, 0, 13.0))
    # The porch: the roof runs on some 17 m past the glass over the cafe terrace, 2.1 m deep, falling to its tip.
    for a0, a1, top in ((12.75, 17.0, 12.4), (8.5, 12.75, 11.5), (4.25, 8.5, 10.5), (0.0, 4.25, 9.5)):
        p.append(piece(a0, a1, top - 2.1, top))

    # The Hamon tower at the north-east end: floor plates square to the hall at the roof, turning about 30 degrees
    # clockwise as they rise until the top lies on the city grid, the observation floor overhanging a dark glazed band.
    def plate(t_deg, ca, co, length, width):
        t = math.radians(t_deg)
        L = (math.sin(t), -math.cos(t))    # the long axis: square to the hall at t = 0, turning clockwise
        S = (math.cos(t), math.sin(t))
        pts = [(ca + L[0] * x * length / 2 + S[0] * y * width / 2, co + L[1] * x * length / 2 + S[1] * y * width / 2)
               for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        return s.ring(pts)
    c0, c1 = (140.3, 14.1), (143.9, 14.2)
    bands = [(13.0, 17.7), (17.7, 22.4), (22.4, 27.1), (27.1, 31.8), (31.8, 36.5)]
    for i, (z0, z1) in enumerate(bands):
        f = (i + 0.5) / len(bands)
        p.append(h.part(plate(30.6 * f, c0[0] + (c1[0] - c0[0]) * f, c0[1] + (c1[1] - c0[1]) * f,
                              28.0 + 4.0 * f, 9.2), z0, z1))
    p.append(h.part(plate(30.6, c1[0], c1[1], 31.5, 8.6), 36.5, 38.6))
    p.append(h.part(plate(30.6, c1[0], c1[1], 34.5, 10.6), 38.6, 44.0))

    o = [s.ring(r) for r in rings_ao]
    # Its mark: the long low copper hall with the porch dipping at the left and the tower at the right, top-heavy.
    mark = ['......#####',
            '......#####',
            '.......###.',
            '.......###.',
            '.......###.',
            '.......###.',
            '.##########',
            '###########',
            '###########']
    # Seen from the Music Concourse, as in the photographs: the camera looks north-west at the long front.
    return {'o': o, 'p': p, 'v': 318, 'g': mark}
