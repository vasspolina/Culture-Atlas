"""Seattle Opera: Marion Oliver McCaw Hall, Seattle Center (LMN Architects, 2003, rebuilt from the 1962 Opera House,
itself the 1928 Civic Auditorium).

The company performs here, and the record's pin falls on it. OpenStreetMap maps the hall as one 3-level block (way
161070746, "McCaw Hall", from King County GIS). That outline is kept as it is. It includes the serpentine glass lobby
wall on the west side, along the Kreielsheimer Promenade, and the two back-of-house wings on the south side. The
Seattle Opera's 2018 Opera Center (way 56629825, the old Mercer Arena) adjoins on the east and is not drawn here.

Sources: Esri satellite imagery, which sits about 6 m south of the OpenStreetMap outline and was shifted to match. It
shows the auditorium roof, the stage house east of it, a taller block in the north-east corner and the south wings.
Photographs (Wikimedia Commons): the glass lobby and scrims from the promenade, from its north end, and the whole hall
from the Space Needle (photographs 0152 and 0174 there). The Seattle Times renovation overview puts the lobby on the
promenade, the rounded glass corner at the north-west and the loading dock east, behind the stage.
Published: the glass wall is five storeys, about 65 ft (20 m), tall (DJC; Seattle Times). The gridiron was raised from
80 to 100 ft (30.5 m) above the stage (Live Design). The nine metal scrims are 30 ft (9 m) tall.
Estimated: the stage house roof at 35 m (100 ft grid plus the roof over it), the auditorium roof at 25 m, the lobby
roof at 21 m, the general roof at 18 m, the north-east block at 24 m and the south wings at 13 and 15 m. The scrims
hang 4 to 13 m up, in frames across the promenade. The plan positions of the inner volumes come from the imagery.

`along` runs north (bearing 0), from the south wings (along = -59) to Mercer Street (along = 54). `out` runs east,
from the lobby glass on the promenade (out = -45) to the wall shared with the Opera Center (out = 42).
"""


def draw(h):
    s = h.site(0)
    part = h.part
    # OpenStreetMap way 161070746, as mapped (there is no file for it in tools/by_hand/mapped/).
    o = [[[-122.3507258, 47.6243205], [-122.3506915, 47.6243204], [-122.3505868, 47.6243201],
          [-122.3505864, 47.624391], [-122.3501929, 47.6243901], [-122.3501911, 47.6244626],
          [-122.3498575, 47.6244613], [-122.3498588, 47.6242617], [-122.349824, 47.6242616],
          [-122.3498275, 47.6235297], [-122.3498279, 47.6234509], [-122.3501354, 47.6234515],
          [-122.3501345, 47.6236271], [-122.3506536, 47.6236283], [-122.3506543, 47.6234789],
          [-122.3508799, 47.6234794], [-122.3508791, 47.6236461], [-122.3509716, 47.6236463],
          [-122.350957, 47.6237059], [-122.3509472, 47.623766], [-122.3509423, 47.6238263],
          [-122.3509422, 47.6238867], [-122.3509469, 47.623947], [-122.3509564, 47.6240071],
          [-122.3509786, 47.6240885], [-122.3509915, 47.6241537], [-122.3509931, 47.6242076],
          [-122.3509808, 47.6242556], [-122.3509528, 47.6243004], [-122.3509104, 47.6243397],
          [-122.3508559, 47.6243715], [-122.3507258, 47.6243205]]]

    def ring(pts):
        """Points given as (out, along), east and north of the pin in metres."""
        return s.ring([(n, e) for e, n in pts])

    def box(e0, e1, n0, n1):
        return ring([(e0, n0), (e1, n0), (e1, n1), (e0, n1)])

    p = []
    # The glass lobby: the serpentine wall on the promenade, round the north-west corner.
    curve = [(-43.6, -37.1), (-42.5, -30.5), (-41.8, -23.8), (-41.4, -17.1), (-41.4, -10.4), (-41.8, -3.7),
             (-42.5, 3.0), (-44.2, 12.1), (-45.1, 19.3), (-45.2, 25.3), (-44.3, 30.7), (-42.2, 35.7),
             (-39.0, 40.0), (-35.0, 43.6), (-25.2, 37.9)]
    p.append(part(ring(curve + [(-27.0, 30.0), (-27.0, -37.1)]), 0, 21.0))
    # The general roof over the house, the stage and the side rooms.
    p.append(part(box(-27.0, 42.3, -39.2, 30.0), 0, 18.0))
    # The north range on Mercer Street, and the taller block in its north-east corner.
    p.append(part(ring([(-27.0, 30.0), (14.8, 30.0), (14.8, 45.7), (-14.7, 45.8), (-14.8, 37.9), (-25.2, 37.9)]), 0, 18.0))
    p.append(part(ring([(14.8, 30.0), (42.3, 30.0), (42.3, 31.3), (39.9, 31.4), (40.0, 53.6), (14.9, 53.7)]), 0, 24.0))
    # The auditorium roof, and the stage house east of it.
    p.append(part(box(-27.0, 14.0, -25.0, 21.0), 0, 25.0))
    p.append(part(box(15.0, 39.0, -24.0, 9.0), 0, 35.0))
    # The two back-of-house wings on the south side.
    p.append(part(box(-36.8, -19.8, -55.8, -37.2), 0, 13.0))
    p.append(part(box(19.1, 42.2, -58.9, -39.2), 0, 15.0))
    # The nine scrims in their frames across the promenade, each with its far column by the Exhibition Hall.
    for n in (-30.0, -22.0, -14.0, -6.0, 2.0, 10.0, 18.0, 26.0, 33.0):
        edge = min(e for e, a in curve[:-1] if abs(a - n) < 9) - 0.8
        p.append(part(box(-57.0, edge, n - 0.25, n + 0.25), 4.0, 13.0))
        p.append(part(box(-57.8, -57.0, n - 0.4, n + 0.4), 0, 14.0))
    # Its mark: the stage house over the long glass lobby.
    mark = ['.....###...',
            '.....###...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the promenade, from the south-west: the glass lobby and the stage house behind it.
    return {'o': o, 'p': p, 'v': 70, 'g': mark}
