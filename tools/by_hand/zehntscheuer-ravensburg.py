"""Zehntscheuer Ravensburg, Gruener-Turm-Strasse 30: the timber-framed tithe barn that the association Zehntscheuer
Ravensburg e.V. runs as its stage: a great tiled roof that hangs low over the barn doors, with a half-hipped gable on the
street whose upper storey stands out over the lower one.

Sources: OpenStreetMap way 477662580 (theatre, number 30) and the state's LoD2 building model of Baden-Wuerttemberg for
the walls; the state's 1 m surface model and aerial for the roof, which reaches well past the walls; photographs in the
record's folder: the long side with the barn doors and the street gable, by day and by night.

Measured in the surface model, above the pavement at the street gable: ridge 11.8 m; lower edge of the roof 3.9 m on the
south-west (4.1 to 4.2 half a metre further up) and about 4.2 on the north-east; lower edge of the half-hip about 7.2.
The roof reaches 1.7 m past the south-west wall, 1.3 past the north-east one and 1.2 past the foot of the street gable.
The upper storey of the gable is drawn flush with the edge of the roof; in truth it stands a little behind it. The underside
of the roof is drawn level. Two low sheds on the north-east side, mapped apart, are left out, and so is the house that
stands against the far gable.

`along` runs north-north-east (bearing 21.9), across the barn; `out` runs east-south-east, along it to the street gable.
"""


def plane(h, s, pts, base, low, high, fall):
    """A roof plane over a piece of ground, `low` to `high` metres, falling towards the compass bearing `fall`, down to `base`."""
    q = h.part(s.ring(pts), base, high, round(high - low, 2), "skillion")
    q[5] = fall % 360
    return q


def draw(h):
    s = h.site(21.9, 47.784433, 9.612337)
    back, front = -18.2, 4.5           # the roof from the far gable to the street
    west, mid, east = -6.9, 1.2, 8.8   # its two lower edges and the ridge
    top, under = 11.8, 3.7
    hip, turn = 7.2, 2.2               # lower edge of the half-hip, and where the ridge ends
    w = west + (mid - west) * (hip - 3.9) / (top - 3.9)
    e = east - (east - mid) * (hip - 4.2) / (top - 4.2)
    parts = [
        h.part(s.box(-5.2, 7.5, back, 3.3), 0, under),
        plane(h, s, [(west, back), (mid, back), (mid, turn), (w, front), (west, front)], under, 3.9, top, 201.9),
        plane(h, s, [(east, back), (mid, back), (mid, turn), (e, front), (east, front)], under, 4.2, top, 21.9),
        plane(h, s, [(mid, turn), (e, front), (w, front)], under, hip, top, 111.9),
    ]
    return {'o': [s.box(west, east, back, front)], 'p': parts, 'v': 335,
            'g': ['...######..', '..########.', '.#########.', '###########', '###########', '.#########.', '.###..####.']}
