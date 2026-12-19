"""The Palestinian Museum, Birzeit (Heneghan Peng Architects; designed 2012-13, opened 18 May 2016; Aga Khan Award 2019).

A long, low building in Bethlehem limestone on the hilltop of the Birzeit University land, its west side over the
terraced gardens that fall towards the sea. The plan is a "double wedge" (Aga Khan Award text): a north wing (cafe,
lobby) and a south wing (galleries, with the education centre and stores below it in an old hollow of the hill, open
to the amphitheatre on the west), meeting at a fold. The roof is one stone surface in tilted planes: high along the
east side and at both ends, falling westward to its lowest point at the fold, where the glazed gallery stands behind
black fins. Seen from the west the roof line is a shallow V between two tall blunt ends.

Sources: the Aga Khan Award project page and Wikipedia (architect, dates, 3,500 m2 built area, west facade with
fins); the photographs by Iwan Baan published on Dezeen (a drone view from the north-west over the north wing, the
south end and west facade from the gardens, the amphitheatre under the south wing, the fins at the fold); the Esri
World Imagery tile at zoom 19, which shows the two wedges of the roof and the paved terraces beside them. The outline
is OpenStreetMap's (way 1262954503, "The Palestinian Museum"), which fits the roof on the aerial view; the paved
cafe terrace to the north-west and the amphitheatre to the south-west are left out, as they are open ground.
No heights are published. All are estimates from the photographs, by door and person heights, measured from the
entrance level: the north end about 10 m, the south end about 12 m, the west eaves down to about 4.5-5 m at the fold.
The south wing's lower floor, exposed only on the amphitheatre side below entrance level, cannot be shown on the flat
map and is not drawn.

`along` runs south (bearing 168) down the west facade from the north-west corner; `out` runs west from it, so the
building lies at out <= 0 (the west facade near out = 0, the east side by the car park at out -13 to -33).
"""

BEARING = 168
# The outline, OpenStreetMap's, in (along, out) from the north-west corner.
OUTLINE = [(0.0, 0.0), (43.9, -2.0), (59.3, 0.6), (89.5, -3.4), (127.7, -0.7), (129.7, -13.2), (97.4, -28.9),
           (68.4, -23.0), (55.2, -32.7), (3.2, -17.0)]
FOLD = ((59.3, 0.6), (68.4, -23.0))   # the fold between the wings: west kink to east notch
NORTH_END, SOUTH_END = 0.0, 129.7


def clip(poly, keep):
    """Sutherland-Hodgman: the part of a polygon where keep(pt) >= 0 (keep is linear)."""
    out = []
    for i, a in enumerate(poly):
        b = poly[(i + 1) % len(poly)]
        fa, fb = keep(a), keep(b)
        if fa >= 0:
            out.append(a)
        if (fa >= 0) != (fb >= 0):
            t = fa / (fa - fb)
            out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return out


def draw(h):
    s = h.site(BEARING, 31.9636341, 35.183242)
    p = []
    (fa0, fo0), (fa1, fo1) = FOLD

    def side(pt):   # > 0 on the north side of the fold line
        return (fa1 - fa0) * (pt[1] - fo0) - (fo1 - fo0) * (pt[0] - fa0)
    if side((0, 0)) < 0:
        sign = -1
    else:
        sign = 1
    north = clip(OUTLINE, lambda q: sign * side(q))
    south = clip(OUTLINE, lambda q: -sign * side(q))
    fold_mid = (fa0 + fa1) / 2
    # Each wing in slices across its length; each slice has walls up to its west eave and a stone roof plane that
    # falls west (bearing 258) from the high east side.
    wings = [(north, NORTH_END, fold_mid, 10.0, 10.0, 4.5, 6),
             (south, fold_mid, SOUTH_END, 12.0, 5.0, 12.0, 6)]
    for poly, a0, a1, east, west0, west1, n in wings:
        for i in range(n):
            b0, b1 = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n
            if i == 0:
                b0 = -5
            if i == n - 1:
                b1 = 140
            piece = clip(clip(poly, lambda q: q[0] - b0), lambda q: b1 - q[0])
            if len(piece) < 3:
                continue
            t = (i + 0.5) / n
            west = round(west0 + (west1 - west0) * t, 2)
            ring = s.ring(piece)
            if east - west < 0.3:
                p.append(h.part(ring, 0, east))
            else:
                p.append([[ring], 0, east, round(east - west, 2), 'skillion', (BEARING + 90) % 360, 0])
    o = s.ring(OUTLINE)
    # Its mark: the west front from the gardens, two tall blunt ends and the roof line dipping to the fold.
    mark = ['..........#',
            '#........##',
            '##.......##',
            '###.....###',
            '####...####',
            '#####.#####',
            '###########']
    # Seen from the terraced gardens on the west: the camera looks east at the west facade.
    return {'o': [o], 'p': p, 'v': 85, 'g': mark}
