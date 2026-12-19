"""Harpa, concert hall and conference centre, Austurbakki 2, Reykjavik (Henning Larsen Architects with Batteriid
Architects; facade by Olafur Eliasson; built 2007 to 2011, the work stopped from October 2008 to March 2009; opened
4 May 2011; Mies van der Rohe award 2013).

Two glass volumes on the quay of the old harbour: a tall block in the east over the main hall, Eldborg, and a lower
wing to the west over the smaller halls and conference rooms. The south front, on the city side, carries Eliasson's
honeycomb of glass bricks; under it a glazed ground floor stands back beneath an overhang whose underside falls
from the west end of the wing towards the middle of the tall block.

Sources: OpenStreetMap way 108335182 (outline, height 43 m) and its parts 1115709297 to 1115709301, whose heights are
tagged as guessed; Esri World Imagery at zoom 18, where the roof of the tall block leans about 26 m west and 9 m south
of its base (the east wall shows as a dark strip), and once that lean is taken out its west edge falls on the
mapped north-south line between the two volumes and its south edge on the mapped south front; Wikimedia Commons
photographs: from Arnarholl ("Harpa From Arnarholl (33650129491).jpg"), from the tower of Hallgrimskirkja
("Reykjavik-42-vom Hallgrimskirchturm-Harpa-2018-gje.jpg"), the south front from the south-west ("*Das Opern- und
Konzerthaus in Reykjavik. 03.jpg"), at night from the south-east ("Harpa Iceland.jpg") and from the sea ("View of
Reykjavik with Harpa from ferry to Videy island 1.jpg").

Published: the height of 43 m (OpenStreetMap, the figure the building is known by). Plan: the mapped outline, kept as
it is (it was copied here from assets/buildings/harpa.json as OUTLINE, since the build rewrites that file), split
into the two volumes along the mapped north-south line. Estimated from the photographs: the west wing at 26 m with a
level roof (about 0.6 of the tall block's height in the views from Arnarholl and from the south-east, and the same
height at both ends once distance is allowed for); the overhang on the south side 4 m deep, its underside at 16, 12
and 8 m along the wing and 4.5 m under the tall block's south-west corner.

`along` runs east-north-east (bearing 75), with the south front of the tall block; `out` runs south-south-east,
towards the city, so the harbour front is at out = -25 to -39 and the south front of the tall block at out = 47.5.
The origin is the pin, which stands on the building, on the line between the two volumes.
"""

BEARING = 75
TALL = 43.0          # the east block, over Eldborg
WING = 26.0          # the west wing
DEEP = 4.0           # the overhang on the south front

# The mapped outline (OpenStreetMap way 108335182), [lon, lat].
OUTLINE = [[-21.934038, 64.150571], [-21.932903, 64.150785], [-21.932828, 64.150714], [-21.931954, 64.150772],
           [-21.931941, 64.150722], [-21.93169, 64.150275], [-21.931781, 64.150265], [-21.931792, 64.150161],
           [-21.931779, 64.150112], [-21.932683, 64.150008], [-21.932682, 64.150172], [-21.9337, 64.150143],
           [-21.933728, 64.150178], [-21.933799, 64.150165], [-21.93382, 64.150295], [-21.934038, 64.150571]]


def draw(h):
    s = h.site(BEARING)
    part = h.part
    pts = [s.of(p) for p in OUTLINE[:-1]]
    # pts, in metres: 0 (-51.6,-30.1) north-west corner, 1 (7.7,-38.8) and 2 (9.2,-30.3) the harbour front's corner,
    # 3 to 8 the east end with its cut south-east corner, 9 (-4.3,47.5) the tall block's south-west corner,
    # 10 (0.4,29.9) where the wing's south front meets it, 11 to 14 the west end.

    def line(o):
        """along of the north-south line between the two volumes, at out = o (through pts 9 and 10)."""
        (a9, o9), (a10, o10) = pts[9], pts[10]
        return a9 + (a10 - a9) * (o - o9) / (o10 - o9)

    north = (line(-29.6), -29.6)            # where the line meets the harbour front

    def south(a):
        """out of the wing's south front, at along = a (pts 11 to 10)."""
        (a0, o0), (a1, o1) = pts[11], pts[10]
        return o0 + (o1 - o0) * (a - a0) / (a1 - a0)

    def meet(back):
        """the point on the dividing line that lies `back` metres north of the wing's south front."""
        a = pts[10][0]
        for _ in range(30):
            a = line(south(a) - back)
        return (a, south(a) - back)

    p = []

    # The tall block: the mapped east part, from the dividing line to the east end, standing back at its south-west
    # corner, where the overhang continues under it.
    cut_a = 20.0
    o_s = pts[9][1]
    tall = [north, pts[2], pts[3], pts[4], pts[5], pts[6], pts[7], pts[8], (cut_a, o_s),
            (cut_a, o_s - DEEP - 0.5), (line(o_s - DEEP - 0.5), o_s - DEEP - 0.5)]
    p.append(part(s.ring(tall), 0, TALL))
    p.append(part(s.ring([(line(o_s - DEEP - 0.5), o_s - DEEP - 0.5), (cut_a, o_s - DEEP - 0.5), (cut_a, o_s),
                          pts[9]]), 4.5, TALL))

    # The west wing: the body to 6 m behind the south front, then a strip along the front in three lengths whose
    # underside falls from west to east, with the glazed ground floor 2 m into the strip under each.
    back = 6.0
    west_a = pts[11][0]
    e_back = meet(back)
    e_glass = meet(back - 2.0)
    body = [north, pts[2], pts[1], pts[0], pts[14], pts[13], pts[12], (pts[11][0], south(pts[11][0]) - back), e_back]
    p.append(part(s.ring(body), 0, WING))
    ends = [west_a, -32.0, -16.0, None]
    soffit = [16.0, 12.0, 8.0]
    for i in range(3):
        a0, a1 = ends[i], ends[i + 1]
        if a1 is None:
            front = [(a0, south(a0)), pts[10], e_back]
            glass = [(a0, south(a0) - back), e_back, e_glass, (a0, south(a0) - back + 2.0)]
            strip = [(a0, south(a0) - back)] + front
        else:
            strip = [(a0, south(a0) - back), (a1, south(a1) - back), (a1, south(a1)), (a0, south(a0))]
            glass = [(a0, south(a0) - back), (a1, south(a1) - back), (a1, south(a1) - back + 2.0),
                     (a0, south(a0) - back + 2.0)]
        p.append(part(s.ring(strip), soffit[i], WING))
        p.append(part(s.ring(glass), 0, soffit[i]))

    # Its mark: the south front, the tall block on the right with its honeycomb, the lower wing on the left, and the
    # glazed foyer under the overhang.
    g = ['...........',
         '.....######',
         '.....#.#.##',
         '.....##.#.#',
         '######.#.##',
         '#.#.#.#.#.#',
         '##.#.#.#.##',
         '#.......#.#',
         '#.........#',
         '###########']
    return {'o': [OUTLINE], 'p': p, 'v': 20, 'g': g}
