"""Memorial Hall of the Victims in Nanjing Massacre by Japanese Invaders, Shuiximen Street, Nanjing: the exhibition
hall of the 2005 to 2007 extension (He Jingtang and the design institute of South China University of Technology,
opened 13 December 2007), the "broken sword" that the memorial is known by from the street.

The memorial is a walled site about 600 m long with three generations of building: Qi Kang's 1985 hall in the middle
(the stepped stone gate marked 300000, where the record's pin stands, about 260 m west of this hall), the 2015
Phase III hall with its oval court to the north-west, and at the east end, on the entrance plaza, this hall. It is
drawn here because it is the memorial's main exhibition building (OpenStreetMap names it 史料陈列厅, the historical
exhibition hall) and the form the memorial is pictured by.

Sources: Esri World Imagery at zoom 18, which shows the plan as a long triangle with its point to the east and a
dark face along the north side that widens towards the point; OpenStreetMap's outline of the hall (way 992979424), which the imagery puts about 10 m short at the west and
25 m short at the point, so the outline here is taken from the imagery; Wikimedia Commons photographs from the east
entrance (the statue Family Ruined in front of the hall's grey stone end, glazed at the foot, its top rising to a
peak and falling again towards the point) and from Shuiximen Street looking west at sunset (the point as a tall
triangle, steep on the street side). Published: the statue is 12.13 m tall; reports say the design raises the
"broken sword" over ten metres. Estimated from those photographs: the roof from 7 m at the west end, where the hall
meets the plaza in a low wall, to about 18 m just short of the point, and down to about 14 m at the broken end;
drawn as 18 slices across the length, each at the roof's height over its middle. No published height or length was found.

`along` runs east along the street front (bearing 87) from the hall's south-west corner; `out` runs south, towards
Shuiximen Street (negative out is north). The hall runs from along = 0 to the point at about along = 200.
"""


def draw(h):
    s = h.site(87, 32.037184, 118.739263)
    part = h.part
    # The corners, read off the imagery as [lon, lat]: north-west, south-west, the bend in the street front, the point.
    nw, sw, s2, tip = [118.739237, 32.037853], [118.739263, 32.037184], [118.741141, 32.037266], [118.741382, 32.037352]
    # Where the roof reaches its top, just short of the point (the end of the dark ridge in the imagery).
    r1 = [118.741141, 32.037280]
    NW, SW, S2, TIP, R1 = (s.of(p) for p in (nw, sw, s2, tip, r1))

    def lerp(p, q, a):
        t = (a - p[0]) / (q[0] - p[0])
        return p[1] + (q[1] - p[1]) * t

    def north(a):          # the north wall: a straight line from the north-west corner to the point
        return lerp(NW, TIP, a)

    def south(a):          # the street front, with its bend
        return lerp(SW, S2, a) if a <= S2[0] else lerp(S2, TIP, a)

    a_w, a_e, a_top = min(NW[0], SW[0]), TIP[0], R1[0]

    def height(a):         # the roof's height
        if a <= a_top:
            return 7.0 + (18.0 - 7.0) * (a - a_w) / (a_top - a_w)
        return 18.0 + (14.0 - 18.0) * (a - a_top) / (a_e - a_top)

    # The hall as slices across its length, each as high as the roof over its middle: the roof climbs east from the
    # low wall on the plaza to the top just short of the point, then falls to the broken end.
    outline = [nw, tip, s2, sw]
    n = 18
    p = []
    for i in range(n):
        a0, a1 = a_w + (a_e - a_w) * i / n, a_w + (a_e - a_w) * (i + 1) / n
        ring = []
        for a in (a0, a1):
            ring.append((a, north(a)))
        for a in (a1, S2[0], a0):
            if a in (a0, a1) or a0 < a < a1:
                ring.append((a, south(a)))
        if i == n - 1:
            ring = ring[:2] + ring[3:]    # the last slice ends in the point
        ring = [q for k, q in enumerate(ring) if k == 0 or q != ring[k - 1]]
        p.append(part(s.ring(ring), 0, round(height((a0 + a1) / 2), 1)))

    # Its mark: the blade seen from the street, rising east to the broken point.
    mark = ['........#..',
            '......####.',
            '....#######',
            '..#########',
            '###########']
    # Seen from the entrance plaza at the east end, looking north-west along the street front to the point.
    return {'o': [s.ring([s.of(c) for c in outline])], 'p': p, 'v': 330, 'g': mark}
